# Zero-Heuristic 6-Fold Hexagonal Eisenstein Voronoi Attack on `bls12-381-g1-ecdlp-plain` (`voronoi-glv6-v1`)

## 1. Overview and Certified Summary

Given only a uniform challenge point $T = [x]P_0 \in G_1$ ($x \leftarrow \{0, \dots, r - 1\}$ uniform, including $T = \mathcal{O}$ with $x = 0$, no auxiliary powers), `voronoi-glv6-v1` recovers $x$ on a flat 64-bit 2D mesh of $N_{\text{nodes}} = 2^{72}$ scalar AArch64 processors (`C = 2,000` scalar AArch64 instructions per $G_1$ reference unit) with **zero heuristics**:

- **Submitted `time_log2` bound:** **`128.027560420257`** (exact reduced rational `128027560420257 / 1000000000000`; `H + R/C` reference-addition sensitivity: `127.703298`).
- **Preprocessing work:** **`<= 2^126.962255`** $G_1$ units (startup setup, `DC ZVA` zeroing, and full baby-wedge construction/routing, included in total work without amortization).
- **Peak cluster storage:** `59,560,261,208,588,505,642,847,738,679,534,113,587,200` bytes ($\le \mathbf{2^{135.451404}}\text{ B}$ across $2^{72}$ nodes; $\le 2^{63.451404}\text{ B} < 2^{64}\text{ B}$ per node).
- **Nonuniform advice:** **0 bytes** ($\log_2(\max(1, \text{advice})) = 0$).
- **Unconditional success probability:** **$\ge 0.399928111 > 0.39$** over uniform $x \in \{0, \dots, r - 1\}$ and fresh independent algorithm coins.

---

## 2. Algorithm Construction

Let $u = -\text{0xd201000000010000}$, $p = \frac{1}{3}(u-1)^2(u^4 - u^2 + 1) + u$, and $r = u^4 - u^2 + 1$. Set $\zeta_r := u^2 \bmod r$ ($\zeta_r^2 - \zeta_r + 1 = r \equiv 0 \pmod r$) and $\omega_1 := -u^5 + 3u^4 - 3u^3 + u - 2 \in \mathbb{F}_p$, so $\phi_1(x, y) = (\omega_1 x \bmod p, y) = [-\zeta_r] P$ and $\phi_2(x, y) = ((p - 1 - \omega_1)x \bmod p, y) = [\zeta_r - 1] P = [-\zeta_r^2] P$ generate the 6-element automorphism group $\mu_6 = \{\pm 1, \pm \zeta_r, \pm \zeta_r^2\}$ on $G_1$.

Fix parameters:
$$R_{\text{cut}} = \left\lceil \frac{1112}{10000} r \right\rceil, \qquad m = 2^{64} - 2, \qquad R_Q = \left\lceil \left(\frac{\lceil \sqrt{R_{\text{cut}}} \rceil}{m} + \frac{1}{\sqrt{3}_{\text{lo}}}\right)^2 \right\rceil.$$

1. **Startup Validation & Identity Fast-Path:**
   Node $(0,0)$ canonically decodes $T$. If $T = \mathcal{O}$ (`null`), output $x = 0$ immediately and halt. Otherwise verify $y^2 \equiv x^3 + 4 \pmod p$ and $[r]T = \mathcal{O}$ (rejecting invalid inputs), precompute $S = -[m]P_0$, sample independent $(c_2, c_1, c_0) \in \mathbb{F}_p^3$ via 384-bit `RNDR` rejection sampling (`T_REJ = 64`), broadcast $(T, S, c_2, c_1, c_0)$ down the 2D mesh tree, and `DC ZVA`-zero `HH_TABLE`, `STAGE_TX_RX`, and `PEER_CNT`.
