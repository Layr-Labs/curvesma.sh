# Zero-Heuristic 12-Fold 4D Cyclotomic Voronoi Attack on `bls12-381-fixed-g1-invert-g2` (`voronoi-z12-gt-v1`)

## 1. Overview and Certified Summary

Given a uniform non-identity point $P \in G_1 \setminus \{\mathcal{O}\}$ and an independently uniform target $z \in G_T$ (including $z = 1$), `voronoi-z12-gt-v1` solves fixed-argument pairing inversion into $G_2$ (FAPI-1: find $Q \in G_2$ such that $e(P, Q) = z$ for that exact $P$) on a flat 64-bit 2D mesh of $N_{\text{nodes}} = 2^{72}$ scalar AArch64 processors (`C = 20,000` scalar AArch64 instructions per dense $\mathbb{F}_{p^{12}}$ multiplication unit) with **zero heuristics**:

- **Submitted `time_log2` bound:** **`127.354325321331`** (exact reduced rational `127354325321331 / 1000000000000`; standalone pure-instruction 3-level Karatsuba sensitivity without $H = 1$: `127.825728`).
- **Preprocessing work:** **`<= 2^126.350334`** target-group-operation equivalents (one-instance setup, `g = e(P, Q_0)`, `DC ZVA` zeroing, and full baby-table construction/routing, charged in full to the single instance without amortization across $P$).
- **Peak cluster storage:** `54,812,681,829,344,771,860,305,791,488,833,283,194,880` bytes ($\le \mathbf{2^{135.332705}}\text{ B}$ across $2^{72}$ nodes; $\le 2^{63.332705}\text{ B} < 2^{64}\text{ B}$ per node).
- **Nonuniform advice:** **0 bytes** ($\log_2(\max(1, \text{advice})) = 0$).
- **Unconditional success probability:** **$\ge 0.409646720 > 0.39$** over independent uniform $(P, z) \in (G_1 \setminus \{\mathcal{O}\}) \times G_T$ and fresh algorithm coins.

---

## 2. Reduction to $G_T$ and 4D Cyclotomic Voronoi Algorithm

1. **Validation, Identity Fast-Path, and Instance-Specific Base $g = e(P, Q_0)$:**
   Node $(0,0)$ decodes $(P, z)$ canonically, verifies $P \ne \mathcal{O}$, $y_P^2 \equiv x_P^3 + 4 \pmod p$, $[r]P = \mathcal{O}$, $z \ne 0$, and $z^r = 1$. If $z = [1, 0, \dots, 0]$, output $Q = \text{null}$ ($\mathcal{O} \in G_2$) immediately and halt. Otherwise evaluate $g = e(P, Q_0) = \texttt{pairing}(Q_0, P, \texttt{final\_exponentiate=True})$ using the exact pinned `py_ecc` v8.0.0 Miller schedule (`machine.md`). Since $P \in G_1 \setminus \{\mathcal{O}\}$ and $Q_0$ generates $G_2$ of prime order $r$, bilinearity and non-degeneracy imply $g \in G_T \setminus \{1\}$ generates $G_T$, so there is a unique $a \in \{1, \dots, r - 1\}$ with $g^a = z$, and $Q := [a]Q_0 \in G_2$ satisfies $e(P, Q) = e(P, Q_0)^a = g^a = z$ for the exact supplied $P$.
2. **Cyclotomic Ring Action on $G_T$:**
   Since $3p = (u - 1)^2 r + 3u \equiv 3u \pmod r$ and $\gcd(3, r) = 1$, $p \equiv u \pmod r$. Hence the $p$-power Frobenius $\pi(w) = w^p$ satisfies $\pi^k(g^x) = g^{x u^k \bmod r}$ for all $k \in \{0, \dots, 11\}$. Identify $\mathbb{Z}[\zeta_{12}] = \mathbb{Z}[X]/(X^4 - X^2 + 1) \cong \mathbb{Z}[\zeta_6] \oplus \zeta_{12} \mathbb{Z}[\zeta_6]$ ($\zeta_6 = \zeta_{12}^2$) via $(a_0, a_1, a_2, a_3) \mapsto E + \zeta_{12} O$ where $E = a_0 + a_2 \zeta_6$ and $O = a_1 + a_3 \zeta_6$, with evaluation homomorphism $\Phi_{12}(a) = (a_0 + a_1 u + a_2 u^2 + a_3 u^3) \bmod r$ and positive-definite quadratic form:
   $$Q_4(a_0, a_1, a_2, a_3) := Q_2(a_0, a_2) + Q_2(a_1, a_3) = (a_0^2 + a_0 a_2 + a_2^2) + (a_1^2 + a_1 a_3 + a_3^2).$$
   Fix $R_{\text{cut}} = \lfloor (u^2 - 1)/4 \rfloor$, $m = 4{,}790{,}000{,}000$, and $R_Q = \lceil (\lceil \sqrt{R_{\text{cut}}} \rceil / m + \sqrt{2/3}_{\text{hi}})^2 \rceil$.
