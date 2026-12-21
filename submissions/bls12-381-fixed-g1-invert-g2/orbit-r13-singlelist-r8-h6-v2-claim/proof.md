# Single-List Self-Collision (`L = 1`) Cube-Root-Scale Multiplicative-Orbit Collisions with Exact-Pass 11-Mul `red6_pm` Proth-Shoup Radix-8 1D NTT, `H(6, 256)` Routing, `32B` `P167_Proth` Records, and Per-Candidate Node-0 BSGS for `bls12-381-fixed-g1-invert-g2`

## 1. Claim Summary (`classical-group-work-v2`)

This submission presents a self-contained Single-List Self-Collision classical algorithm for the production `bls12-381-fixed-g1-invert-g2` target (FAPI-1: given nonidentity $P \in \mathbb{G}_1 \setminus \{\infty\}$ and target $z \in \mathbb{G}_T$, return $Q \in \mathbb{G}_2$ satisfying $e(P, Q) = z$ for that exact $P$). Total work is $T/20{,}000 < 2^{88.050742} < 2^{88.050750}$ BLS12-381 dense $\mathbb{F}_{p^{12}}$ reference units ($C = 20{,}000$). It uses zero STNFS heuristics, zero auxiliary powers, zero uncharged advice, and zero non-native instructions: the attack runs on $P = 2^{48}$ identical standard scalar ARMv8.0-A 64-bit processors wired as a **6D 256-ary Hamming graph $H(6, 256)$** ($s = 6$, $R = 256$, degree `1,530`, `95.625 MiB`/node edge windows), with strictly $< 2^{48}$ bytes per processor (`120.024 TiB < 256 TiB`, `46.88%` of native 48-bit user VA, including `22.818 TiB` disjoint per-regime twiddle buffers).

**Two Disclosed Fixed-Instance Heuristics (H-SC and H-FP):** Using a single period $L = 1$ ($F(a) = T(u_1 a)$) along ONE signed arithmetic progression $a_i = a + \alpha + i\beta$ ($i \in [-M_-, M_+ - 1]$, $M = M_+ + M_- = 504 \cdot 2^{79}$), we eliminate the second subproduct tree, second Newton inversion, second stream, second routing pass, and Phase-1 global BSGS table. The declared success probability `0.394782` is explicitly conditional on two fixed-instance heuristics:
1. **H-SC (Fixed-Instance Normalized Secant Coverage):** For the exact BLS12-381 subgroup $H = \langle \omega_d \rangle$ ($d = 602998594393581220931448$) and signed window $M = 504 \cdot 2^{79}$, excluding the 6 algebraic elements $\{\pm 1, \pm u_{\mathrm{bls}}, \pm u_{\mathrm{bls}}^{-1}\} \subset H$, the deterministic normalized secant image $U(H, M) = \{(h j - i)/(1 - h) \bmod r : -M_- \le j < i < M_+,\; h \in H \setminus \{\pm 1, \pm u_{\mathrm{bls}}, \pm u_{\mathrm{bls}}^{-1}\}\}$ satisfies $|U(H, M)|/r \ge 0.395$ (vs random-set Poisson expectation $1 - e^{-\lambda} = 0.413541$ at $\lambda = \binom{M}{2}(d-6)/r = 0.533652$, empirically calibrated across real BLS12 curves up to $r = 2{,}083{,}693$ at `ratio = 0.99762`).
2. **H-FP (Production Coset-Collision Cap $K_{\mathrm{coll}} \le 2^{150}$):** Against random expectation $\binom{n}{2}/p \approx 2^{-29.979494} \ll 1$ ($n = (r-1)/d \approx 2^{175.860589}$), $T: \mathbb{F}_r^\times / H \to \mathbb{F}_p$ has at most $2^{150}$ unordered colliding coset pairs.

Conditioned on H-SC and H-FP, every remaining probability term (unconditional zero-point, $h = -1$ mirror, and 4 BLS12 seed-ratio bad-shift exclusions; exact pairwise-uniform within-list false-positive expectations across $\binom{M}{2}$ pairs; bounded exact rejection sampling $R_{\max} = 64$; 2-stage 8-wise $P_{167}$ hash collisions with Markov total-candidate cap $C_{\mathrm{tot}} \le 2^{22}$; Markov duplicate-$h$ guard; and 8th-moment 6-stage $H(6, 256)$ single-list routing overflow) is 100% unconditional in exact rational arithmetic.

**Five Concrete Algorithmic & Scalar ARMv8.0-A Upgrades:**
1. **Single-List Self-Collision Architecture & Per-Candidate Node-0 BSGS (`m_baby = 2^{36}`, `verify_cap = 2^{22}`):** Evaluates ONE signed progression $a_i = a + \alpha + i\beta$ ($M_+ = M_- = 36 S_1$, exact `6 + 6 = 12` outer blocks with `c = 6` cached inverse chunks and zero tail waste), cutting leaves, subproduct tree, and Newton inversion in half, eliminating the Phase-1 global BSGS baby table and 1,176-stage Bitonic sort (`ir_verify_tbl = 0`), and running deterministic 100%-local Node-0 Frobenius-canonicalized BSGS (`m_baby = 2^{36}`, double-buffered `83.56 TB < 2^48 B`) on up to `2^22` self-collision candidates (`0.001%` of total work).
2. **Exact Geometric-Sum Multi-Stage Pass Bound on Bundled `r8_kernels.s` (`14 * 8 / 7 == 16`):** Unmodified `_r8_dif_asm`/`_r8_dit_asm` execute exact $25 + 14 s_8 + 304 s_8 n_{\mathrm{blocks}}$ (DIT `303`) per stage. Across $k \ge 1$ R8 stages of any local pass, $\sum_{j=0}^{k-1} 14 s_{8,j} \le 14 (8/7)(N_{\mathrm{loc}}/8) = 16 (N_{\mathrm{loc}}/8)$ identically, proving the universal exact bound $(N/8)(304 k + 16) + 25 k P_{\mathrm{act}}$, while `_r8_dit_m1_skip_asm` executes exact $18 + 166 n_{\mathrm{blocks}}$ (`-138`/8 elems vs `304`), verified dynamically on 1-stage $N = 8$ and 2-stage $N = 64$ (`5040 <= 5042`) in `arm64_kernel_audit.py`.
3. **433-Insn `fwd_modq7_asm.s` (`<= 445` Ir, `+2.8%`) & 514-Insn `[0, 7q_j)^7` `explicit_crt7_asm.s` (`<= 525` Ir, `+2.1%`):** 121/128/128/4-bit split + 8-insn mul-free $k_{\mathrm{est}}$ eliminate INTT exit cond-sub and allow pure 2-limb overlap-add (`10` Ir). All 6 bundled `.s` kernels are opcode-audited scalar-only and executed bit-exact in `arm64_kernel_audit.py`.
4. **$H(6, 256)$ BPC & Single-List Lockstep Histogram/Pointer-Scatter Routing:** $H(6, 256)$ (`1,530` neighbors/node, `95.625 MiB`/node edge windows) aligns global BPC halves to `24 = 3 * 8` (zero leftover non-R8 stages in Passes 2 & 3), cuts NTT routing `5.01x` (`3.289%` of total), and routes the single 32B record list in 6 lockstep 256-bin Histogram + Pointer-Scatter stages followed by local 8-pass LSD radix sort and early-terminated equal-key $\binom{\mathrm{run}}{2}$ self-collision scanning.
5. **Optimized Newton Inversion (`B -> 2B -> 4B -> 7B`) & Length-$B$ Cyclic Step-2 Wrap (`os = 8, c = 6`):** Doubling stops at $I_B$ (`5` NTTs/doubling), then extends $B \to 2B \to 4B \to 7B$ and $I_0 \to I_1 \dots I_5$ ($c = 6$, $S_{\mathrm{tot}} = 42 B$) via exact length-$B$ cyclic wraps against one cached $\mathrm{NTT}_B(D)$, matching $M_+ = M_- = 6 S_{\mathrm{tot}}$ with zero partial outer blocks.

| Field (`classical-group-work-v2`) | Value | Basis / Notes |
| --- | ---: | --- |
| `time_log2` (claimed bound) | `88.050750` | Strict upper bound over computed `88.050741` (`+0.000009` bits / `+0.00065%` global reserve) |
| `time_unit` | `target-group-operations` | Fixed $C = 20{,}000$ scalar AArch64 instructions per BLS12-381 dense $\mathbb{F}_{p^{12}}$ multiplication |
| `memory_log2_bytes` | `94.907183` | Upward-rounded exact-integer 6-phase total peak RAM (`<= 2^46.907183` B/node `< 2^48` B); physically unrealizable |
| `preprocessing_log2` | `80.276946` | Upward-rounded upper bound included inside `time_log2` (cold-start local/global twiddles, barriers, Win8 tables, setup; `0` global BSGS table) |
| `success_probability` | `0.394782` | Exact rational lower bound **conditional on H-SC and H-FP** (`0.39478225... >= 0.39`) |
| `nonuniform_advice_log2_bytes` | `0.000000` | Zero uncharged advice (`log2(max(1, 0)) = 0`); all parameters constructed online from $(p, r)$ |

All work is single-target and cold-start (no amortization across targets).

---

## 2. Exact `bls12-381-fixed-g1-invert-g2` (FAPI-1) Reduction, Challenge-Invariance of H-SC & H-FP, and Edge-Case Handling

Let $(p, r, u_{\mathrm{bls}}, P_0, Q_0)$ be the public BLS12-381 parameters from `target-profile.json`:
- $p = \texttt{0x1a0111ea397fe69a4b1ba7b6434bacd764774b84f38512bf6730d2a0f6b0f6241eabfffeb153ffffb9feffffffffaaab}$ (381-bit prime), $r = \texttt{0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001}$ (255-bit prime), $u_{\mathrm{bls}} = -\texttt{0xd201000000010000}$,
- $E_1: y^2 = x^3 + 4$ ($\mathbb{G}_1 = \langle P_0 \rangle$), $E_2: y^2 = x^3 + 4(1 + i)$ ($\mathbb{G}_2 = \langle Q_0 \rangle$), $\mathbb{F}_{p^{12}} = \mathbb{F}_p[w]/(w^{12} - 2w^6 + 2)$ (polynomial basis, $i = w^6 - 1$),
- $e(P, Q) := \texttt{py\_ecc.optimized\_bls12\_381.pairing}(Q, P, \texttt{final\_exponentiate=True})$ (`py_ecc` v8.0.0, taking $\mathbb{G}_2$ first).