2. **Baby Phase on the 1/6 Hexagonal Wedge $\mathcal{B}_+$:**
   Define the fundamental 1/6 hexagonal Voronoi wedge:
   $$\mathcal{B}_+ = \{(\Delta a, \Delta b) \in \mathbb{Z}^2 : \Delta a \ge 1,\; \Delta b \ge 0,\; 2\Delta a + \Delta b \le m,\; \Delta a + 2\Delta b \le m\}.$$
   Each row $\Delta b \in \{0, \dots, \lfloor (m-1)/2 \rfloor\}$ is the contiguous interval $\Delta a \in [1, \min(\lfloor (m - \Delta b)/2 \rfloor, m - 2\Delta b)]$, partitioned into horizontal blocks of $W_{\text{seg}} = 2^{19}$ steps assigned cyclically to node $(\Delta b \bmod 2^{36},\; \text{blk} \bmod 2^{36})$. Each node initializes its segments at $[\Delta a_0 + \Delta b \zeta_r] P_0$, advances by $+P_0$ in guarded affine batches of `B_BATCH = 2,048`, computes $\tilde{K} = \min(\tilde{x}, \widetilde{\omega_1 x}, \widetilde{\omega_2 x})$ and $y = ((c_2 \tilde{K} + c_1)\tilde{K} + c_0) \bmod p$, routes `(c_dest, bkt_local, tag128, da, db)` via the deterministic 2-hop column/row XOR exchange (`C_link_baby` cap), and inserts `(tag128, 1 | da_63b | db_63b)` into the 16-slot home bucket.
3. **Giant Phase on the Eisenstein Disk $\mathcal{Q}$:**
   Define $\mathcal{Q} = \{(q_a, q_b) \in \mathbb{Z}^2 : q_a^2 + q_a q_b + q_b^2 \le R_Q\}$. For each $q_b \in [-B_Q, B_Q]$ ($B_Q = \lfloor \sqrt{4 R_Q / 3} \rfloor$), $q_a$ spans the exact integer interval $[-\lfloor (q_b + \text{sd})/2 \rfloor,\; \lfloor (-q_b + \text{sd})/2 \rfloor]$ where $\text{sd} = \lfloor \sqrt{4 R_Q - 3 q_b^2} \rfloor$. Using the same cyclic `(row mod 2^36, blk mod 2^36)` assignment, nodes step $G_{q_a, q_b} = T - [m(q_a + q_b \zeta_r)] P_0$ by $S = -[m]P_0$. If any valid giant point satisfies $G_{q_a, q_b} = \mathcal{O}$, the node appends direct match `(0, 0, q_a, q_b)` to `CAND_BUF`; otherwise it hashes $\tilde{K}(G_{q_a, q_b})$, probes the home 16-slot bucket via the 2-hop XOR exchange (`C_link_giant` cap), and appends up to `CAND_CAP = 64` 254-bit `(global_bkt, tag128)` matches `(\Delta a, \Delta b, q_a, q_b)`.
4. **Candidate Resolution & Verification:**
   A 2D binary-tree gather delivers up to 64 global candidates to Node $(0,0)$. For each candidate, Node $(0,0)$ tests $x_{\text{cand}} = \big(m(q_a + q_b \zeta_r) + \epsilon (\Delta a + \Delta b \zeta_r)\big) \bmod r$ across all $\epsilon \in \{1, -1, \zeta_r, -\zeta_r, \zeta_r^2, -\zeta_r^2\}$ (or $\Delta a = \Delta b = 0$), checks $[x_{\text{cand}}] P_0 = T$, and returns canonical 64-hex $x_{\text{cand}}$.

---

## 3. Unconditional Proofs of Injectivity, Voronoi Decomposition, and Hash Survival

### Theorem 1 (Exact Injectivity and Gauss Lower Bound on $\mathcal{D}_{\text{cut}}$)