3. **Baby Phase on the Exact 1/12 Domain $\mathcal{B}_{12,+}$:**
   Let $\mathcal{B}_+ = \{(\Delta a, \Delta b) \in \mathbb{Z}^2 : \Delta a \ge 1, \Delta b \ge 0, 2\Delta a + \Delta b \le m, \Delta a + 2\Delta b \le m\}$ ordered lexicographically by $(\Delta b, \Delta a)$. Define:
   $$\mathcal{B}_{12,+} = \{(E_1, 0) : E_1 \in \mathcal{B}_+\} \;\sqcup\; \{(E_1, \zeta_6^c E_1) : E_1 \in \mathcal{B}_+,\; c \in \{0,1,2\}\} \;\sqcup\; \{(E_1, \zeta_6^c E_2) : E_1 <_{\text{lex}} E_2 \in \mathcal{B}_+,\; c \in \{0..5\}\},$$
   of exact size $|\mathcal{B}_{12,+}| = 3|\mathcal{B}_+|^2 + |\mathcal{B}_+|$. Partition $\{0, \dots, |\mathcal{B}_{12,+}| - 1\}$ into $2^{72}$ contiguous slices of $\lceil |\mathcal{B}_{12,+}| / 2^{72} \rceil$ elements per node; along each horizontal row of $E_1$, consecutive points multiply by $g^1 = g$ (`H = 1` `blst_fp12_mul` per step). Each node computes the 32-mul 12-way canonical 12-tuple $\tilde{K}(w) = \min_{\text{lex}}\{\widetilde{\pi^k(w)}\}_{k=0}^{11}$, compresses $y = (\tilde{K}_0 + \sum_{t=1}^{11} \alpha_t \tilde{K}_t) \bmod p$, hashes $h_3(y) = ((c_2 y + c_1)y + c_0) \bmod p$, executes the 2-hop lockstep XOR exchange, and inserts `(tag128, 1 | baby_idx_126b)` into the 16-slot home bucket.
4. **Giant Phase on $\mathcal{Q}_4$ and Output Verification:**
   Define $\mathcal{Q}_4 = \{q \in \mathbb{Z}^4 : Q_4(q) \le R_Q\}$. Node $u$ processes outer triples $(q_3, q_1, q_2)$ matching its 3D stride-$2^{24}$ residue class, stepping $G_q = z \cdot g^{-m \Phi_{12}(q)}$ across contiguous $q_0 \in [q_{0,\min}, q_{0,\max}]$ by multiplying by $g^{-m}$ (`H = 1` per step). If $G_q = 1$, record direct hit `(-1, q)`; else hash $\tilde{K}(G_q)$, probe the 16-slot home bucket via the 2-hop XOR exchange, and gather up to 64 global candidates to Node $(0,0)$. Node $(0,0)$ tests $a_{\text{cand}} = \big(m \Phi_{12}(q) + u^k \Phi_{12}(\beta)\big) \bmod r$ ($k \in \{0..11\}$), computes $Q = [a_{\text{cand}}] Q_0 \in G_2$, verifies $[r]Q = \mathcal{O}$ and $e(P, Q) = z$, and outputs $Q$.

---

## 3. Unconditional Mathematical Proofs (Zero Heuristics)

### Theorem 1 (AM-GM Kernel Minimum $\ge u^2$, Exact Injectivity, and 4D Gauss Bound)