Given challenge `{"P", "z"}` on Processor `0` with fixed nonidentity $P = [b]P_0 \in \mathbb{G}_1 \setminus \{\infty\}$ ($b \sim \operatorname{Unif}(\{1, \dots, r-1\})$) and $z = (e(P, Q_0))^a \in \mathbb{G}_T$ ($a \sim \operatorname{Unif}(\{0, \dots, r-1\})$):
1. **Input validation:** Canonically parse UTF-8 JSON (rejecting duplicate keys, noncanonical 96-hex coords $\ge p$, `P = null`, off-curve or cofactor $P$ with $[r]P \neq \infty$, $z = 0$, or $z^r \neq 1$). Convert polynomial-basis $z$ to tower basis via $\phi^{-1}$.
2. **Identity target ($z = [1, 0, \dots, 0]$):** Return `{"Q": null}` immediately; $e(\infty, Q) = e(P, \infty) = 1 = z$ holds with probability $1$ and $O(1)$ work.
3. **Reduction to $\mathbb{G}_T$-DLP with exact challenge-invariance of H-SC and H-FP:** Compute ONE cold-start Optimal Ate pairing using the **supplied** $P$ (never substituting $P_0$):
   $$g := e(P, Q_0) = g_0^b \in \mathbb{G}_T \setminus \{1\}, \qquad g_0 := e(P_0, Q_0), \qquad z = g^a.$$
   - *H-SC challenge-invariance:* The normalized shift $u_{\mathrm{shift}} = (a + \alpha)\beta^{-1} \bmod r$ is exact uniform on $\mathbb{F}_r$ for every $(a, b)$, and $U(H, M)$ depends solely on the fixed subgroup $(H, M)$ (independent of $P$ and $z$).
   - *H-FP challenge-invariance:* For every nonidentity $P = [b]P_0$, $T_g(c) = \sum_{h \in H} g^{ch} = T_{g_0}(bc)$. Because $C \mapsto bC$ permutes $\mathbb{F}_r^\times / H$, $K_{\mathrm{coll}}(g) = K_{\mathrm{coll}}(g_0)$ identically for every valid challenge $P$ (verified directly in `solver_e2e.py`).
4. **Recovery and 12-coefficient verification:** Broadcast setup from Processor `0` across all $P = 2^{48}$ nodes, solve $g^a = z$ in $\mathbb{G}_T$, compute $Q := [a]Q_0 \in \mathbb{G}_2$, verify $Q \in \mathbb{G}_2$ and all 12 polynomial-basis coefficients of $e(P, Q) = z$, and emit canonical UTF-8 JSON `{"Q": ...}`.

---

## 3. Algorithm Specification

### 3.1 Multiplicative Subgroup $H$ and Frobenius Descent (Lemma 1)

For BLS12-381, the prime factorization of $r - 1$ is
$$r - 1 = 2^{32} \cdot 3 \cdot 11 \cdot 19 \cdot 10177 \cdot 125527 \cdot 859267 \cdot 906349^2 \cdot 2508409 \cdot 2529403 \cdot 52437899 \cdot 254760293^2,$$
which admits `71,424` distinct divisors $d \mid (r-1)$ divisible by $f := \operatorname{ord}_r(p) = 12$. We fix the concrete verified Single-List operating point (`verify_cap = 2^22`, Node-0 per-candidate `m_baby = 2^36`):
- $L = 1$ (single randomized Gaussian period $F(a) = T(u_1 a)$),
- $d = 602998594393581220931448 = 2^3 \cdot 3 \cdot 11 \cdot 19 \cdot 906349 \cdot 2529403 \cdot 52437899$ ($\log_2 d = 78.996501$),
- $\omega_d = 7^{(r-1)/d} \bmod r = \texttt{0x67e27fe5c748b20a3ab42231b99da2752abcf93906a1834716725ca18e336cbc}$ (exact order $d$),
- $D_{\mathrm{eff}} = d = 602998594393581220931448$, block size $B = 2^{79}$ (satisfying $D_{\mathrm{eff}} + 1 < B$), multi-chunk overlap-add streaming parameters $\mathrm{os} = 8$ (chunk $S_1 = 7B$, ring length $8B = 2^{82} \le 2^{85}$) and $c = 6$ cached inverse chunks ($S_{\mathrm{tot}} = 6 S_1 = 42 B$ outputs per outer block),
- $M_+ = 36 S_1 = 252 \cdot 2^{79}$, $M_- = 36 S_1 = 252 \cdot 2^{79}$, $M = M_+ + M_- = 72 S_1 = 504 \cdot 2^{79} = 304649306542886552025956352$ ($\log_2 M = 87.977280 < 88$, fitting cleanly inside an 88-bit unsigned biased index in a 32-byte record, with exact `6 + 6 = 12` full outer blocks, `10` length-$B$ cyclic Step-2 wraps, `72` inner chunks, and zero partial tail waste),
- super-leaf packing factor $K_{\mathrm{sl}} = 341$ degree-12 leaves per super-leaf (degree `4092`, `99.90%` fill of $2^{12}$), bounded rejection retry cap $R_{\max} = 64$, total-candidate stopping cap `verify_cap = 2^22 = 4,194,304`, and Node-0 per-candidate Frobenius-canonicalized BSGS baby-table size $m_{\mathrm{baby}} = 2^{36}$ ($m_{\mathrm{giant}} = \lceil (d/12)/2^{36} \rceil = 731{,}232{,}035{,}704$).

Let $H = \langle \omega_d \rangle \le \mathbb{F}_r^\times$ have order $d$. Because $12 \mid d$ and $\operatorname{ord}_r(p) = 12$, the order-12 subgroup $\langle p \bmod r \rangle$ lies inside $H$. For any $a \in \mathbb{F}_r$, define the Gaussian period $T(a) := \sum_{h \in H} g^{ah} \in \mathbb{F}_{p^{12}}$. Using bounded exact rejection sampling (Section 4), sample a single uniform multiplier $u_1 \sim \operatorname{Unif}(\mathbb{F}_r^\times)$ and define $F(a) := T(u_1 a) = \sum_{h \in H} g^{u_1 h a}$.

**Lemma 1 (Frobenius Descent).** For every $a, \beta \in \mathbb{F}_r$ and $h' \in H$:
1. $T(a) \in \mathbb{F}_p$, $F(a) \in \mathbb{F}_p$, and $F(h' a) = F(a)$.
2. Setting $D_{\mathrm{eff}} = d$ (generalizing identically to $Ld$), the formal power series
   $$S_{a,\beta}(X) := \sum_{i \ge 0} F(a + i\beta) X^i = \sum_{h \in H} \frac{g^{u_1 h a}}{1 - g^{u_1 h \beta} X} = \frac{N_{a,\beta}(X)}{D_\beta(X)} \in \mathbb{F}_p[[X]]$$
   has unreduced polynomials $N_{a,\beta}, D_\beta \in \mathbb{F}_p[X]$ with $D_\beta(X) = \prod_{h \in H}(1 - g^{u_1 h \beta} X)$, $\deg D_\beta = D_{\mathrm{eff}}$, $D_\beta(0) = 1$, and $\deg N_{a,\beta} < D_{\mathrm{eff}}$.

*Proof.* Reindexing $h \mapsto h'h$ yields $T(h'a) = T(a)$. Since $p \bmod r \in H$, Frobenius gives $T(a)^p = \sum_{h \in H} g^{pah} = T(pa) = T(a)$, so $T(a), F(a) \in \mathbb{F}_p$. Partitioning $H$ into $d/12$ cosets of $\langle p \bmod r \rangle$, each coset $O = \{h_0 p^t \bmod r : 0 \le t < 12\}$ gives a degree-12 orbit leaf
$$D_O(X) = \prod_{t=0}^{11}\bigl(1 - V_{h_0}^{p^t} X\bigr), \qquad N_O(X) = \sum_{t=0}^{11} U_{h_0}^{p^t} \prod_{m \neq t}\bigl(1 - V_{h_0}^{p^m} X\bigr),$$
with $U_{h_0} = g^{u_1 h_0 a}$ and $V_{h_0} = g^{u_1 h_0 \beta}$. **Algebraic Trace-Newton Leaf Evaluation (16 $\mathbb{F}_{p^{12}}$ muls, 0 Frobenius calls):** In the tower basis $\mathbb{F}_{p^{12}} = \mathbb{F}_p[u]/(u^2+1)[v]/(v^3-\xi)[w]/(w^2-v)$, every non-constant basis monomial has zero trace, so $\operatorname{Tr}_{\mathbb{F}_{p^{12}}/\mathbb{F}_p}(z) = \sum_{t=0}^{11} z^{p^t} = 12 z_0 \bmod p$. Because $V \in \mathbb{G}_T$ satisfies $V^{p^6} = V^{-1}$, $D_O(X)$ is palindromic ($D[k] = D[12-k]$): computing $V^1, \dots, V^6$ (`5` $\mathbb{F}_{p^{12}}$ muls) gives power sums $S_k = \operatorname{Tr}(V^k) = 12(V^k)_0 \bmod p$, Newton's identities $k D[k] = -\sum_{j=1}^k D[k-j] S_j \bmod p$ recover $D[1..6] \in \mathbb{F}_p$ (`27` $\mathbb{F}_p$ muls), and mirroring yields all 13 coefficients. Computing $U, UV, \dots, UV^{11}$ (`11` $\mathbb{F}_{p^{12}}$ muls) gives $T_k = \operatorname{Tr}(U V^k) = 12(U V^k)_0 \bmod p$, and $N_O(X) = (D_O(X) \sum_{k=0}^{11} T_k X^k) \bmod X^{12}$ (`78` $\mathbb{F}_p$ muls + `12` weight muls + `18` trace scalings + `27` Newton = `135` $\mathbb{F}_p$ muls alongside `16` $\mathbb{F}_{p^{12}}$ muls, verified bit-exact against naive expansion in `solver_e2e.py`). For $a_{\mathrm{shift}} = a + \alpha$, $U_{h_0} = (z g^\alpha)^{u_1 h_0}$ uses Fixed-Base Win8 exponentiation directly on $z g^\alpha$ without knowing $a$. $\square$

### 3.2 Fast Single-List Batch Evaluation via 341-Leaf Super-Leaf Tree, Optimized Newton Inversion, and Multi-Chunk Overlap-Add Streaming

Sample $(\alpha, \beta) \sim \operatorname{Unif}(\mathbb{F}_r \times \mathbb{F}_r^\times)$ independently of $u_1$ via bounded rejection sampling ($R_{\max} = 64$). If any bounded sampler aborts or $\beta = 0$, abort and return $\bot$. Otherwise evaluate **ONE** contiguous signed arithmetic progression of length $M = M_+ + M_- = 72 S_1 = 504 \cdot 2^{79}$ over indices $i \in \{-M_-, \dots, M_+ - 1\}$:
$$A_i = F(a + \alpha + i\beta).$$
This single list is computed via four algebraic steps in $\mathbb{F}_p[X]$:

1. **ONE 341-Leaf Power-of-Two Super-Leaf Tree & Subtree-Localized $H(6, 256)$ Constant-1 Split:** Represent every tree node denominator as $D(X) = 1 + X \widetilde{D}(X)$ ($\deg \widetilde{D} = m - 1$, length $m$). Packing $K_{\mathrm{sl}} = 341$ degree-12 leaves 100% locally (`0` hops) into degree-`4092` super-leaves (`99.90%` fill of $2^{12}$) eliminates `25%` NTT padding waste across all 67 distributed merge levels (total degree $D_{\mathrm{eff}}$). Merging $(N_1, \widetilde{D}_1)$ and $(N_2, \widetilde{D}_2)$ of lengths $d_1, d_2 \le m$ uses NTT length $N_{\mathrm{grid}} = 2 \cdot 2^{\lceil \log_2 m \rceil}$ strictly satisfying $d_1 + d_2 < N_{\mathrm{grid}} \le 2^{79} = B$, with top-1 pruned forward DIF, `skip_intt_s1` when aligned, and pointwise $\omega_{N_{\mathrm{grid}}}^{k(u,j)}$ $X$-shift over subcube dimension $\mathrm{sub\_dim} = \max(0, \min(48, m - 31))$ embedded in $H(6, 256)$.
2. **ONE Optimized Newton Inversion (`B -> 2B -> 4B -> 7B`) & Exact Length-$B$ Cyclic Wraps ($S_1 = 7B$, $c = 6$):**
   - *Doubling $n \to 2n$ up to $n = B$ (`I_B = D^{-1} \bmod X^B$):* Step 1 computes $(D_{2n} I_n) \bmod (X^{2n} - 1)$ and retains $\widehat{I}_n$; Step 2 computes $I_{\mathrm{hi}} = (-I_n H_1) \bmod X^n$ (`5` NTTs/doubling) over $\max(0, \min(48, \log_2(2n) - 31))$.
   - *Doubling $B \to 2B \to 4B \to 7B$ via Length-$B$ Cyclic Wraps:* Cache $\widehat{D}_B = \mathrm{NTT}_B(D)$ once. Because $I_{kB}(X) D(X) = 1 - X^{kB} R_k(X)$ with $\deg R_k < D_{\mathrm{eff}} < B$ and $B \mid kB$, reducing modulo $X^B - 1$ gives exact $R_k(X) = (1 - (I_{kB} \bmod (X^B - 1)) \cdot D) \bmod (X^B - 1)$ (`0` fold hops since $P \mid B$, coefficient bound $< 2B(p-1)^2 < Q$), yielding $R_1 \to I_{2B}$, $R_2 \to I_{4B}$, and $R_4 \to I_{7B} = I_0$.
   - *Chunk Extension $I_0 \to I_1 \dots I_5$ ($c = 6$):* Cache $\widehat{I}_{0,8B} = \mathrm{NTT}_{8B}(I_0)$ once. Inductively, folding $I_{m-1} \bmod (X^B - 1)$ against cached $\widehat{D}_B$ gives $R_{\mathrm{ext}, m}$ in one length-$B$ wrap, followed by $I_m = (R_{\mathrm{ext}, m} I_0) \bmod X^{7B}$ via one pruned top-3 length-$8B$ fwd + INTT. Verified bit-for-bit against schoolbook $D^{-1} \bmod X^{42B}$ in `crt7_proth122.py`.
3. **Two-Sided Palindromic Extraction ($M_+ = M_- = 36 S_1$):** Since $d$ is even, $-1 \in H$, so $D(X)$ is palindromic and $-\operatorname{rev}_{D_{\mathrm{eff}}-1}(N_{a,\beta})(X) / D_\beta(X)$ extracts the $M_-$ negative-step values using the same cached $\widehat{I}_0, \dots, \widehat{I}_5$ and $\widehat{D}_B$. Reversing index $i = r \cdot 2^{48} + u$ executes congestion-free in $2 s = 12$ hops on $H(6, 256)$, charged in full.
4. **Single-List Multi-Chunk Overlap-Add 1D Streaming ($\mathrm{os} = 8, c = 6$, Pure 2-Limb Overlap-Add & Length-$B$ Cyclic Step-2 Wrap):** Starting from $R_0 = N$ (positive branch, `6` full outer blocks / `36` inner chunks) and $R_0 = -\operatorname{rev}(N)$ (negative branch, `6` full outer blocks / `36` inner chunks), each outer block produces $S_{\mathrm{tot}} = 6 S_1 = 42 B$ outputs:
   - Compute one pruned top-3 forward length-$8B$ NTT $\widehat{R}_t = \operatorname{NTT}_{8B}(R_t)$.
   - For each inner chunk $m \in \{0..5\}$: compute $P_m = \operatorname{INTT}_{8B}(\widehat{R}_t \odot \widehat{I}_m)$ with INTT stage-1 ($m = 1$) skip and zero final cond-sub (outputs in $[0, 3.5 q_j)$). Add the saved length-$B$ tail $P_{m-1}[7B..8B-1] \in [0, 3.5 q_j)$ via pure 2-limb addition (`[0, 7 q_j)`, `10` Ir) directly into `[0, 7q_j)^7` Explicit CRT7 (`12.598656` bits headroom; `0` hops since $P \mid B \mid S_1$), accumulating the local fold $F_t \bmod (X^B - 1)$ on the fly.
   - Between outer blocks (`5 + 5 = 10` wraps total): since $B \mid 42B$, compute $R_{t+1} = (R_t - (F_t \bmod (X^B - 1)) \cdot D) \bmod (X^B - 1)$ via cached $\widehat{D}_B$. Verified bit-for-bit in `crt7_proth122.py`.

### 3.3 Single-List 2-Stage 8-Wise $P_{167}$ Hash, 6-Stage $H(6, 256)$ Routing, Equal-Key Scan, and Per-Candidate Node-0 BSGS (`m_baby = 2^{36}`)

1. **Single-List 2-Stage 8-Wise $P_{167}$ Hash & 6-Stage $H(6, 256)$ Lockstep Histogram/Pointer-Scatter 32B Routing (Phases 4 and 5):** Construct online the certified 167-bit Proth-$2^{128}$ prime $P_{167} = (2^{39} - 41)\cdot 2^{128} + 1 < 2^{167}$ (witness $g = 5$). Sample $(a_0, a_1, a_2) \sim \operatorname{Unif}(\mathbb{F}_{P_{167}}^3)$ and $(c_0, \dots, c_7) \sim \operatorname{Unif}(\mathbb{F}_{P_{167}}^8)$ via bounded rejection sampling ($R_{\max} = 64$), computing $h(y) = (a_0 y_0 + a_1 y_1 + a_2 y_2) \bmod P_{167}$ and $K(y) = \sum_{m=0}^7 c_m h(y)^m \bmod P_{167}$. Pack each of the $M = 504 \cdot 2^{79}$ outputs into **32 bytes (`4` aligned 64-bit words)**: 167-bit key $K(y)$ (low 48 bits = six 8-bit $H(6, 256)$ destination coordinates; upper 119 bits sorted locally in `8` × 16-bit LSD passes), 88-bit biased unsigned index $\mathrm{idx}_u = i + M_- \in [0, M) \subset [0, 2^{88})$, and 1-bit `valid` flag (`valid = 1`). Every processor starts with $m_{\mathrm{pad}} = M / 2^{48} = 1{,}082{,}331{,}758{,}592$ records and executes **6 synchronous $H(6, 256)$ lockstep routing stages** ($k = 0..5$) with strict capacities $C_{\mathrm{node}} = \lceil 1.02 m_{\mathrm{pad}} \rceil = 1{,}103{,}978{,}393{,}764$ and $C_{\mathrm{edge}} = \lceil 1.05 m_{\mathrm{pad}} / 256 \rceil = 4{,}439{,}251{,}354$:
   - *Pass 1 (L1 Histogram):* Count valid records per 8-bit target digit $d_k \in \{0..255\}$ in a `2 KiB` L1 table, aborting if any remote bin exceeds $C_{\mathrm{edge}}$.
   - *Pass 2 (Branchless Pointer Scatter):* Scatter `stay` records ($d_k = u_k$) into `next` and remote records into contiguous `send_pool[d_k]`.
   - *1-Factorization Exchange:* For $\delta = 1..255$, node $u$ exchanges $C_{\mathrm{edge}}$ padded 32B slots (`ir_hop_32b = 12` Ir/rec) with neighbor $u \oplus (\delta \ll 8k)$ via its `64 KiB` edge window, streaming valid RX records into `next` while checking `out_cnt <= C_node`.
2. **Local Double-Buffered LSD Radix Sort, Early-Terminated Equal-Key $\binom{\mathrm{run}}{2}$ Self-Collision Scan & Global $C_{\mathrm{tot}} \le 2^{22}$ Guard (Phase 6a):** On each processor $u$, 8 passes of double-buffered local 16-bit LSD radix sort order the remaining 119 key bits, followed by a linear equal-key run scan that updates saturating $c_u \leftarrow \min(\mathrm{verify\_cap} + 1, c_u + \binom{\mathrm{run}}{2})$ **before** enumerating index pairs and **breaks immediately whenever $c_u > \mathrm{verify\_cap}$** (strictly bounding per-node work by $C_{\mathrm{node}}$ linear steps plus at most $\mathrm{verify\_cap} = 2^{22}$ buffered pairs, zero quadratic pair visits on duplicate-heavy buckets). A 6-stage $H(6, 256)$ saturating sum-reduction computes $C_{\mathrm{tot}} = \sum_u \min(c_u, \mathrm{verify\_cap} + 1)$: if $C_{\mathrm{tot}} > 2^{22}$, **abort immediately**. Otherwise gather the $\le 2^{22}$ candidate index pairs $(i, j)$ ($j < i$) onto Processor `0` across 6 $H(6, 256)$ stages (`6 * verify_cap * ir_hop_32b`, explicitly charged).
3. **Deterministic Per-Candidate Node-0 Frobenius-Canonicalized BSGS Recovery (`m_baby = 2^{36}`, Phase 6b):** Because a self-collision gives $a + \alpha + i\beta \equiv h(a + \alpha + j\beta) \pmod r$ where both endpoints depend on $a$, Processor `0` releases the sorted list buffers and processes each gathered pair $(i, j)$ ($j < i$, at most `verify_cap = 2^22`):
   - Set $c_i = (\alpha + i\beta) \bmod r$, $c_j = (\alpha + j\beta) \bmod r$, $U = z g^{c_i}$, $V = z g^{c_j}$ (2 Win8 `gt_exp` + 2 `gt_mul`).
   - Fast direct checks: if $U = 1$ test $a = -c_i \bmod r$; if $V = 1$ test $a = -c_j \bmod r$; if $U V = 1$ ($h = -1$ mirror) test $a = -(c_i + c_j) 2^{-1} \bmod r$.
   - Otherwise $U, V \in \mathbb{G}_T \setminus \{1\}$ have exact prime order $r$. Since $H = \langle \omega_d \rangle$ has order $d = 12 n_{\mathrm{orb}}$ and $\langle \omega_d^{n_{\mathrm{orb}}} \rangle = \langle p \bmod r \rangle$, every $h \in H$ writes uniquely as $h = \omega_d^{q m_{\mathrm{baby}} + t} p^s \pmod r$ with $0 \le t < m_{\mathrm{baby}} := 2^{36}$, $0 \le q < m_{\mathrm{giant}} := \lceil n_{\mathrm{orb}} / 2^{36} \rceil = 731{,}232{,}035{,}704$, and $0 \le s < 12$. Processor `0` builds the 100%-local baby table $(\operatorname{canon}(V^{\omega_d^t}), h_{\mathrm{canon}})$ (`2^36` × `608 B`, 100% strictly distinct keys since $m_{\mathrm{baby}} < n_{\mathrm{orb}}$), sorts it locally via double-buffered 288-pass 16-bit LSD radix sort (`2 * 2^36 * 608 B = 83.56 TB < 2^48 B`, zero network hops!), and runs $m_{\mathrm{giant}}$ giant steps $U_q = U^{\omega_d^{-q m_{\mathrm{baby}}}}$ with 37-probe local binary search. Any genuine orbit collision $U = V^h$ ($h \in H \setminus \{1\}$) recovers exact $h$ with zero probability loss, checks $V^h = U$, computes $a = (h c_j - c_i)(1 - h)^{-1} \bmod r$, computes $Q = [a]Q_0 \in \mathbb{G}_2$, verifies all 12 polynomial-basis coefficients of $e(P, Q) = z$, and emits canonical JSON `{"Q": ...}`.

---

## 4. Single-List Probability Analysis (Disclosed Fixed-Instance Heuristics H-SC & H-FP)

**Theorem 2 (Unconditional Cyclotomic Norm Bound, Baseline Context).** For any distinct cosets $aH \neq bH$ with $a, b \in \mathbb{F}_r^\times$,
$$q_{a,b} := \Pr_{u \sim \operatorname{Unif}(\mathbb{F}_r^\times)}\bigl[T(ua) = T(ub)\bigr] \le \epsilon(d) := \min\!\left(1,\; \frac{\log_2\bigl(2dr / (r-1)\bigr)}{2 \log_2 p}\right) \approx 0.105065.$$

*Proof.* Identical to the cyclotomic norm argument on $C = \sum_{h \in H}(\zeta^{ah} - \zeta^{bh}) \in \mathcal{O}_{\mathbb{Q}(\zeta_r)}$: Parseval + AM-GM yield $|\operatorname{N}_{K/\mathbb{Q}}(C)| \le (2dr/(r-1))^{(r-1)/2}$, and $p^{|\mathcal{B}|} \mid \operatorname{N}_{K/\mathbb{Q}}(C)$ forces $q_{a,b} \le \epsilon(d)$. $\square$

### 4.1 Disclosed Fixed-Instance Heuristics: Secant Coverage (H-SC) and Coset Collisions (H-FP)

**1. Exact Secant-Image Reduction & Algebraic BLS12 Seed-Ratio Exclusion (Unconditional):**
For any fixed nonidentity challenge ($P \in \mathbb{G}_1 \setminus \{\infty\}$, $z = g^a \neq 1$, $1 \le a < r$; identity $z = 1$ returns `{"Q": null}` with probability $1$) and fresh $(\alpha, \beta) \sim \operatorname{Unif}(\mathbb{F}_r \times \mathbb{F}_r^\times)$, the normalized shift $u_{\mathrm{shift}} := (a + \alpha)\beta^{-1} \bmod r$ is **exact uniform on $\mathbb{F}_r$**, independent of $(a, b)$. An internal orbit collision $a_i = h a_j$ ($-M_- \le j < i < M_+$, $h \in H \setminus \{1\}$) holds if and only if
$$u_{\mathrm{shift}} + i \equiv h (u_{\mathrm{shift}} + j) \pmod r \iff u_{\mathrm{shift}} \equiv \frac{h j - i}{1 - h} \pmod r.$$
On every BLS12 curve ($r = u_{\mathrm{bls}}^4 - u_{\mathrm{bls}}^2 + 1$), $p \equiv u_{\mathrm{bls}} \pmod r$ has order 12, so the 6 algebraic elements $\{\pm 1, \pm u_{\mathrm{bls}}, \pm u_{\mathrm{bls}}^{-1}\}$ lie inside $H$, and $|u_{\mathrm{bls}}| = \texttt{0xd201000000010000} \approx 2^{63.71} < M = 504 \cdot 2^{79}$. We explicitly exclude these 6 elements from the target secant set:
$$U(H, M) := \left\{\frac{h j - i}{1 - h} \bmod r : -M_- \le j < i < M_+,\; h \in H \setminus \{\pm 1, \pm u_{\mathrm{bls}}, \pm u_{\mathrm{bls}}^{-1}\}\right\}.$$
By uniformity of $u_{\mathrm{shift}}$, the probability of at least one genuine non-degenerate self-collision for **every** fixed $a \in \mathbb{F}_r^\times$ equals $|U(H, M)|/r$ exactly. Counting unordered pairs $\binom{M}{2} = M(M-1)/2$ and $d - 6$ non-excluded elements gives exact expected multiplicity
$$\lambda = \frac{M(M - 1)(d - 6)}{2 r} = 0.5336520363\dots, \qquad 1 - e^{-\lambda} = 0.4135407166\dots$$

- **Disclosed Heuristic H-SC ($|U(H, M)|/r \ge 0.395$):** Because $U(H, M)$ depends solely on the fixed production pair $(H, M)$ (and $\beta$ cancels from $(a+\alpha)/\beta$), single-list coverage is a deterministic property of $(H, M)$ rather than a 2-wise independent random event. Heuristic **H-SC** assumes $|U(H, M)|/r \ge 0.395$ for production $d = 602998594393581220931448$ and $M = 504 \cdot 2^{79}$, sitting `1.85` percentage points (`4.5%` relative) below the random-set Poisson expectation `0.413541`.
- **Empirical BLS12 H-SC Calibration (`evidence.py`):** Exact exhaustive evaluation of $|U(H, M)|/r$ across ALL elements of $\mathbb{F}_r$ on real BLS12 curves (excluding $\{\pm 1, \pm u, \pm u^{-1}\}$ identically) yields:
  - `BLS12_u4` ($r = 241, d = 24, M = 4, \lambda = 0.44813$): exact `0.36515` vs Poisson `0.36118` (ratio `1.01098`);
  - `BLS12_u-5` ($r = 601, d = 24, M = 6, \lambda = 0.44925$): exact `0.39268` vs Poisson `0.36189` (ratio `1.08507`);
  - `BLS12_u-38` ($r = 2{,}083{,}693, d = 156, M = 120, \lambda = 0.51399$): exact `0.40094` vs Poisson `0.40190` (ratio **`0.99762`**).

**2. Exact Within-List False-Positive Formulation & Disclosed Heuristic H-FP ($K_{\mathrm{coll}} \le 2^{150}$):**
Let $n := (r - 1)/d$ ($\log_2 n = 175.860589$) and $K_{\mathrm{coll}}$ be the exact integer count of unordered distinct colliding coset pairs of $\bar{T}: \mathbb{F}_r^\times / H \to \mathbb{F}_p$. For any fixed pair of distinct indices $j < i$ in our single list, because $\beta \sim \operatorname{Unif}(\mathbb{F}_r^\times)$ and $\alpha \sim \operatorname{Unif}(\mathbb{F}_r)$ independently, $a_i - a_j = (i - j)\beta$ is uniform on $\mathbb{F}_r^\times$ and $(a_i, a_j)$ is **100% unconditionally uniform over all $r(r-1)$ ordered distinct pairs in $\mathbb{F}_r^2$**. Thus for every $j < i$:
$$\Pr_{\alpha,\beta}\bigl[a_i, a_j \neq 0,\; a_i H \neq a_j H,\; T(u_1 a_i) = T(u_1 a_j)\bigr] = \frac{2 d^2 K_{\mathrm{coll}}}{r(r - 1)}, \qquad \Pr_{\alpha,\beta}\bigl[a_i \in a_j H,\; a_j \neq 0\bigr] = \frac{d - 1}{r}.$$
By pure linearity of expectation (zero cross-pair independence needed), $\mathbb{E}[\mathrm{FP}_{\mathrm{period}}] = \binom{M}{2} \frac{2 d^2 K_{\mathrm{coll}}}{r(r-1)}$. Against random-map expectation $\binom{n}{2}/p \approx 2^{-29.979494} \ll 1$, **H-FP** assumes $K_{\mathrm{coll}} \le K_{\max} := 2^{150}$ ($> 2^{179.9}\times$ above random expectation), giving $\mathbb{E}[\mathrm{FP}_{\mathrm{period}}] \le 1.752 \times 10^{-8}$, supported by our 3-tier `evidence.py` calibration:
- **Tier 1 (Birthday-Regime Calibration, 12 exhaustive censuses):** `49` observed colliding coset pairs vs `55.72` expected (ratio `0.879`).
- **Tier 2 (BLS12 Scaling Ladder, `10b -> 13b -> 34b` $p$):** Exhaustive censuses on `BLS12_u4` and `BLS12_u-5`, plus 34-bit `BLS12_u-56` (`200/200` distinct cosets, `0` collisions on $d \in \{12, 60, 240\}$).
- **Tier 3 (Actual Production 381-Bit BLS12-381 Periods):** `0` collisions across $d \in \{12, 24, 48, 96\}$ (`64` distinct cosets each), plus live seeded Single-List $L = 1$ non-generator (P = [11]P_0) wire-codec E2E recoveries on `BLS12_u-5` ($d = 24, M_+ = M_- = 5$, `>= 4/10` successes) verifying all 12 polynomial-basis coefficients of $e(P, Q) = z$ with `0` false-positive rejections.
- **Explicit Limitation:** Toy/medium calibrations support plausibility of H-SC and H-FP but do not prove or directly measure $|U(H, M)|$ or $K_{\mathrm{coll}}$ at production $d \approx 2^{79}$. The declared `success_probability = 0.394782` is explicitly **conditional on H-SC and H-FP**.

### 4.2 Unconditional Exact-Rational Bounds for All Remaining Probability Terms

1. **Bad-Shift Exclusions (Unconditional):** Over uniform $u_{\mathrm{shift}} \in \mathbb{F}_r$: (a) zero-point $a_i \equiv 0 \pmod r$ hits $\le M$ shifts ($M/r < 5.81 \times 10^{-51}$); (b) $h = -1$ mirror symmetry $2u_{\mathrm{shift}} \equiv -(i+j)$ hits $\le 2M - 1$ shifts ($< 1.17 \times 10^{-50}$); (c) the 4 BLS12 seed-ratio elements $h \in \{\pm u_{\mathrm{bls}}, \pm u_{\mathrm{bls}}^{-1}\}$ hit $\le 4 \cdot 2 |u_{\mathrm{bls}}| M$ shifts ($< 7.04 \times 10^{-31}$). Total bad-shift loss $< 7.04 \times 10^{-31}$.
2. **Bounded Exact Rejection Sampling ($R_{\max} = 64$, `14` draws):** Sampling $(u_1, \beta) \in (\mathbb{F}_r^\times)^2$ (`2` draws), $\alpha \in \mathbb{F}_r$ (`1` draw), and $(a_0..a_2, c_0..c_7) \in \mathbb{F}_{P_{167}}^{11}$ (`11` draws) gives $P_{\mathrm{samp}} \le 2\rho_u^{64} + \rho_r^{64} + 11\rho_{167}^{64} < 7.06 \times 10^{-66}$ (`<= 896` worst-case compares).
3. **2-Stage 8-Wise $P_{167}$ Hash, Markov Total-Candidate Guard (`verify_cap = 2^22`), & Single-List 6-Stage $H(6, 256)$ Overflow Proof:**
   - *Hash collisions & total-candidate abort:* Across $\binom{M}{2}$ unordered pairs, unconditional pairwise uniformity of $(a_i, a_j)$ and 2-stage $P_{167}$ collision probability $\le 2/P_{167}$ give $E_{\mathrm{trunc}} = M(M-1)/P_{167} \approx 496.1250$. Together with unconditional $\mathbb{E}[W_{\mathrm{all}}] = \binom{M}{2}(d-1)/r$ and $\mathbb{E}[\mathrm{FP}_{\mathrm{period}}] \le 1.752 \times 10^{-8}$, Markov's inequality at `verify_cap = 2^22` gives
     $$P_{\mathrm{cap}} := \Pr\bigl[C_{\mathrm{tot}} > 2^{22}\bigr] \le \frac{\mathbb{E}[W_{\mathrm{all}}] + \mathbb{E}[\mathrm{FP}_{\mathrm{period}}] + E_{\mathrm{trunc}}}{2^{22} + 1} = \mathbf{1.18413 \times 10^{-4}}.$$
   - *Duplicate-$h$ Markov guard:* By unconditional linearity of expectation, within-list unordered pairs sharing an $h$-value satisfy $\mathbb{E}[N_{\mathrm{dup},h}] \le \mathbb{E}[W_{\mathrm{all}}] + \mathbb{E}[\mathrm{FP}_{\mathrm{period}}] + E_{\mathrm{trunc}} \approx 496.659$, so $T_{\mathrm{dup}} = 5 \times 10^6$ gives $\Pr[N_{\mathrm{dup},h} \ge T_{\mathrm{dup}}] < 9.9332 \times 10^{-5}$; whenever $N_{\mathrm{dup},h} < T_{\mathrm{dup}}$, at most $2 T_{\mathrm{dup}} = 10^7$ records share a non-unique $h$-value.
   - *8th-moment single-list $H(6, 256)$ overflow bound:* Applying the 2-associated Stirling row $S_2(8, r) = [1, 119, 490, 105]$ with $C_{\mathrm{node}} = \lceil 1.02 m_{\mathrm{pad}} \rceil$, $C_{\mathrm{edge}} = \lceil 1.05 m_{\mathrm{pad}}/256 \rceil$, and $\Delta = C - \mu - 2 T_{\mathrm{dup}}$ across ONE list, all $P = 2^{48}$ nodes, `7` node checkpoints, and `6 × 256` edge bins yields exact rational $P_{\mathrm{ovf}} < 5.360 \times 10^{-9}$ and $P_{\mathrm{route}} < 9.9338 \times 10^{-5}$. Per-candidate Node-0 BSGS (`m_baby = 2^36`) is 100% deterministic (`0` loss).
4. **Combined Success Probability Conditional on H-SC & H-FP (`ledger.py`):**
   $$\Pr[\mathrm{success} \mid \text{H-SC, H-FP}] \ge 0.395 - P_{\mathrm{cap}} - P_{\mathrm{bad\_shift}} - P_{\mathrm{samp}} - P_{\mathrm{route}} \ge \mathbf{0.39478225} > \mathbf{0.394782} > 0.39.$$

---

## 5. Exact 7×122-Bit Special-Proth `red6_pm` 11-Mul Radix-8 1D NTT, `[0, 7q)^7` CRT7, and $H(6, 256)$ BPC Routing

Polynomial multiplications over $\mathbb{F}_p[X]$ up to length $B = 2^{79}$ (including residue-domain overlap-add and rational tree merges) have integer coefficients strictly bounded by $2 B (p - 1)^2 < 2^{841.401344}$. All 7 certified 122-bit Proth primes satisfy the exact special-Proth form $q_j = c_j \cdot 2^{85} + 1 = 2^{122} - d_j \cdot 2^{85} + 1 < 2^{122}$ ($q_0 = 1$) with deterministic Proth witnesses $g_j$:
- $c_j \in \{137438953469,\, 137438953383,\, 137438953371,\, 137438953265,\, 137438953251,\, 137438953131,\, 137438953089\}$,
- $d_j = 2^{37} - c_j \in \{3,\, 89,\, 101,\, 207,\, 221,\, 341,\, 383\}$,
- $g_j \in \{3,\, 5,\, 5,\, 3,\, 5,\, 5,\, 13\}$.

The CRT modulus $Q = \prod_{j=1}^{7} q_j$ has capacity `854.000000` bits, giving `12.598656` bits of headroom over $2 B (p - 1)^2$ ($X / Q < 2^{-12.598} < 1/6{,}200$) and direct 1D power-of-two NTTs up to length $2^{85}$.

### 5.1 Line-by-Line Scalar ARMv8.0-A Derivations of Core Multi-Limb Arithmetic Kernels

1. **15-Instruction `shoup15` (`[0, 32q) × [0, q) -> [0, 3.5q)`) & 6-Instruction Zero-Load `red6_pm` (`[0, 2^{128}) -> [0, 1.00001q)`):**
   Write $q = q_1 2^{64} + 1 = 2^{122} - d_j 2^{85} + 1 < 2^{122}$. For any precomputed twiddle $w \in [0, q)$ with $w' = \lfloor w \cdot 2^{128} / q \rfloor < 2^{128}$ and $x \in [0, 32q)$, `shoup15` computes $k = \lfloor x_0 w'_1 / 2^{64} \rfloor + \lfloor x_1 w'_0 / 2^{64} \rfloor + x_1 w'_1$ and $r = (x w - k q) \bmod 2^{128} \in [0, 3.5q) \subset [0, 4q)$ in 15 exact scalar ARMv8.0-A instructions (`umulh`, `umulh`, `mul`, `umulh`, `adds`, `adc`, `adds`, `adc`, `mul`, `umulh`, `madd`, `madd`, `madd`, `subs`, `sbc`).
   - **6-Instruction Special-Proth Reduction `red6_pm` (0 memory loads):** Writing any $x = x_{\mathrm{lo}} + x_{\mathrm{hi}} \cdot 2^{122} \in [0, 2^{128})$ ($x_{\mathrm{hi}} \le 63$) and applying $2^{122} \equiv d_j \cdot 2^{85} - 1 \pmod{q_j}$ gives:
     ```text
     1. lsr  xh, x1, #58                 # xh = x >> 122 in [0, 63]
     2. and  r1, x1, #0x3ffffffffffffff  # x_lo high limb (58 bits)
     3. mul  m,  xh, dj                  # xh * d_j <= 63 * 383 = 24,129
     4. add  r1, r1, m, lsl #21          # r1 += (xh * d_j) << (85 - 64)
     5. subs r0, x0, xh                  # subtract xh (zero underflow: xh >= 1 => r1 >= d_j*2^21 >= 1)
     6. sbc  r1, r1, xzr                 # exact output <= (2^122 - 1) + 63*d_j*2^85 - 63 < 1.00001*q_j < 2*q_j!
     ```
     Verified across all 7 primes on extremal $[0, 2^{128})$ inputs in `crt7_proth122.py`.

2. **11-Mul Proth-Shoup + `red6_pm` + Bias-Eliminated Lazy Radix-8 DIF & DIT (Bundled `r8_kernels.s`, Universal Exact-Pass Geometric-Sum Bound):**
   Each 8-element Radix-8 butterfly performs 12 Radix-2 butterflies across 3 stages:
   - **2×2 Circulant Trick (`12 -> 11` `shoup15`):** In DIF, with $d_1 = x_1 + 4q - x_5, d_3 = x_3 + 4q - x_7 \in (0, 8q)$, $(b_1, b_3) = \begin{pmatrix} W_8^1 & W_8^3 \\ W_8^3 & W_8^1 \end{pmatrix}\begin{pmatrix} d_1 \\ d_3 \end{pmatrix}$ since $-W_8^3 W_8^2 = W_8^1$. Computing $s = \mathrm{shoup15}(d_1 + d_3, c_+)$ and $t = \mathrm{shoup15}(d_1 + 8q - d_3, c_-)$ with $c_\pm = (W_8^1 \pm W_8^3)/2 \bmod q$ gives $b_1 = s + t \in [0, 7q)$ and $b_3 = s + 4q - t \in (0, 7.5q)$, eliminating 1 `shoup15` (`-15` insns). DIT uses the exact transpose on $(b_1, d_6)$ with $ic_\pm = (W_8^{-1} \pm W_8^{-3})/2 \bmod q$.
   - **Bias-Choice Subtraction Elimination:** Choosing $v_4 = x_0 + 12q - x_4$, $a_2 = u_0 + 12q - u_2$, $b_2 = v_4 + 4q - v_6$ in DIF guarantees $a_2 - a_3 > 0.5q$, $b_0 - b_1 > q$, $b_2 - b_3 > q$ (eliminating 3 biased adds); choosing $a_1 = y_0 + 16q - y_1$, $u_2 = a_0 + 12q - a_2$ in DIT eliminates 4 biased adds.
   - **Exact Universal Multi-Stage Pass Bound on Unmodified `r8_kernels.s` (Verified in `arm64_kernel_audit.py`):** Loop-interchanged (`k` outer, `blk` inner) with 2-register streaming twiddle loads and sequential lane scheduling (`2 stp + 2 ldp` spills), every legal call $(s_8, n_{\mathrm{blocks}}) \ge (1, 1)$ executes exact `25` fixed prologue/epilogue insns, `14` insns per outer `k` iteration, and `304` (DIF) or `303` (DIT) inner-loop insns:
     $$\mathrm{Ir}_{\mathrm{DIF}}(s_8, n_{\mathrm{blocks}}) = 25 + 14 s_8 + 304 s_8 n_{\mathrm{blocks}}, \qquad \mathrm{Ir}_{\mathrm{DIT}}(s_8, n_{\mathrm{blocks}}) = 25 + 14 s_8 + 303 s_8 n_{\mathrm{blocks}}.$$
     Across any local pass of $k \ge 1$ consecutive Radix-8 stages on $N_{\mathrm{loc}}$ elements per active processor, the outer strides satisfy $s_{8,j} \le N_{\mathrm{loc}} / 8^{j+1}$ ($j = 0, \dots, k-1$), giving the exact integer geometric-sum bound
     $$\sum_{j=0}^{k-1} 14 s_{8,j} \le 14 \cdot \frac{N_{\mathrm{loc}}}{8} \sum_{j=0}^{k-1} 8^{-j} < 14 \cdot \frac{8}{7} \cdot \frac{N_{\mathrm{loc}}}{8} = 16 \cdot \frac{N_{\mathrm{loc}}}{8}.$$
     Summing over all $P_{\mathrm{act}}$ active processors ($P_{\mathrm{act}} N_{\mathrm{loc}} = N$) proves the universal pass upper bound **`(N // 8) * (304 * k + 16) + 25 * k * P_act`** (verified dynamically on 1-stage $N = 8$: `343 <= 345` DIF, `342 <= 345` DIT; and 2-stage $N = 64$: `2569 + 2471 = 5040 <= 5042` DIF, `2561 + 2463 = 5024 <= 5042` DIT!). Leftover Radix-4 (`104/4 = 26.0 -> 29` Ir) and Radix-2 (`29 -> 38` Ir) use `red6_pm` and bias elimination identically.
   - **Split Per-Element Overhead, Pruned Forward DIF, & Exact `166`-Insn INTT Stage-1 (`m = 1`) Skip (`_r8_dit_m1_skip_asm`):** Outer stage overhead is **`ir_ntt_elem_oh_fwd = 8` Ir** on forward DIF and **`ir_ntt_elem_oh_inv = 26` Ir** on inverse DIT (`15`-insn `shoup15` + `5` mem/loop + `6` setup, zero cond-sub). Pruned top-$t$ forward DIF copies charge **`24` Ir** (`19` literal). For inverse DIT entering directly from `mont122_lazy` (`[0, 1.25q)`), whenever `stages[-1] >= 3` and `3 | stages[-1]`, bundled `_r8_dit_m1_skip_asm` executes exact dynamic count $18 + 166 n_{\mathrm{blocks}} \le 25 + 166 n_{\mathrm{blocks}}$, replacing a regular R8 stage (`>= 25 + 304 n_blocks`) for an exact conservative saving of **`304 - 166 = 138` Ir per 8-element block** (verified at $N = 8$: `184 <= 207` and 2-stage $N = 64$: `1346 + 2561 = 3907 <= 3938`). Audited bit-exact in `arm64_kernel_audit.py`.

3. **Lazy `[0, 4q)^2 -> [0, 1.25q)` Proth-122 Montgomery Mul (`33 <= 36` Ir) & Fused $X$-Shift Ratmerge (`190 <= 210` Ir):**
   Pointwise multiplication uses the 28-instruction 2-limb Proth-$2^{85}$ lazy Montgomery multiplier (`14` schoolbook + `7 + 7` Proth steps with $-q^{-1} \bmod 2^{64} = -1$). Exact worst-case intermediate and output bounds for ALL $a, b \in [0, 4q)$ (explicitly tested at `(4q-3, 4q-5)` and `(4q-1, 4q-1)` in `crt7_proth122.py`):
   $$a b + (2^{128} - 1) q < 16 q^2 + (2^{128} - 1) q < 2^{251} < 2^{256}, \qquad t = \frac{a b + m q}{2^{128}} < \left(1 + \frac{16 q}{2^{128}}\right) q < 1.25 q < 2 q.$$
   Adding `2 ldp + 1 stp + 2` loop ctrl = `33 <= 36` Ir (`ir_pw_mul_122 = 36`). Fused $X$-shift rational tree merges (`3 mont122 + 4 shoup15 + 2 red6_pm + adds/mem`) take **`190` literal insns** -> charged at **`ir_pw_ratmerge_122 = 210` Ir** (`+10.5%`).

4. **Bundled 433-Insn `fwd_modq7_asm.s` (`<= 445` Ir, `+2.8%`) & 514-Insn `[0, 7q_j)^7` `explicit_crt7_asm.s` (`<= 525` Ir, `+2.1%`):**
   - **`fwd_modq7_asm.s`:** Split 6-limb $x \in [0, p)$ once into `(c0: 121b, c1: 128b, c2: 128b, c3: 4b <= 13)` via `1 and + 4 extr + 1 lsr`. For each prime $q_j$, form $S = (c_0 \ll 128) + c_1 w_1 + c_2 w_2 + c_3 w_3 < 2^{252}$ (`2` `2x2` muls/prime) and run one 2-step Proth Montgomery reduction, landing strictly in $[0, 3.501 q_j) \subset [0, 4 q_j)$. Dynamically executed bit-exact from bundled `fwd_modq7_asm.s` in `arm64_kernel_audit.py`: **`433` exact scalar insns** (incl. prologue/epilogue & `ret`) -> charged at **`ir_fwd_modq7 = 445` Ir** (`+2.8%`).
   - **`explicit_crt7_asm.s` (`[0, 7q_j)^7` direct preweighted input domain):** Fusing $M_j^{-1} \bmod q_j$ into INTT exit scaling lands pure 2-limb overlap-add directly in preweighted $[0, 7 q_j)^7$. Because $0 \le u_j/q_j - (u_j \gg 64)/2^{58} < 2^{-25}$ and $X/Q < 2^{-12.598}$, the 8-instruction mul-free estimator $k_{\mathrm{est}} = (\sum_{j=0}^6 (u_j \gg 64) + 2^{55}) \gg 58$ recovers exact $k \in [0, 48]$, followed by 8-limb accumulation $A < 2^{509} < 2^{512}$ and 2-step CIOS Montgomery reduction mod $p$ + branchless `-p`. Dynamically executed bit-exact from bundled `explicit_crt7_asm.s` in `arm64_kernel_audit.py`: **`514` exact scalar insns** -> charged at **`ir_crt7_modp = 525` Ir** (`+2.1%`). Pure 2-limb overlap-add takes `7` literal insns -> **`ir_res_overlap_add = 10` Ir** (`+42.9%`).

5. **2-Stage 8-Wise $P_{167}$ Hash (`550 <= 620` Ir), $H(6, 256)$ Histogram/Pointer-Scatter (`19 <= 32` Ir), and 32B LSD Radix Pass (`21 <= 40` Ir):**
   - **`hash_p167`:** Because $P_{167} = (2^{39} - 41)\cdot 2^{128} + 1$ has $(q_2, q_1, q_0) = (2^{39}-41, 0, 1)$, one 3-limb lazy Proth Montgomery mul takes `55` literal insns (`3` compress + `7` Horner = `550 <= 620` Ir, `+12.7%`).
   - **$H(6, 256)$ Histogram + Pointer-Scatter (`part_32b`):** Pass 1 (Histogram, `7` insns: load key word, `ubfx` 8-bit coordinate digit, increment `cnt[d_k]` in `2 KiB` L1 table) + Pass 2 (Branchless Pointer-Scatter, `10` insns: `2 ldp` 32B record, `ubfx`, `ldr dst`, `2 stp` directly into `next` or `send_pool`, inc/str pointer) + `2` loop/amortized tail zeroing = **`19` literal insns** -> charged at **`ir_part_32b = 32` Ir** (`+68%` margin).
   - **16-bit LSD radix pass on 32B records (`radix32_local`):** `7` histogram + `14` scatter (`2 ldp + 2 stp`) = `21` literal insns -> charged at **`ir_radix32_local = 40` Ir** (`+90%` margin).

### 5.2 Direct 1D Subtree-Localized & Global $H(6, 256)$ $R$-ary BPC Routing (`5.01x` Less NTT Routing)

For any cyclically striped 1D array of length $N = 2^m \le 2^{85}$ over a subcube of dimension $d_s \in [0, 48]$ embedded inside $H(6, 256)$ ($b = 8$, $R = 256$, $k_{\mathrm{loc}} = m - d_s \ge 1$):
- **Node-local ($d_s = 0$, $m \le 31$):** `0` hops, $\lfloor m/3 \rfloor$ Radix-8 + exact leftover R4/R2 stages.
- **$R$-ary BPC coordinate swap:** Swapping one 8-bit local index digit $j_d$ with processor coordinate $u_k \in \{0, \dots, 255\}$ moves strictly the elements with $j_d \neq u_k$: a deterministic fraction $(255/256) N$ executed in `255` 1-factorization lockstep rounds (`peer = u ^ (delta << 8k)`). Because the target digit $u_k \oplus \delta$ is fixed for each round $\delta$, each processor streams directly at constant stride into its `64 KiB` edge window (`< 0.5` literal pointer/loop insns/elem outside bulk `ldp`/`stp` -> charged at `ir_bpc_stage_oh = 2` Ir). Across $d_s$ subcube bits ($\lfloor d_s/8 \rfloor$ full 256-ary coordinates + 1 partial $2^{d_s \bmod 8}$-ary coordinate), 1-Swap 2-Pass ($d_s \le k_{\mathrm{loc}}$) and whole-coordinate-aligned 2-Swap 3-Pass ($k_{\mathrm{loc}} < d_s \le 48$, assigning the bottom $s_{\mathrm{lo}} = \lceil \lfloor d_s / 8 \rfloor / 2 \rceil$ full coordinates to Swap 2 and the remaining top coordinates to Swap 1 so no 8-bit coordinate is ever split across two swaps, with $p_2, p_3 \le 24 \le k_{\mathrm{loc}}$) execute exact $\lfloor d_s/8 \rfloor \cdot \frac{255}{256} N$ (+ partial coordinate) element-hops. At global $d_s = 48$, $p_2 = p_3 = 24 = 3 \times 8$ aligns to **3 exact $H(6, 256)$ coordinates per half-swap** and **zero leftover R4/R2 stages** in Passes 2 and 3, cutting BPC routing cost from `240 N` Ir on $H(48, 2)$ down to **`47.859375 N` Ir** (`5.01x` cut at `hop_word = 3, bpc_stage_oh = 2`). Verified bit-exact on $H(2, 4)$ (`2-Swap 3-Pass`), odd-coordinate $H(3, 4)$ (`N = 1024`, `s_hi = 1 / s_lo = 2`, both linear and fused $X$-shift), and $H(1, 4)$ (`1-Swap 2-Pass`) in `hypercube_verify.py`.

---

## 6. Literal $P = 2^{48}$-Processor ARMv8.0-A 48-Bit-VA $H(6, 256)$ Cost Model & Complete Ledger

Under `classical-group-work-v2.json` and `COST_MODEL.md`, analytical scalar AArch64 instruction bounds are summed across all $P = 2^{48}$ processors and normalized by the fixed BLS12-381 dense $\mathbb{F}_{p^{12}}$ reference unit $C = 20{,}000$ scalar instructions.

### 6.1 Native ARMv8.0-A 48-Bit-VA Machine & $H(6, 256)$ Shared-RAM Neighbor Interconnect

- **Processors & Addressing:** $P = 2^{48}$ identical standard scalar ARMv8.0-A 64-bit processors indexed $u = (u_5, \dots, u_0) \in \{0, \dots, 255\}^6$. Every processor's concurrent memory footprint across all 6 phases is strictly $\le 131{,}968{,}093{,}534{,}976\text{ B} < 2^{46.907183}\text{ B} \approx 120.024\text{ TiB} < 256\text{ TiB} = 2^{48}\text{ B}$ (`46.88%` of native ARMv8.0-A 48-bit user VA). Zero non-native instructions.
- **$H(6, 256)$ Shared-RAM Neighbor Windows & Bulk `ldp`/`stp` Lockstep Execution (`3` Ir/word, `+19.8%` margin):** Each direct $H(6, 256)$ edge $\{u, u \oplus (\delta \ll 8k)\}$ (`1,530` neighbors/node) has a `64 KiB` double-buffered shared-RAM window (**`95.625 MiB`/node**). Synchronous batches of $2{,}040$ 64-bit words execute `2.504` literal scalar instructions per word per node, charged at **`3` Ir/word** (`6`/`12`/`24`/`228` Ir per 122b/32B/64B/608B transfer).
- **Explicit Distributed NTT Twiddle Construction & Disjoint 6-Buffer Residency Schedule (`compute_twiddle_schedule_exact`):** Changing global transform length $N \to N/2$ shifts first-pass node-dependent twiddles from $\omega_N^{e(u + P k)}$ to $\omega_N^{2e(u + P k)}$, so **zero cross-length or cross-subcube prefix reuse is assumed**. Each `(w, w')` entry is emitted via bundled `_shoup_twid_build_loop_asm` (`19 + 57 \cdot \mathrm{cnt} \le 76 \cdot \mathrm{cnt}` dyn insns -> charged at **`150` Ir/entry**, `+163%` loop margin, plus **`200,000` Ir/layer**). All 6 twiddle buffers are simultaneously resident and disjoint (`22.818 TiB`/node = `25,089,051,460,928` B): `twid_local[1..31]` (`3.500 TiB`), `twid_global[B,2B,4B,8B]` (`16.693 TiB`, cold build `ir_twid_cold = 2.930e28` Ir), and `twid_subtree_scratch` (`2.625 TiB`), rebuilt online for our single subproduct tree (`ir_twid_tree_online = 9.394e28` Ir) and single Newton (a) inversion (`ir_twid_newt_online = 3.858e27` Ir). Combined twiddle construction across all phases is `1.271e29` Ir (`1.982%` of total work), verified across 10 changing-length/subcube BPC regimes in `arm64_kernel_audit.py`.
- **Global Barriers & Win8 Tables:** `20,000` explicit 6-stage $H(6, 256)$ barriers + `1,024`-word broadcast (`25` Ir/w) and 5 Fixed-Base Win8 $\mathbb{G}_T$ tables (`1,000,000,000` Ir/node, `22.5 MiB` inside `32 MiB` fixed RAM).

### 6.2 Analytical Scalar AArch64 Kernel Bounds

| Operation | Charged `Ir` | First-Principles Scalar ARMv8.0-A Derivation (Sections 5.1 & 6.1) |
| --- | ---: | --- |
| `hop_word` / `hop_barrier` | `3` / `25` | Bulk `ldp`/`stp` lockstep (`2.504 <= 3` Ir/w, `+19.8%`); unamortized 1-word barrier (`25` Ir/w) |
| `hop_122b` / `hop_32b` / `hop_608b` | `6` / `12` / `228` | Bulk `ldp`/`stp` lockstep transfers: $2 \times 3$, $4 \times 3$, $76 \times 3$ Ir/node/hop |
| `bpc_stage_oh` | `2` | Constant-stride $R$-ary BPC pointer/loop overhead per stage (`< 0.5 <= 2` Ir/elem/stage) |
| `r8_inner_per8` / `r8_s8_geom_per8` / `r8_call_proepi` | `304` / `16` / `25` | `r8_kernels.s`: exact $(N/8)(304 k + 16) + 25 k P_{\mathrm{act}}$ via $\sum 14 s_{8,j} \le 14(8/7)(N_{\mathrm{loc}}/8) = 16(N_{\mathrm{loc}}/8)$ |
| `bfly_r4_equiv_122` / `bfly_r2_122` | `29` / `38` | Leftover R4 (`104/4 = 26.0 <= 29` Ir); leftover R2 (`29 <= 38` Ir) |
| `ntt_elem_oh_fwd` / `ntt_elem_oh_inv` | `8` / `26` | Fwd outer setup (`8`); Inv `shoup15` $N^{-1} R M_j^{-1}$ (`15`) + mem/loop (`5`) + setup (`6`) = `26` (0 cond-sub) |
| `pruned_fwd_elem` / `intt_s1_save_per8` | `24` / `-138` | Pruned top-$t$ DIF (`19 <= 24` Ir); `_r8_dit_m1_skip_asm` ($18 + 166 n_{\mathrm{blocks}}$ vs $25 + 304 n_{\mathrm{blocks}}$, `-138`/8) |
| `pw_mul_122` / `pw_ratmerge_122` | `36` / `210` | Lazy `[0,4q)^2` `mont122` (`33 <= 36`); fused `X`-shift ratmerge w/ `red6_pm` (`190 <= 210`, `+10.5%`) |
| `fwd_modq7` / `crt7_modp` | `445` / `525` | Bundled `fwd_modq7_asm.s` (`433 <= 445`, `+2.8%`); `explicit_crt7_asm.s` (`514 <= 525`, `+2.1%`) |
| `res_overlap_add` / `fp_addsub` | `10` / `60` | Pure 2-limb `[0,3.5q)+[0,3.5q)->[0,7q)` add (`7 <= 10`, `+42.9%`); 6-limb $\mathbb{F}_p$ add/sub (`<= 60`) |
| `hash_p167` / `pack_rec32` | `620` / `64` | `10 x 55 = 550 <= 620` Ir (`+12.7%`); pack 32B rec (`167b K + 88b idx_u + 1b valid`) |
| `fp_mul` / `scalar_mul_r` / `scalar_inv_r` | `750` / `350` / `180,000` | 6-limb $\mathbb{F}_p$ mul (`~2x` `blst_fp_mul`); 4-limb mod $r$; Fermat $(1-h)^{r-2} \bmod r$ |
| `gt_mul` / `frob` | `23,000` / `15,000` | Pinned `blst_fp12_mul = 22,996` Ir rounded up; Frobenius (`10` $\mathbb{F}_p$ muls + sign flips) |
| `gt_exp` (Win8) / `gt_exp_var` | `1.6M` / `11.75M` | Fixed-base Win8 (`713K <= 1.6M`); variable-base 255-bit binary exp (`<= 11.73M <= 11.75M`) |
| `orbit_leaf` (Trace-Newton deg-12) | `550,000` | `16` $\mathbb{F}_{p^{12}}$ + `135` $\mathbb{F}_p$ muls (`422K–469K <= 550,000` Ir, `0` Frobenius) |
| `part_32b` / `radix32_local` | `32` / `40` | 256-bin Histogram + Pointer-Scatter (`19 <= 32`, `+68%`); 16b LSD pass on 32B rec (`21 <= 40`, `+90%`) |
| `radix608_local` / `merge_scan32` | `800` / `80` | Node-0 608B BSGS baby-table 16b LSD pass; linear local equal-key run scan (`<= 35 <= 80`) |
| `bsearch_608b` / `tbl_rec_build` | `600` / `500` | 72-word comparison probe; 608B record write |
| `shoup_twid_build` / `twid_layer_init` | `150` / `200,000` | `_shoup_twid_build_loop_asm` (`19+57*cnt <= 76*cnt <= 150*cnt`, `+163%` loop); layer exp + pairs (`<50K`) |

**Itemized Cold-Start Setup, Constructive Online Parameter Search & Final Verification on Node 0 (`500,000,000` Ir):**
- Deterministic online construction from public `(p, r, u_bls)` (`0` bytes advice, executed live from scratch in `evidence.py:construct_online_parameters_from_pr`):
  1. Factor $r - 1 = u_{\mathrm{bls}}^2 (|u_{\mathrm{bls}}| - 1)(|u_{\mathrm{bls}}| + 1)$ via exact odd trial division up to $\sqrt{n}$ on the three $\le 64$-bit integers (`453,190 + 1,254,204 + 429,633 = 2,137,027` steps × `20` Ir = `42,740,540` Ir; proving primality of all remaining cofactors deterministically).
  2. Enumerate all `152,064` divisors (`71,424` divisible by `12`) and select $d = \max\{d' : 12 \mid d' \mid (r - 1),\, d' < 2^{79}\} = 602998594393581220931448$ (`152,064 * 50 = 7,603,200` Ir).
  3. Scan $g_r = 2, 3, \dots$ for the smallest primitive root mod $r$ (finds $g_r = 7$ and $\omega_d$ in `19` exact 255-bit modexps × `150,000` Ir = `2,850,000` Ir).
  4. Scan $d_{\mathrm{step}} = 3, 5, \dots$ ($q = (2^{37} - d_{\mathrm{step}})2^{85} + 1$, small-prime sieve $\le 29$, Proth witnesses $g \in \{3,5,7,11,13\}$) for the first 7 special-Proth primes (`191` odd cands, `265` 122-bit modexps × `20,000` Ir = `5,319,100` Ir).
  5. Scan $d_{167} = 1, 3, \dots$ ($P_{167} = (2^{39} - d_{167})2^{128} + 1$) for the first 167-bit Proth prime (`21` odd cands, `27` 167-bit modexps × `40,000` Ir = `1,082,100` Ir) + 7 Explicit CRT7 extgcd/constants (`500,000` Ir).
  Subtotal counted online construction: `60,094,940` Ir (verified live in `evidence.py`), conservatively charged at **`200,000,000` Ir** (`+232%` margin).
- Canonical UTF-8 JSON decoding of $P \in \mathbb{G}_1 \setminus \{\infty\}$ ($[r]P = \infty$, `~4M` Ir) and polynomial-basis $z \in \mathbb{G}_T$ ($z \neq 0, z^r = 1$, `~12M` Ir, plus $\phi^{-1}(z)$): `25,000,000` Ir.
- One cold-start Optimal Ate pairing $g = e(P, Q_0)$ (using supplied $P$): `60,000,000` Ir.
- Bounded rejection sampling (`<= 896` compares, `5M`) + initial base exps ($g^\alpha, g^\beta, z g^\alpha$, `24M`) + final $Q = [a]Q_0$ (`15M`), 12-coeff $e(P, Q) = z$ verification (`60M`), & JSON encode (`1M`): total setup conservatively bounded at **`500,000,000` Ir** (`28.8974` bits).

### 6.3 Total Computation Breakdown at Single-List Headline $(d, M_+ = M_- = 36 S_1, L = 1)$

| Component | $\log_2(\text{Ir})$ | Share of Total |
| --- | ---: | ---: |
| `series_exp` (Single-List Multi-Chunk Overlap-Add `os=8, c=6`, exact-pass R8, `[0,7q)^7` CRT7, length-$B$ wrap) | `101.4890` | `55.498%` |
| `subprod_tree` (ONE 341-leaf tree, pruned fwd + `X`-shift + online subtree twiddle rebuilds) | `100.0682` | `20.729%` |
| `newton_inv` (ONE Step-2-reuse doubling + `B->2B->4B->7B` + `I_0..I_5` + online Newton (a) twiddles) | `99.1009` | `10.602%` |
| `radix_bucket_sort_merge` (Single-List $P_{167}$ + 6-stage $H(6, 256)$ routing + 8-pass radix + $\binom{\mathrm{run}}{2}$ scan + gather) | `98.3900` | `6.477%` |
| `hcube_ntt_route` (Subtree & Global $H(6, 256)$ $R$-ary BPC at `3` Ir/w, reflection, gather/scatter) | `97.4123` | `3.289%` |
| `leaves_orbit` ($d / 12$ Trace-Newton deg-12 leaves + Win8 `gt_exp`, 100% node-local) | `97.2537` | `2.947%` |
| `coord_barriers_twid` (`20,000` barriers + broadcast + cold-start `local[1..31]` & `global[B,2B,4B,8B]` twiddles + Win8) | `94.5647` | `0.457%` |
| `verify_cands` (worst-case `2^22` candidates × Node-0 local `m_baby = 2^36` BSGS + `m_giant = 731.2B` giant steps) | `85.0530` | `0.001%` |
| `verify_tbl` (eliminated: no Phase-1 global BSGS table) | `0.0000` | `0.000%` |
| `setup_final` (constructive online search `<= 200M`, JSON validation, $g=e(P, Q_0)$, $Q=[a]Q_0$ & $e(P, Q)=z$) | `28.8974` | `< 0.001%` |
| **Total scalar AArch64 instructions (summed across all $2^{48}$ processors)** | **`102.338453`** | **`100.000%`** |
| **Normalized score $\log_2(\text{Ir} / 20{,}000)$** | **`88.050741`** | **Claimed bound: `88.050750` (`+0.000009` bits / `+0.00065%` reserve)** |

Exact integer check (zero floating-point logarithms): $T = 6411270241435480529801998828869$ satisfies $T^{4000} \le 20000^{4000} \cdot 2^{352203}$ ($T / 20{,}000 \le 2^{88.050750}$).

---

## 7. Exact-Integer Per-Node (`< 2^48` B) & Total 6-Phase Peak Memory Schedule and Limitations

Using exact Python integer arithmetic (`ledger.py`) across all $P = 2^{48}$ processors, with resident per-node fixed allocations of `22.818 TiB` (disjoint 6-buffer Proth-Shoup `(w, w')` layout: `3.500 TiB` `twid_local[1..31]` + `16.693 TiB` `twid_global[B,2B,4B,8B]` + `2.625 TiB` `twid_subtree_scratch`, zero phase aliasing) + `95.625 MiB` (`1,530` × `64 KiB` $H(6, 256)$ edge windows) + `32 MiB` (5 Win8 tables + code + histograms + stack):

| Phase | Concurrent Live Per-Node Buffers ($B_{\mathrm{loc}} = 2^{31}$, $S_{1,\mathrm{loc}} = 7 \cdot 2^{31}$, $m_{\mathrm{pad}} \approx 2^{39.98}$, 32B recs) | Per-Node $\log_2(\text{B})$ | Total $\log_2(\text{B})$ |
| --- | --- | ---: | ---: |
| Phase 1 (`setup`) | Fixed local only (`22.818 TiB` twid + `95.6 MiB` edges + `32 MiB`; zero global BSGS baby table) | `44.5122` | `92.5122` |
| Phase 2 (`tree_dfs`) | Single tree DFS stack ($6 B_{\mathrm{loc}} \cdot 64$ B) + 1D CRT7 scratch ($320 B_{\mathrm{loc}}$ B) + fixed | `44.5966` | `92.5966` |
| Phase 3 (`newton`) | Single Newton $I_0 \dots I_5$ & polys ($8 S_{1,\mathrm{loc}} \cdot 64$ B) + $\widehat{D}_B$ + scratch + fixed | `45.0241` | `93.0241` |
| Phase 4 (`streaming`) | Single 32B list + polys/fold ($10 B_{\mathrm{loc}} \cdot 64$ B) + 7× 7-prime `8B` caches + $\widehat{D}_B$ + tail + fixed | `46.1087` | `94.1087` |
| **Phase 5 (`list_sort`)** | **$2 C_{\mathrm{node}}$ (`cur` + `next`) + $255 C_{\mathrm{edge}}$ (`send_pool`) × 32B + fixed (PEAK)** | **`46.9072`** | **`94.9072`** |
| Phase 6 (`verify`) | $\max(2 C_{\mathrm{node}} \cdot 32\text{ B},\; 2 \cdot 2^{36} \cdot 608\text{ B}$ Node-0 BSGS double-buf$)$ + `128 MiB` (`2^22` cand buf) + fixed | `46.6268` | `94.6268` |

- **Exact integer per-processor peak RAM (Phase 5):** `131968093534976` bytes ($\le 2^{46.907183}\text{ B} \approx 120.024\text{ TiB}$), strictly `< 281474976710656` bytes (`256 TiB` = $2^{48}$ B, `46.88%` of native ARMv8.0-A 48-bit user VA).
- **Exact integer total peak RAM across all $P = 2^{48}$ processors:** `37145716054307042239767904256` bytes ($\le 2^{94.907183}$ bytes).

**Limitations:**
1. **Two Disclosed Fixed-Instance Heuristics (H-SC & H-FP):** Single-list self-collision conditions `0.394782` on H-SC ($|U(H, M)|/r \ge 0.395$ vs Poisson `0.413541`) and H-FP ($K_{\mathrm{coll}} \le 2^{150}$ vs random expectation $\approx 2^{-29.98}$). Toy/medium calibrations support plausibility across real BLS12 curves up to $r = 2{,}083{,}693$ (H-SC) and `10b`–`381b` primes (H-FP), but do not prove or measure production $|U(H, M)|$ or $K_{\mathrm{coll}}$ at $d \approx 2^{79}$.
2. **Physically unrealizable aggregate machine:** $P = 2^{48}$ processors with total peak storage $\le 2^{94.907183}$ bytes cannot be constructed physically; all scalar instructions, transfers, BPC stages, twiddle builds, radix stages, BSGS, and barriers are charged in summed scalar ARMv8.0-A instructions per `classical-group-work-v2.json`.
3. **Scope of executable experiments:** `evidence.py` verifies all algebraic identities, self-contained Optimal Ate pairing against pinned BLS12-381 `py_ecc` v8.0.0 known-answer vectors (`e(P0, Q0)` and `e([7]P0, [11]Q0)`) and an independent direct `PyEccFQ12` `f^((p^12-1)/r)` final exponentiation (also running live `py_ecc` v8.0.0 when installed, reported transparently in `live_pyecc_checked` rather than assumed in stdlib-only sandboxes), FAPI-1 non-generator reduction, and $K_{\mathrm{coll}}$ invariance, strict canonical UTF-8 JSON `{P, z} -> {Q}` wire codec (`z = 1 -> Q = null` and 14 malformed/cofactor/non-GT rejections), scalar ARMv8.0-A opcode auditing and bit-exact dynamic execution (`arm64_kernel_audit.py`) of all 6 bundled `.s` kernels (including exact 2-stage $N = 64$ `5040 <= 5042` geometric-sum pass verification), 10-regime distributed BPC twiddle schedule verification, Newton + `os=8, c=6` streaming, $H(2,4)/H(3,4)/H(1,4)$ BPC + single-list packed 32B routing & early-terminated $\binom{\mathrm{run}}{2}$ scan + Node-0 608B local radix sort & binary search, toy Single-List E2E solver (incl. $h = -1$ mirror recovery and per-candidate BSGS across all 60 elements of $H$), and H-SC + H-FP calibration at toy/accessible scales; production complexity and probability bounds rest on Sections 4-6 and the exact-integer ledger.

---

## 8. Executable Verification (`evidence.py`)

The declared experiment `verify_fapi1` (`evidence.py`, pure Python 3 stdlib) emits `checks_ok=true` with exact integer certification of $T^{4000} \le 20000^{4000} \cdot 2^{352203}$, per-node peak RAM (`131968093534976 < 2^48` B), total peak RAM (`<= 2^94.907183` B), preprocessing (`<= 2^80.276946` units), and `success_probability >= 0.394782 > 0.39`.