Let $\mathbb{Z}[\zeta] = \mathbb{Z}[X]/(X^2 - X + 1)$ be the ring of Eisenstein integers ($\zeta = e^{i\pi/3}$) with norm $Q_2(a, b) = |a + b\zeta|^2 = a^2 + ab + b^2$, and let $\Phi : \mathbb{Z}[\zeta] \to \mathbb{Z}_r$ be $\Phi(a + b\zeta) = (a + b \zeta_r) \bmod r$.
1. **Kernel norm $\ge r$:** Since $\varpi := u^2 - \zeta \in \ker(\Phi)$ has prime norm $Q_2(u^2, -1) = u^4 - u^2 + 1 = r$ and $\mathbb{Z}[\zeta]$ is a Euclidean domain, $\ker(\Phi) = \varpi \mathbb{Z}[\zeta]$. Every nonzero $\kappa = \gamma \varpi \in \ker(\Phi) \setminus \{0\}$ satisfies $Q_2(\kappa) = N(\gamma) N(\varpi) \ge r$.
2. **Injectivity on $\mathcal{D}_{\text{cut}} = \{Q_2(a, b) \le R_{\text{cut}}\}$:** Since $4 R_{\text{cut}} < r$, any two $(a, b), (a', b') \in \mathcal{D}_{\text{cut}}$ with $\Phi(a, b) = \Phi(a', b')$ have difference $\delta \in \ker(\Phi)$ satisfying $\sqrt{Q_2(\delta)} \le \sqrt{Q_2(a, b)} + \sqrt{Q_2(a', b')} \le 2\sqrt{R_{\text{cut}}} < \sqrt{r}$, so $Q_2(\delta) < r \implies \delta = 0$. Thus $|\Phi(\mathcal{D}_{\text{cut}})| = |\mathcal{D}_{\text{cut}}|$.
3. **Unconditional Gauss Lower Bound:** The unit Voronoi hexagon $V_0$ of $\mathbb{Z}[\zeta]$ has area $\frac{\sqrt{3}}{2}$ and circumradius $\frac{1}{\sqrt{3}}$. Every $w \in B(0, \sqrt{R_{\text{cut}}} - \frac{1}{\sqrt{3}}) \subset \mathbb{C}$ lies within distance $\frac{1}{\sqrt{3}}$ of a closest lattice point $z(a, b) \in \mathbb{Z}[\zeta]$, which by the triangle inequality satisfies $|z(a, b)| \le \sqrt{R_{\text{cut}}}$, i.e., $(a, b) \in \mathcal{D}_{\text{cut}}$. Hence $\bigcup_{(a, b) \in \mathcal{D}_{\text{cut}}} (z(a, b) + V_0) \supseteq B(0, \sqrt{R_{\text{cut}}} - \frac{1}{\sqrt{3}})$, yielding:
   $$|\mathcal{D}_{\text{cut}}| \ge \frac{2\pi}{\sqrt{3}} \left(\sqrt{R_{\text{cut}}} - \frac{1}{\sqrt{3}}\right)^2 \implies p_{\text{cov}} = \frac{|\mathcal{D}_{\text{cut}}|}{r} \ge \mathbf{0.403389}. \quad \blacksquare$$
   *(By the symmetric inclusion $\bigcup_{(q_a, q_b) \in \mathcal{Q}} (z + V_0) \subseteq B(0, \sqrt{R_Q} + \frac{1}{\sqrt{3}})$, $|\mathcal{Q}| \le \frac{2\pi}{\sqrt{3}}(\sqrt{R_Q} + \frac{1}{\sqrt{3}})^2$.)*

### Theorem 2 (Exact Hexagonal Voronoi Decomposition into $\mathcal{Q}$ and $\mathcal{B}_+$)

For any $\alpha = a + b\zeta \in \mathcal{D}_{\text{cut}}$, choose $\gamma = q_a + q_b\zeta \in \mathbb{Z}[\zeta]$ minimizing the non-negative integer $Q_2(\alpha - m\gamma)$, and set $\beta = \Delta a + \Delta b\zeta := \alpha - m\gamma$.
1. **Hexagon containment & covering radius:** Optimality against the 6 shifts $\gamma \pm 1, \gamma \pm \zeta, \gamma \pm (\zeta - 1)$ yields $Q_2(\beta \mp m u) \ge Q_2(\beta)$ for $u \in \{1, \zeta, \zeta - 1\}$, i.e.:
   $$|2\Delta a + \Delta b| \le m, \qquad |\Delta a + 2\Delta b| \le m, \qquad |\Delta a - \Delta b| \le m.$$
   Writing $X = 2\Delta a + \Delta b$ and $Y = \Delta a + 2\Delta b$, we have $6 Q_2(\Delta a, \Delta b) = X^2 + Y^2 + (X - Y)^2$. On the convex hexagon $\{|X| \le m, |Y| \le m, |X - Y| \le m\}$, the convex quadratic $X^2 + Y^2 + (X - Y)^2$ attains its maximum $2 m^2$ at the vertices $\pm(m, m), \pm(m, 0), \pm(0, m)$, proving $Q_2(\beta) \le \frac{m^2}{3}$.