1. **Elementary Kernel Equality $\ker(\Phi_{12}) = (u - \zeta_{12})\mathbb{Z}[\zeta_{12}]$:** For any $f(\zeta_{12}) = \sum_{j=0}^3 a_j \zeta_{12}^j \in \ker(\Phi_{12})$, polynomial division in $\mathbb{Z}[X]$ gives $f(\zeta_{12}) - f(u) \in (\zeta_{12} - u)\mathbb{Z}[\zeta_{12}]$, and $f(u) \in r\mathbb{Z}$. Since $r = (u^4 - u^2 + 1) - (\zeta_{12}^4 - \zeta_{12}^2 + 1) \in (u - \zeta_{12})\mathbb{Z}[\zeta_{12}]$, $\ker(\Phi_{12}) = (u - \zeta_{12})\mathbb{Z}[\zeta_{12}]$.
2. **$\mathbb{Z}_{12}$-Invariance and AM-GM Minimum:** Under complex embeddings $\sigma_1(\zeta_{12}) = e^{i\pi/6}$ and $\sigma_5(\zeta_{12}) = e^{5i\pi/6} = -\overline{\sigma_1(\zeta_{12})}$ (with $\sigma_5(\zeta_6) = \overline{\sigma_1(\zeta_6)}$), for $\alpha = E + \zeta_{12} O$:
   $$\frac{|\sigma_1(\alpha)|^2 + |\sigma_5(\alpha)|^2}{2} = \frac{|A + e^{i\pi/6} B|^2 + |A - e^{i\pi/6} B|^2}{2} = |A|^2 + |B|^2 = Q_4(a),$$
   which is manifestly invariant under $\alpha \mapsto \zeta_{12}^k \alpha$ and defines a Euclidean norm $\sqrt{Q_4(a)}$ on $\mathbb{R}^4$. For any nonzero $\kappa = \gamma(u - \zeta_{12}) \in \ker(\Phi_{12}) \setminus \{0\}$, $N_{\mathbb{Q}(\zeta_{12})/\mathbb{Q}}(\kappa) = |\sigma_1(\kappa)|^2 |\sigma_5(\kappa)|^2 \in r \mathbb{Z}_{\ge 1}$, so by AM-GM:
   $$Q_4(\kappa) \ge \sqrt{|\sigma_1(\kappa)|^2 |\sigma_5(\kappa)|^2} \ge \sqrt{r} = \sqrt{u^4 - u^2 + 1} > u^2 - \frac{1}{2} \implies Q_4(\kappa) \ge u^2$$
   since $Q_4(\kappa) \in \mathbb{Z}$. For $a, a' \in \mathcal{B}_4 = \{Q_4(a) \le \lfloor (u^2 - 1)/4 \rfloor\}$ with $\Phi_{12}(a) = \Phi_{12}(a')$, $\sqrt{Q_4(a - a')} \le 2\sqrt{R_{\text{cut}}} \le \sqrt{u^2 - 1} < |u| \implies Q_4(a - a') < u^2 \implies a = a'$.
3. **Exact 4D Gauss Bound:** In $\mathbb{C} \times \mathbb{C} \cong \mathbb{R}^4$, the Voronoi cell $V_0 \times V_0$ of $\mathbb{Z}[\zeta_6]^2$ has 4-volume $(\frac{\sqrt{3}}{2})^2 = \frac{3}{4}$ and circumradius $\sqrt{\frac{1}{3} + \frac{1}{3}} = \sqrt{\frac{2}{3}}$, while $\operatorname{Vol}_4(B_4(0, \rho)) = \iint_{r_1^2 + r_2^2 \le \rho^2} 4\pi^2 r_1 r_2\,dr_1\,dr_2 = \frac{\pi^2}{2}\rho^4$. Disjoint Voronoi containment yields:
   $$|\mathcal{B}_4| \ge \frac{2\pi^2}{3}\left(\sqrt{R_{\text{cut}}} - \sqrt{\frac{2}{3}}\right)^4 \implies p_{\text{cov}} = \frac{|\mathcal{B}_4|}{r} \ge \mathbf{0.411234}. \quad \blacksquare$$

### Theorem 2 (Exact 12-to-1 Partition of $(\mathcal{H}_m \times \mathcal{H}_m) \setminus \{0\}$ and Voronoi Coverage)

Minimizing $Q_2(a_0 - m q_0, a_2 - m q_2)$ and $Q_2(a_1 - m q_1, a_3 - m q_3)$ independently writes any $a \in \mathcal{B}_4$ as $m q + (E, O)$ with $(E, O) \in \mathcal{H}_m \times \mathcal{H}_m$, $Q_4(E, O) \le \frac{m^2}{3} + \frac{m^2}{3} = \frac{2m^2}{3}$, and hence $Q_4(q) \le R_Q$ ($q \in \mathcal{Q}_4$). Since $\zeta_{12}(E, O) = (\zeta_6 O, E)$ and $\mathcal{H}_m$ is $\mu_6$-invariant, $\mathcal{H}_m \times \mathcal{H}_m$ is $\langle \zeta_{12} \rangle$-invariant. For $(E, O) \ne (0, 0)$:
- If $E = 0$ or $O = 0$, the 12-orbit contains 6 pairs $(\zeta_6^k E_1, 0)$ and 6 pairs $(0, \zeta_6^k E_1)$, meeting $\{(E_1, 0) : E_1 \in \mathcal{B}_+\}$ in **exactly one** point.
- If $E \ne 0$ and $O \ne 0$, the 6 even powers have a unique $(E_1, \zeta_6^c E_2)$ with $E_1, E_2 \in \mathcal{B}_+$, and the 6 odd powers have a unique $(E_2, \zeta_6^{-1-c \bmod 6} E_1)$. When $E_1 \ne E_2$, strict order $E_1 <_{\text{lex}} E_2$ selects one; when $E_1 = E_2$, the involution $c \mapsto (-1 - c) \bmod 6$ pairs $\{0,5\}, \{1,4\}, \{2,3\}$ with zero fixed points, so $c \in \{0,1,2\}$ selects **exactly one** representative. Indeed $12(3|\mathcal{B}_+|^2 + |\mathcal{B}_+|) = (1 + 6|\mathcal{B}_+|)^2 - 1 = |\mathcal{H}_m \times \mathcal{H}_m \setminus \{0\}|$. $\blacksquare$

### Theorem 3 (3-Step Unimodal Decimation and $\alpha$-Compressed Vandermonde Survival)

1. **3-Step Unimodal Giant Bound:** Bounding $L(q_3, q_1, q_2) \le 2\sqrt{D - \frac{3}{4} q_2^2} + 1$ ($D = R_Q - Q_2(q_1, q_3)$) and applying $\sum_{x \equiv c \pmod{S_3}} f(x) \le \frac{1}{S_3}\int f + 2\max f$ sequentially to the three strictly unimodal cross-sections ($q_2$: semicircle integral $\frac{2\pi}{\sqrt{3}} D$; $q_1$: parabola integral $\frac{4}{3} E^{3/2}$; $q_3$: beta integral $\frac{\sqrt{3}\pi}{4} R_Q^2$) yields the exact closed-form `giant_per_node` cap in `ledger.py`.
2. **$\alpha$-Compressed 3-Wise Vandermonde Bound (`Lemma 3`):** Fix any three distinct 12-tuples $K^*, K_i, K_j \in \mathbb{F}_p^{12}$. Because $c_0 \leftarrow \mathbb{F}_p$ is independent of $\alpha \leftarrow \mathbb{F}_p^{11}$, the event $\mathcal{E}^* = \{h_3(y(K^*)) \in B^*\}$ is **statistically independent of $\alpha$**. Under uniform $\alpha \in \mathbb{F}_p^{11}$, $\Pr_\alpha[y(K^*), y(K_i), y(K_j) \text{ not pairwise distinct}] \le \frac{3}{p}$; when distinct, Vandermonde invertibility gives $\Pr_{c}[E_i = E_j = 1 \mid \alpha, \mathcal{E}^*] = q^2$. Hence $\Pr[E_i = E_j = 1 \mid \mathcal{E}^*] \le q^2 + \frac{3}{p}$. Because $4 R_Q < u^2$, $q \mapsto m \Phi_{12}(q) \bmod r$ is injective on $\mathcal{Q}_4$, bounding giant $\tilde{K}$-orbit multiplicity by $\le 12$ ($\operatorname{Var} \le 12\mu + N^2 \cdot \frac{3}{p}$). Summing all exact `Fraction` terms in `ledger.py` gives $\delta_{\text{hash,tot}} \le 3.859 \times 10^{-3}$ and:
   $$\Pr[\text{success}] \ge p_{\text{cov}} \cdot (1 - \delta_{\text{hash,tot}}) \ge \mathbf{0.409646720 > 0.39}. \quad \blacksquare$$

---

## 4. Complete Work Ledger (`C = 20,000`)

| Component | $\mathbb{F}_{p^{12}}$ Units ($H + R/20{,}000$) | $\log_2(\text{Units})$ |
| --- | ---: | ---: |
| Startup validation, pinned `e(P, Q_0)`, & broadcast | $\approx 2^{70.966}$ | $70.97$ |
| `DC ZVA` zeroing of `HH_TABLE`, `STAGE`, `PEER_CNT` | $\approx 2^{115.041}$ | $115.04$ |
| Baby $\mathcal{B}_{12,+}$ steps + interval starts (`<= 2^126.350`) | $\approx 2^{126.350}$ | $126.35$ |
| **Total Preprocessing (`<= 2^126.350334`)** | **`<= 2^126.350333876`** | **`126.350334`** |
| Giant $\mathcal{Q}_4$ steps + interval starts | $\approx 2^{126.358}$ | $126.36$ |
| Gather, 12-automorphism check, $Q = [a]Q_0$, & `e(P, Q) == z` | $\approx 2^{75.666}$ | $75.67$ |
| **Complete Total Work $W$** | **`<= 2^127.354325321331`** | **`127354325321331 / 1000000000000`** |

*(Comparison: Beats the conservative generic BSGS baseline `128.494762` by **1.14 bits** while usingzero heuristics; heuristic SexTNFS requires unproved smoothness/Schirokauer assumptions disclosed in literature such as Barbulescu–Duquesne 2019 and Guillevic 2020.)*

### References
- R. Barbulescu and S. Duquesne, *Updating Key Size Estimations for Pairings*, Journal of Cryptology 32(4), pp. 1298–1336 (2019).
- D. J. Bernstein and T. Lange, *Computing Small Discrete Logarithms Faster*, INDOCRYPT 2012, LNCS 7668, pp. 317–338 (2012).