2. **Quotient norm:** By the triangle inequality, $m\sqrt{Q_2(\gamma)} = |\alpha - \beta| \le \sqrt{R_{\text{cut}}} + \frac{m}{\sqrt{3}}$, so $Q_2(q_a, q_b) \le R_Q$, i.e., $(q_a, q_b) \in \mathcal{Q}$.
3. **Exact 1/6 wedge $\mathcal{B}_+$:** If $\beta = 0$, $G_{q_a, q_b} = \mathcal{O}$ is caught directly. If $\beta \ne 0$, $\arg(\beta) \in [0, 2\pi)$ is rotated by $+\pi/3$ under multiplication by $\zeta$, so there is a **unique** $\epsilon \in \mu_6$ such that $\beta' := \epsilon^{-1} \beta$ has $\arg(\beta') \in [0, \pi/3)$, i.e., $\Delta a' \ge 1$ and $\Delta b' \ge 0$. Since $\mathcal{H}_m$ is $\mu_6$-invariant, $\beta' \in \mathcal{H}_m \cap \{\Delta a' \ge 1, \Delta b' \ge 0\} = \mathcal{B}_+$. Then $\alpha = m\gamma + \epsilon \beta' \implies G_{q_a, q_b} = [\epsilon]([\beta']P_0)$, so $\tilde{K}(G_{q_a, q_b}) = \tilde{K}([\beta']P_0)$. $\blacksquare$

### Theorem 3 (Unimodal Cyclic Load Bound and Bounded-Multiplicity Chebyshev Survival)

1. **Unimodal Cyclic Tiling Cap:** For any row of length $L$, column $c_{\text{id}}$ receives $\lceil (\lceil L / W_{\text{seg}} \rceil - c_{\text{id}}) / \text{SIDE} \rceil \le \frac{L}{\text{SIDE} \cdot W_{\text{seg}}} + 1$ blocks. Since $L(\Delta b)$ on $\mathcal{B}_+$ is monotonically decreasing ($L(0) = m/2$) and $L(q_b)$ on $\mathcal{Q}$ is unimodal around $q_b = 0$ ($L_{\max} \le 2\lceil \sqrt{R_Q} \rceil + 1$), summing every $\text{SIDE}$-th row is bounded by $\frac{1}{\text{SIDE}}\sum L + L_{\max}$ per monotone piece, proving that `m_baby_padded` and `h_giant_padded` in `ledger.py` strictly upper-bound every node's work.
2. **Orbit-Key Multiplicity (`= 1` on $\mathcal{B}_+$, `<= 6` on $\mathcal{Q}$):**
   - For $\beta, \beta' \in \mathcal{B}_+$ with $\tilde{K}([\beta]P_0) = \tilde{K}([\beta']P_0)$, $\beta' \equiv \epsilon \beta \pmod{\varpi}$ for some $\epsilon \in \mu_6$. Since $\sqrt{Q_2(\beta' - \epsilon \beta)} \le \frac{2m}{\sqrt{3}} < 2^{64.5} \ll \sqrt{r}$, $\beta' = \epsilon \beta$ in $\mathbb{Z}[\zeta]$, forcing $\epsilon = 1$ and $\beta' = \beta$ because $\mathcal{B}_+$ contains at most one element per $\mu_6$-orbit. Thus all $|\mathcal{B}_+|$ baby keys are **pairwise distinct** in $\mathbb{F}_p$.
   - For fixed $x \ne 0$ and $q \in \mathcal{Q}$ with $G_q \ne \mathcal{O}$, any $q' \in \mathcal{Q}$ with $\tilde{K}(G_{q'}) = \tilde{K}(G_q)$ satisfies $x - m q' \equiv \epsilon(x - m q) \pmod{\varpi}$ for one of the 6 elements $\epsilon \in \mu_6$. Because $4 R_Q < r$ and $\gcd(m, r) = 1$, $q' \mapsto m q' \bmod \varpi$ is injective on $\mathcal{Q}$, so at most **one** $q' \in \mathcal{Q}$ exists per $\epsilon \in \mu_6$. Thus every $\tilde{K}$-equivalence class in $\mathcal{Q}$ has size $|C_\ell| \le 6$.
3. **Conditional 3-Wise Vandermonde Chebyshev Bound:** Grouping competing giant steps into distinct-key equivalence classes $C_\ell$ ($|C_\ell| \le 6$) gives conditional variance $\operatorname{Var}(\sum_\ell |C_\ell| X_\ell \mid \mathcal{E}^*) = \sum_\ell |C_\ell|^2 q(1-q) \le 6 \mu$ and at most $5$ sibling steps sharing $\tilde{K}(G_{q^*})$, yielding $\delta_{h1,g} \le \frac{6 \mu_{h1,g}}{(C_{\text{link,giant}} - 6 - \mu_{h1,g})^2}$. Combining all exact `Fraction` terms in `ledger.py` gives $\delta_{\text{hash,tot}} \le 8.579 \times 10^{-3}$ and:
   $$\Pr[\text{success}] \ge p_{\text{cov}} \cdot (1 - \delta_{\text{hash,tot}}) \ge \mathbf{0.399928111 > 0.39}. \quad \blacksquare$$

---

## 4. Complete Work Ledger and Supporting Experiments

All exact integer bounds are reproduced by `python3 -B ledger.py`:

| Component | $G_1$ Reference Units ($C = 2{,}000$) | $\log_2(\text{Units})$ |
| --- | ---: | ---: |
| Startup validation, $-[m]P_0$, & coin broadcast (`w_setup / 2000`) | $\approx 2^{73.031}$ | $73.03$ |
| `DC ZVA` zeroing of `HH_TABLE`, `STAGE_TX_RX`, `PEER_CNT` | $\approx 2^{118.482}$ | $118.48$ |
| Baby hexagonal wedge $\mathcal{B}_+$ (`m_baby_padded * 2.897348`) | $\approx 2^{126.958}$ | $126.96$ |
| **Total Preprocessing (`<= 2^126.962255`)** | **`<= 2^126.962254623`** | **`126.962255`** |
| Giant disk $\mathcal{Q}$ + $\le 3$ global exceptional lanes | $\approx 2^{127.090}$ | $127.09$ |
| 2D candidate gather, 6-endomorphism check, & $[x]P_0 = T$ | $\approx 2^{79.031}$ | $79.03$ |
| **Complete Total Work $W$** | **`<= 2^128.027560420257`** | **`128027560420257 / 1000000000000`** |

`experiment.py` independently verifies `ledger.py`, tests 381-bit CIOS and `B_+` closed-form cardinality across all even $m \in [2, 200]$, exhaustively verifies exact $\mathcal{D}_{\text{cut}}$ injectivity, 100% $(\mathcal{Q}, \mathcal{B}_+)$ Voronoi coverage, unimodal cyclic block bounds, and giant orbit-multiplicity $\le 6$ on Mini-BLS12 (`u = -56`), and runs live end-to-end scalar recovery across identity $T = \mathcal{O}$ ($x = 0$), exact multiple $x = m q_0$ ($G_q = \mathcal{O}$), exceptional $\Delta x = 0$ lanes ($x = m$), and random challenges, plus negative controls.

### References
- R. P. Gallant, R. J. Lambert, and S. A. Vanstone, *Faster Point Multiplication on Elliptic Curves with Efficient Endomorphisms*, CRYPTO 2001, LNCS 2139, pp. 190–200 (2001).
- D. J. Bernstein and T. Lange, *Computing Small Discrete Logarithms Faster*, INDOCRYPT 2012, LNCS 7668, pp. 317–338 (2012).
