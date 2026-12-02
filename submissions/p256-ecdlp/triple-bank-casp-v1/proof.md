# Complete Self-Contained Proof and Cost Certificate (`triple-bank-casp-v1`)

**Track:** `tracks/p256-ecdlp` (NIST P-256 / secp256r1, SEC 2 v2.0 Section 2.4.2)  
**Cost Model:** `tracks/classical-group-work-v2.json` (borrowed normalization unit $C = 1{,}000$ scalar AArch64 instruction equivalents per target-group operation; algorithmic success $\ge 0.39$ over uniform challenges $x \in [0, r)$ and fresh independent coins; cold single-target attack; zero free advice)  
**Exact Rational Score Claim:** `24864687199549117 / 200000000000000` (`124323435997745585 / 1000000000000000` = `124.323435997745585`, exact rational $\log_2$ enclosure `[124.323435997745584595, 124.323435997745584596]`)  
**Peak Reserved Memory:** `223,278,490,120,077,265,414,566,283,577,992,165,720,064` bytes ($\le 2^{137.357897}$ bytes; nonuniform advice $= 0$ bytes)  
**Preprocessing (included in total work):** $\le 2^{119.191879}$ units (`bank_build` $\le 2^{114.253385}$ + `zero_init` via 256B `DC ZVA`)  
**All-Path Deterministic Worst-Case Work:** $\le 2^{167.493648}$ units  
**`no-LS64` Sensitivity:** `124.454830268729560` (`+43.00` insns/incidence)

---

## 1. Target Preservation, Input Validation, and Identity Target Handling

We preserve `tracks/p256-ecdlp/target-profile.json` identically:
- Prime field modulus $p = 2^{256} - 2^{224} + 2^{192} + 2^{96} - 1 = \text{0xFFFFFFFF00000001000000000000000000000000FFFFFFFFFFFFFFFFFFFFFFFF}$, with $\varepsilon := 2^{256} - p = 2^{224} - 2^{192} - 2^{96} + 1 < 2^{224}$.
- Curve $E/\mathbb{F}_p: y^2 = x^3 + a x + b$ with $a = p - 3 \equiv -3 \pmod p$ and $b = \text{0x5AC635D8AA3A93E7B3EBBD55769886BC651D06B0CC53B0F63BCE3C3E27D2604B}$.
- Prime subgroup order $r = |E(\mathbb{F}_p)| = \text{0xFFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551}$ (cofactor $1$), generator $P = (G_X, G_Y)$.
- Challenge: $x \xleftarrow{\$} \{0, 1, \dots, r - 1\}$, input $Q = [x] P$ (with $Q = \mathcal{O}$ when $x = 0$).

**Pre-gate check (`<= 256` instructions, charged on every run outside `p_gate`):**
1. If $Q = \mathcal{O}$ (`null`), output $x = 0$ immediately (succeeds with probability $1$ on $x = 0$ in $< 256$ instructions).
2. Otherwise ($Q \in E(\mathbb{F}_p) \setminus \{\mathcal{O}\}$), validate canonical coordinates $0 \le x_Q, y_Q < p$ and $y_Q^2 \equiv x_Q^3 - 3 x_Q + b \pmod p$, then invoke `gate_p256(K_lo, K_hi)` (`home_p256.s`, `8` scalar instructions no-retry using `mrs Xd, rndr`).
3. If `gate_p256` returns `0` (`RNDR_128 >= K_gate`), halt immediately (counted as failure, total work $\le 256$ instructions).
4. If `gate_p256` returns `1` (`RNDR_128 < K_gate`, exact probability $p_{\text{gate}} = K_{\text{gate}} / 2^{128}$), open the full attack run described below.

---

## 2. Algorithm Architecture and Optimality of the $k = 3$ Triple Cascade

### 2.1 Deterministic Prime-Stride Public $X$-Pools (Zero Phase-0 Mining)

Let $N_{\text{pools}} = 512$, $T_X = 1{,}024$ triples per pool, and $M_X = 3 T_X = 3{,}072$ points per pool. Let $q_0 < q_1 < \dots < q_{511}$ be the first $512$ prime numbers strictly greater than $2 M_X = 6{,}144$ (specifically $q_0 = 6{,}151$ through $q_{511} = 10{,}781$, verified in `ledger.py` and `experiment.py`). For each pool $p \in \{0, \dots, 511\}$ and $j \in \{0, \dots, 3{,}071\}$, define the fixed public point:
$$X_{p, j} := [(j + 1) q_p] P, \qquad a_{p, j} := (j + 1) q_p.$$

**Lemma 1 (Prime-Stride Disjointness & Non-Colliding Sums/Differences).**
1. Every $a_{p, j}$ satisfies $1 \le a_{p, j} \le M_X q_{511} = 33{,}119{,}232 < r / 2$, so all $N_{\text{pools}} M_X = 1{,}572{,}864$ points $X_{p, j}$ are pairwise distinct non-identity points with pairwise distinct $x$-coordinates (since $a_{p_1, j_1} \not\equiv \pm a_{p_2, j_2} \pmod r$ for $(p_1, j_1) \ne (p_2, j_2)$).
2. For any two distinct pools $p_1 \ne p_2$, any $j_1, j'_1, j_2, j'_2 \in \{0, \dots, M_X - 1\}$, and any signs $\tau_1, \tau_2, \tau_3 \in \{\pm 1\}$:
   $$a_{p_1, j_1} + \tau_1 a_{p_1, j'_1} \equiv \tau_2 a_{p_2, j_2} + \tau_3 a_{p_2, j'_2} \pmod r$$
   holds **if and only if** $\tau_1 = -1$, $j_1 = j'_1$, $\tau_3 = -\tau_2$, and $j_2 = j'_2$.

*Proof.* Write $c_1 = (j_1 + 1) + \tau_1 (j'_1 + 1)$ and $c_2 = \tau_2 (j_2 + 1) + \tau_3 (j'_2 + 1)$. Then $|c_1|, |c_2| \le 2 M_X < \min(q_{p_1}, q_{p_2})$ and $|c_1 q_{p_1}|, |c_2 q_{p_2}| \le 2 M_X q_{511} = 66{,}238{,}464 < r / 2$. Hence congruence modulo $r$ is exact integer equality $c_1 q_{p_1} = c_2 q_{p_2}$. Since $q_{p_1} \ne q_{p_2}$ are distinct primes, $q_{p_1} \mid c_2$ and $q_{p_2} \mid c_1$; because $|c_1| < q_{p_2}$ and $|c_2| < q_{p_1}$, necessarily $c_1 = c_2 = 0$. As $j_i + 1 \ge 1$, $c_1 = 0$ forces $\tau_1 = -1$ and $j_1 = j'_1$, and $c_2 = 0$ forces $\tau_3 = -\tau_2$ and $j_2 = j'_2$. $\square$

### 2.2 Optimal $k = 3$ Triple Partial-Fraction Batch-Inversion Cascade

Within each pool $p$, partition the $M_X = 3{,}072$ points sequentially into $T_X = 1{,}024$ triples $(X_{3t}, X_{3t+1}, X_{3t+2})$ ($t = 0, \dots, 1023$) with $x$-coordinates $(x_1, x_2, x_3)$ and elementary symmetric polynomials:
$$s_1 = x_1 + x_2 + x_3, \quad s_2 = x_1 x_2 + x_1 x_3 + x_2 x_3, \quad s_3 = x_1 x_2 x_3 \pmod p.$$
For any point $Y = (t, y_Y) \in E(\mathbb{F}_p) \setminus \{\mathcal{O}\}$ with $t \notin \{x_{p,0}, \dots, x_{p,M_X-1}\}$, define $d_m := t - x_m \bmod p$ ($m \in \{1, 2, 3\}$) and the cubic triple denominator:
$$e_t := d_1 d_2 d_3 = t^3 - s_1 t^2 + s_2 t - s_3 \pmod p.$$

1. **Forward pass (`fwd_triple_p256`, `fwd_p256.s`):** Before calling `fwd_triple_p256`, `yprep_p256` writes the six `(64, 96, 96)` forward latches for $t$ and $t^2 \bmod p$ once per $Y$. For each pair of consecutive triples $(2\ell, 2\ell+1)$ (`6` incidences per iteration, `n_pairs = T_X / 2 = 512`), `fwd_triple_p256` evaluates both $e_{2\ell} R \bmod p$ and $e_{2\ell+1} R \bmod p$ in parallel using 6 paired 64-byte `LD64B` reads from `FWD_T1`/`FWD_T2` plus `t^3 R mod p` and two carry folds, then updates the running Montgomery prefix product $A_t = r_1 \prod_{u \le t} e_u \cdot R \bmod p$ (seeded with fresh uniform $r_1 \in \mathbb{F}_p^\times$ per `B_inv = 64` batch) using `2` `MontMul`s (`0.333` `MontMul`/incidence) and stores `[e_t, A_{t-1}]` via `ST64B` into `BATCH_BUF`. A single post-loop check tests whether final $A_{\text{out}} \equiv 0 \pmod p$ (`zero_flag_out == 1`); by the integral-domain property of $\mathbb{F}_p$, this triggers iff $t = x_{p,j}$ for some $j$, which means $Y = \pm X_{p,j}$ and directly yields $x = r_c^{-1}(\pm a_{p,j} - c_c - u s_c) \bmod r$ (verified by $[x]P = Q$).
2. **Root batch inversion:** Across `B_inv = 64` $Y$-points, each $Y$-point draws its own fresh independent uniform $(r_1, \varepsilon_2) \in \mathbb{F}_p^\times \times \{0, 1\}$ and checks `zero_flag_out == 0` immediately after `fwd_triple_p256` (solving ECDLP directly if `1`). The 64 non-zero final products $A_{\text{out}}$ are combined into one Montgomery batch inversion using a single call to `gfp_inv_p256` (`255S + 13M`, WC `22,521` insns), unrolled into 64 inverses $A_{\text{out}}^{-1} R \bmod p$, and individually sign-blinded by $\sigma = (-1)^{\varepsilon_2}$ to produce $B_{\text{in}} = \sigma A_{\text{out}}^{-1} R \bmod p$.
3. **Backward triple partial-fraction cascade (`bwd_triple_p256`, `bwd_p256.s`):** Stepping $t = T_X - 1$ down to $0$, given $B_t = \sigma (\prod_{u \le t} e_u)^{-1} R \bmod p$ and `[e_t, A_{t-1}]` from `BATCH_BUF`:
   $$B_{t-1} = \mathrm{MontMul}(B_t, e_t), \qquad I_{123} = \mathrm{MontMul}(A_{t-1}, B_t) = \frac{\sigma}{d_1 d_2 d_3} R \pmod p.$$
   Next, compute $d_2 = (t - x_2) R \bmod p$, $d_3 = (t - x_3) R \bmod p$, and recover all three signed individual inverses $i_m = \frac{\sigma}{d_m} R \bmod p$ using **only 2 `MontMul`s and 3 linear table lookups**:
   $$I_{12} = \mathrm{MontMul}(I_{123}, d_3) = \frac{\sigma}{d_1 d_2} R, \qquad I_{13} = I_{12} + (x_3 - x_2) I_{123} = \frac{\sigma}{d_1 d_3} R,$$
   $$i_1 = \mathrm{MontMul}(I_{12}, d_2) = \frac{\sigma}{d_1} R, \qquad i_2 = i_1 + (x_2 - x_1) I_{12} = \frac{\sigma}{d_2} R, \qquad i_3 = i_1 + (x_3 - x_1) I_{13} = \frac{\sigma}{d_3} R.$$
   *Algebraic verification:* Since $d_2 - d_3 = (t - x_2) - (t - x_3) = x_3 - x_2$, we have $I_{12} + (x_3 - x_2) I_{123} = \frac{\sigma d_3 + \sigma(d_2 - d_3)}{d_1 d_2 d_3} R = \frac{\sigma}{d_1 d_3} R = I_{13}$. Identically, $d_1 - d_2 = x_2 - x_1 \implies i_1 + (x_2 - x_1) I_{12} = \frac{\sigma}{d_2} R = i_2$ and $d_1 - d_3 = x_3 - x_1 \implies i_1 + (x_3 - x_1) I_{13} = \frac{\sigma}{d_3} R = i_3$.

**Why $k = 3$ is the exact optimum among zero-mining $k$-tuples:** A general $k$-point partial-fraction tree uses $1 + 2/k$ `MontMul`s/inc (`~93` insns each) plus $(k-1)/2$ linear `D`-lookups/inc (`~39` insns each):
- $k = 2$: $2.000 \times 93 + 0.500 \times 39 = 205.5$ insns/inc;
- **$k = 3$: $1.667 \times 93 + 1.000 \times 39 = 194.0$ insns/inc (strict global minimum)**;
- $k = 4$: $1.500 \times 93 + 1.500 \times 39 = 198.0$ insns/inc.

---

## 3. Linearized P-256 Fractional Labels, `[-14, +12]` Error Bound, and Zero-Weil Guard Band

### 3.1 Exact P-256 Linearized Differential Identity

For $X = (x_X, y_X)$ and $Y = (x_Y, y_Y)$ on $y^2 = x^3 - 3 x + b$ with $x_X \ne x_Y$, let $i = (x_Y - x_X)^{-1} \bmod p$ and $w = i^2 \bmod p$. Using $y_Y^2 - y_X^2 = (x_Y - x_X)(x_Y^2 + x_Y x_X + x_X^2 - 3)$ and writing $x_Y = x_X + (x_Y - x_X)$:
$$\lambda_{\pm}^2 - x_X - x_Y = \frac{y_Y^2 + y_X^2 \mp 2 y_Y y_X}{(x_Y - x_X)^2} - (x_X + x_Y) = \frac{(x_Y - x_X)(x_Y^2 + x_Y x_X + x_X^2 - 3) + 2 y_X^2 \mp 2 y_Y y_X}{(x_Y - x_X)^2} - 2 x_X - (x_Y - x_X).$$
Expanding $x_Y^2 + x_Y x_X + x_X^2 - 3 = (x_Y - x_X)^2 + 3 x_X (x_Y - x_X) + (3 x_X^2 - 3)$ cancels $(x_Y - x_X)$ and $2 x_X$ identically, giving for $c_1 := 3 x_X^2 - 3 \bmod p$ and $c_2 := 2 y_X^2 \bmod p$:
$$x(X \pm Y) \equiv x_X + c_1 i + c_2 w \mp 2 y_Y (y_X w) \pmod p.$$
Notice that when the backward cascade yields signed Montgomery inverse $i' = \sigma i R \bmod p$ ($\sigma \in \{+1, -1\}$), squaring gives $w' = \mathrm{MontSqr}(i') = i^2 R \bmod p$ (sign-invariant!), while $c_1 i = \sigma \cdot (c_1 R^{-1} i') \bmod p$.

### 3.2 Exact `[-14, +12]` ULP Error Theorem

Let $\theta(u) := 2^{192} (u \bmod p) / p \in [0, 2^{192})$ and $E_{\text{true}}(Z) := \lfloor \theta(x(Z)) \rfloor \in \{0, \dots, 2^{192}-1\}$. In `bwd_p256.s`, each incidence computes:
1. $L_{C1} = \sum_{w=0}^{2} \lfloor \theta(c_1 R^{-1} Z_w(i')) \rfloor \bmod 2^{192}$ via `C1` (`(64, 96, 96)` exact-floor rows built drift-free by `tbld_label_row`). Each floor undershoots its real fraction by $\in [0, 1)$, so $L_{C1} \equiv \theta(\sigma c_1 i) - \delta_{C1} \pmod{2^{192}}$ with $\delta_{C1} \in [0, 3)$.
2. $L_{C2} = \sum_{w=0}^{2} \lfloor \theta(c_2 R^{-1} Z_w(w') + x_X \mathbf{1}_{w=0}) \rfloor \bmod 2^{192}$ and $N_1 = \sum_{w=0}^{2} (y_X R^{-1} Z_w(w') \bmod p) = (n_0, n_1, n_2, n_3) + c \cdot 2^{256}$ ($c \in \{0, 1, 2\}$) via `COMB` (built drift-free by `tbld_comb_row`). Hence $L_{C2} \equiv \theta(c_2 w + x_X) - \delta_{C2} \pmod{2^{192}}$ with $\delta_{C2} \in [0, 3)$.
3. Combining $M = L_{C2} + \sigma L_{C1} \bmod 2^{192}$ (via `adds` when $\sigma = +1$ in `L_bp` and `subs` when $\sigma = -1$ in `L_bn`):
   - For $\sigma = +1$: $M - \theta(x_X + c_1 i + c_2 w) \equiv -(\delta_{C1} + \delta_{C2}) \in (-6, 0]$.
   - For $\sigma = -1$: $M - \theta(x_X + c_1 i + c_2 w) \equiv \delta_{C1} - \delta_{C2} \in (-3, +3)$.
   - Union over $\sigma \in \{+1, -1\}$: $M - \theta_M \in (-6, +3)$.
4. Truncated product $D = \mathrm{PRE}[c] + \sum_{k=0}^{3} \mathrm{TP}(n_k, r_k) \bmod 2^{192}$, where $r_k = \lfloor 2^{256}((2 y_Y \cdot 2^{64k}) \bmod p)/p \rfloor$ (computed bit-exactly by `yprep_frac256_p256` inside `yprep_p256`) and $\mathrm{PRE}[c] = \lfloor \theta(2 y_Y c \cdot 2^{256}) \rfloor$. For each limb $k$, let $\tilde{r}_k = r_k + \epsilon_k$ ($\epsilon_k \in [0, 1)$). Dropping the low 64 bits of $n_k r_0$ loses $< 1$ ULP and $n_k \epsilon_k / 2^{64} < 1$ ULP, so each limb undershoots by $< 2$ ULPs, and $\mathrm{PRE}[c]$ undershoots by $< 1$ ULP. Total: $D - \theta(2 y_Y y_X w) \in (-9, 0]$.
5. Emitted labels $L_+ = M - D \bmod 2^{192}$ (for $X + Y$) and $L_- = M + D \bmod 2^{192}$ (for $X - Y$):
   - $L_+ - \theta(x(X + Y)) \in (-6, +3) - (-9, 0] = (-6, +12)$;
   - $L_- - \theta(x(X - Y)) \in (-6, +3) + (-9, 0] = (-15, +3)$.
   Since $E_{\text{true}}(Z) = \theta(x(Z)) - f(Z)$ with $f(Z) \in [0, 1)$, the integer error $\Delta = L - E_{\text{true}}(Z) \bmod 2^{192}$ lies strictly in $(-15, +13)$, hence:
   $$\Delta \in [-14, +12] \qquad (\text{exactly } 14 + 12 = 26 \text{ bad residues modulo } 2^{16}).$$

### 3.3 Elementary Zero-Weil Guard-Band & Bucket-Mass Bounds

**Lemma 2 (Guard Band & Expanded Bucket Mass Without Weil Bounds).**
For any contiguous block of $m \ge 1$ integers in $\{0, \dots, 2^{192} - 1\}$, the number of $x \in [0, p)$ with $\lfloor 2^{192} x / p \rfloor$ in that block is at most $\lceil m p / 2^{192} \rceil$. Since every $x \in [0, p)$ corresponds to at most $2$ curve points $(x, \pm y) \in E(\mathbb{F}_p)$:
1. **Good-point set:** Define $E_{\text{good}} := \{Z \in E(\mathbb{F}_p) \setminus \{\mathcal{O}\} : E_{\text{true}}(Z) \bmod 2^{16} \in [14, 2^{16} - 13]\}$. Whenever $Z \in E_{\text{good}}$, every emitted label $L$ of $Z$ (for any $X, Y, \sigma$) has identical top 176 bits `L >> 16 == E_true(Z) >> 16` (hence identical 87-bit `home_id`, 44-bit `bkt`, and 45-bit `L0[60:16]` tag). The excluded set $\mathcal{B}_E$ covers $2^{176}$ blocks each having two contiguous bad runs of lengths $14$ and $12$, so:
   $$|\mathcal{B}_E| \le 2 \cdot 2^{176} \left(\lceil 14 p / 2^{192} \rceil + \lceil 12 p / 2^{192} \rceil\right), \qquad \eta_{\text{guard}} := \frac{|\mathcal{B}_E|}{r - 1} \le 0.000793458.$$
2. **Expanded bucket mass:** For any bucket of width $W$ integers in $E_{\text{true}}$ (home: $W = 2^{105}$; inline slot: $W = 2^{61}$; 176-bit key: $W = 2^{16}$), only points $Z$ whose $E_{\text{true}}(Z)$ falls in the expanded window of $W + 26$ integers can ever emit a label into that bucket, so its probability mass $q_b$ under uniform $Z \in E(\mathbb{F}_p)$ satisfies:
   $$q_b \le q_W^{\text{ub}} := \frac{2 \lceil (W + 26) p / 2^{192} \rceil}{r}.$$
   Across all $N_W = 2^{192} / W$ buckets, each $E_{\text{true}}(Z)$ belongs to one bucket and can spill into at most one neighbor only if within $14$ of a boundary ($26$ boundary integers per bucket), so:
   $$\sum_{b=0}^{N_W - 1} q_b \le \Sigma_W^{\text{ub}} := 1 + \frac{2 N_W \lceil 26 p / 2^{192} \rceil}{r}, \qquad \sum_{b=0}^{N_W - 1} q_b^2 \le q_W^{\text{ub}} \Sigma_W^{\text{ub}}.$$

---

## 4. Degree-6 Monic Polynomial Lemma for Same-$Y$ Pairs

**Lemma 3 (Same-$Y$ Coordinate-Difference Bound).**
Let $D \in E(\mathbb{F}_p) \setminus \{\mathcal{O}\}$ be any fixed non-identity point, and let $\delta \in \mathbb{F}_p$ be any fixed field element. There are at most $6$ values of $x_1 \in \mathbb{F}_p$ (hence at most $12$ points $P_1 = (x_1, y_1) \in E(\mathbb{F}_p)$) satisfying $x(P_1 + D) - x(P_1) \equiv \delta \pmod p$.

*Proof.* Write $D = (x_D, y_D)$. If $x_1 = x_D$ then $P_1 \in \{D, -D\}$ (already accounted below; when $P_1 = -D$, $P_1 + D = \mathcal{O}$). For $x_1 \ne x_D$, the chord formula $x(P_1 + D) = ((y_1 - y_D)/(x_1 - x_D))^2 - x_1 - x_D$ gives $x(P_1 + D) - x_1 = \delta$ iff:
$$(y_1 - y_D)^2 = (2 x_1 + x_D + \delta)(x_1 - x_D)^2 \iff y_1^2 + y_D^2 - (2 x_1 + x_D + \delta)(x_1 - x_D)^2 = 2 y_1 y_D.$$
Substituting $y_1^2 = x_1^3 - 3 x_1 + b$ on the left produces a polynomial $g(x_1) = -x_1^3 + O(x_1^2)$ (leading coefficient $1 - 2 = -1 \not\equiv 0 \pmod p$). Squaring both sides and subtracting $4 y_D^2 (x_1^3 - 3 x_1 + b)$ yields a polynomial $F(x_1) = g(x_1)^2 - 4 y_D^2 (x_1^3 - 3 x_1 + b) \in \mathbb{F}_p[x_1]$ whose leading term is **strictly $+x_1^6$ (monic of degree 6, identically non-zero for every $D \ne \mathcal{O}$ and every $\delta \in \mathbb{F}_p$)**. Hence $F(x_1) = 0$ has at most $6$ roots in $\mathbb{F}_p$, and each $x_1$ determines at most $2$ points $P_1 = (x_1, \pm y_1) \in E(\mathbb{F}_p)$. $\square$

**Corollary 3.1.** For any fixed $X_1, X_2$ and signs $\sigma_1, \sigma_2 \in \{\pm 1\}$ with $(X_1, \sigma_1) \ne (X_2, \sigma_2)$ and $X_1 \pm X_2 \ne \mathcal{O}$, and uniform $Y \in E(\mathbb{F}_p)$, letting $P_1 = X_1 + \sigma_1 Y$ (uniform on $E$), the second point has $x$-coordinate $x(X_2 + \sigma_2 Y) = x(P_1 + D)$ where $D = X_2 - X_1 \ne \mathcal{O}$ if $\sigma_1 = \sigma_2$ and $D = -(X_1 + X_2) \ne \mathcal{O}$ if $\sigma_1 = -\sigma_2$ (using $x(-Q) = x(Q)$). Therefore, for any coordinate half-width $\Delta \ge 0$:
$$\Pr_Y\big[|x(X_1 + \sigma_1 Y) - x(X_2 + \sigma_2 Y)| \le \Delta\big] \le \frac{12 (2 \Delta + 1)}{r}.$$

---

## 5. Independent Affine Segments, Chen–Stein Collision Bound, and Opened-Run Failure Budget

### 5.1 Independent Re-Seeded Affine Segments ($C_{\text{tot}} = 2^{97}$)

Each of the $N_G = 2^{61}$ generators executes $G_{\text{grp}} = 1{,}024$ groups of $B_Y = 256$ parallel $Y$-chain lanes, advancing each lane $L_{\text{grp}} = 2^{38}$ steps in the group. Every $L_{\text{seg}} = 2^{20}$ steps (`SEGS_PER_LANE = 2^18` segments per lane per group), each lane draws fresh independent uniform coins $(r_c, c_c, s_c) \in \mathbb{F}_r^\times \times \mathbb{F}_r \times \mathbb{F}_r^\times$ via `RNDR`, stores $(r_c, c_c, s_c)$ in its local `seed_archive`, initializes $Y_0^{(c)} = [r_c] Q + [c_c] P$ and $S^{(c)} = [s_c] P$ using complete Renes–Costello–Batina (RCB) Alg 4/6, and steps $Y_u^{(c)} = Y_0^{(c)} + [u] S^{(c)}$ for $u = 0, \dots, 2^{20} - 1$ via `ychain_batch_p256`.

**Key distributional properties (for any fixed target $Q = [x] P$):**
1. **Total independence:** All $C_{\text{tot}} = N_G G_{\text{grp}} B_Y \cdot 2^{18} = 2^{97}$ segments (each producing $L_{\text{seg\_leaves}} = 2 M_X L_{\text{seg}} = 3 \cdot 2^{31}$ leaves) are **100% mutually independent**!
2. **Exact marginal uniformity independent of $r_c$:** Since $c_c \sim U(\mathbb{F}_r)$ is independent of $r_c \sim U(\mathbb{F}_r^\times)$, $d_c := r_c x + c_c \bmod r$ is uniform on $\mathbb{F}_r$ and **independent of $r_c$**. Hence every $Y_u^{(c)} = [d_c + u s_c] P$ is uniform on $E(\mathbb{F}_p)$ independent of $r_c$.
3. **Exact pairwise uniformity on distinct steps of the same segment:** For any $0 \le u_1 \ne u_2 < L_{\text{seg}} < r$, the map $(Y_0, s) \mapsto (Y_0 + [u_1 s]P, Y_0 + [u_2 s]P)$ is a bijection from $E \times \mathbb{F}_r^\times$ onto $\{(A, B) \in E^2 : A \ne B\}$ (because $r$ is prime and $u_2 - u_1 \not\equiv 0 \pmod r$). Thus $(Y_{u_1}^{(c)}, Y_{u_2}^{(c)})$ is uniform over all distinct pairs of $E^2$, increasing any joint event probability over independent uniform pairs by at most $r / (r - 1)$.

### 5.2 Exact Chen–Stein Collision Bound ($b_3 \equiv 0$)

Over the first $g \in \{1, \dots, G_{\text{grp}}\}$ groups, there are $C(g) = g \cdot 2^{87}$ independent segments and $\Gamma(g) = (g / G_{\text{grp}})^2 \Gamma_{\text{tot}}$ unordered cross-pool leaf pairs $e = (\ell_1, \ell_2)$, where $\Gamma_{\text{tot}} = \frac{1}{2} N_G (N_G - N_G/N_{\text{pools}}) (S_{\max}/N_G)^2$. Let $I_e = 1$ iff $\ell_1 \in E_{\text{good}}$, $\ell_2 = \pm \ell_1$, $r_{c_1} \not\equiv \pm r_{c_2} \pmod r$, and $Y_i \ne \pm X_i$. Because $c_1 \ne c_2$ are independent segments:
$$\mathbb{E}[I_e] \ge p_{\text{good}} := \frac{r - 3}{r - 1} \cdot \frac{2 |E_{\text{good}}|}{r^2} \cdot \frac{r - 4}{r}, \qquad \mu_g(g) := \Gamma(g) p_{\text{good}} = \left(\frac{g}{G_{\text{grp}}}\right)^2 \mu_g, \qquad \mu_g \ge 8.975294711.$$
Define the dependency neighborhood $B_e(g)$ to be all cross-pool pairs $f$ in the first $g$ groups sharing at least one segment with $e$. Since segments are mutually independent, $I_e$ is jointly independent of $\{I_f : f \notin B_e(g)\}$, so **$b_3(g) \equiv 0$**.
- **$b_1(g)$:** Each segment participates in fraction $\le 2 / C(g)$ of all pairs, so $B_e(g)$ contains fraction $\le 4 / C(g)$ of pairs. Using $\mathbb{E}[I_e] \le 2/r$ (mean $\mu_{\text{ub}}(g) = \Gamma(g) \cdot 2/r$), $b_1(g) = \sum_e \sum_{f \in B_e} \mathbb{E}[I_e]\mathbb{E}[I_f] \le 4 \mu_{\text{ub}}(g)^2 / C(g)$.
- **$b_2(g) = \sum_e \sum_{f \in B_e \setminus \{e\}} \mathbb{E}[I_e I_f]$:**
  - *Case (i): $f$ shares exactly one segment with $e$* (say $c_1$, with distinct $c_2 \ne c_3$). Conditioned on $c_1$, $I_e$ depends only on $c_2$ and $I_f$ only on $c_3$, so $\mathbb{E}[I_e I_f] = \mathbb{E}[I_e] \mathbb{E}[I_f]$, contributing $\le b_1(g)$.
  - *Case (ii): $f \ne e$ shares both segments $(c_1, c_2)$ with $e$.* Let $e$ use steps $(u_1, u_2)$ and $f$ use $(u'_1, u'_2)$.
    - If $(u_1, u_2) = (u'_1, u'_2)$: either the relative sign on $(Y_1, Y_2)$ in $e$ and $f$ is opposite (fixing $(Y_1, Y_2)$ uniquely, so $\mathbb{E}[I_e I_f] \le 2/r^2$), or the relative sign is the same, requiring $a_{p_1, j_1} \pm a_{p_1, j'_1} \equiv \pm a_{p_2, j_2} \pm a_{p_2, j'_2} \pmod r$. By **Lemma 1**, the latter is impossible unless $X'_1 = X_1, X'_2 = X_2$ with both signs negated, which again uniquely fixes $(Y_1, Y_2)$ ($\le 2/r^2$).
    - If $(u_1, u_2) \ne (u'_1, u'_2)$: opposite relative sign fixes $(Y_0^{(1)}, Y_0^{(2)})$ given $(s_1, s_2)$ ($\le 4/r^2$); same relative sign fixes $Y_0^{(1)} - \tau Y_0^{(2)}$ (prob $\le 2/r$) and reduces the second equation to $(u_1 - u'_1) s_1 - \tau (u_2 - u'_2) s_2 \equiv \text{const} \pmod r$ where at least one coefficient is non-zero mod $r$, holding over independent uniform $(s_1, s_2) \in (\mathbb{F}_r^\times)^2$ with prob $\le 1/(r - 1)$, giving $\mathbb{E}[I_e I_f] \le 4 / (r(r - 1))$.
    Summing Case (ii) over $\le \frac{1}{2} C(g)^2$ segment pairs gives $\le \frac{4 r}{r - 1} \mu_{\text{ub}}(g)^2 / C(g)^2 \le \mu_{\text{ub}}(g)^2 / C(g)$.
- Total Chen–Stein error: $\mathrm{cs\_err}(g) := b_1(g) + b_2(g) \le 9 \mu_{\text{ub}}(g)^2 / C(g) < 2^{-77}$.
By Arratia–Goldstein–Gordon (1989), Theorem 1:
$$\Pr[\text{no good collision in first } g \text{ groups}] \le \exp(-\mu_g(g)) + \mathrm{cs\_err}(g).$$
At $g = G_{\text{grp}}$, `ledger.py` computes $p_{\text{no\_coll}} \le 1.2650 \times 10^{-4}$ using exact fixed-point rational `exp_neg_upper`.

### 5.3 Capacity Failure Bounds (`CAP_H`, `CAND_CAP`, `REQ_CAP`) & Exact Gate `K_gate`

Condition on a winning good collision occurring at curve point $Z^* \in E_{\text{good}}$ inside home $h^*$ between two segments $(c_1^*, c_2^*)$ on generators $(g_1^*, g_2^*)$. The collision is missed only if `R2_OVERFLOW` exceeds `CAP_H` at $h^*$, `CAND_BUF` exceeds `CAND_CAP` at $h^*$, or `REQ_BUF` exceeds `REQ_CAP` at $g_1^*$ or $g_2^*$:

1. **`CAP_H = 2^{44}` at $h^*$ (Independent-Segment Chebyshev):** Deterministically $O_{h^*} \le N_{h^*}$ (total leaves landing at $h^*$). The two winning segments $(c_1^*, c_2^*)$ contribute at most $2 L_{\text{seg\_leaves}} = 6 \cdot 2^{31}$ leaves total (deterministically!). All remaining $C_{\text{tot}} - 2$ segments are independent of $(c_1^*, c_2^*)$ and mutually independent, contributing $N_{h^*}^{\text{other}} = \sum_c X_c$ with $\mathbb{E}[N_{h^*}^{\text{other}}] \le S_{\max} q_{h}^{\text{ub}} \approx 6 \cdot 2^{41}$ and exact variance bound (Lemma 2 + Corollary 3.1 + 2-wise segment uniformity):
   $$\mathrm{Var}(N_{h^*}^{\text{other}}) \le \sum_c \mathbb{E}[X_c^2] \le S_{\max} q_h^{\text{ub}} + S_{\max} (2 M_X - 1) p_{\text{home}}^{\text{sameY}} + C_{\text{tot}} L_{\text{seg\_leaves}}^2 (q_h^{\text{ub}})^2 \frac{r}{r - 1}.$$
   With margin $m = \mathrm{CAP}_H - 2 L_{\text{seg\_leaves}} - \mathbb{E}[N_{h^*}^{\text{other}}] > 1.99 \cdot 2^{41}$, Chebyshev gives $\delta_{\text{CAP\_H}} = \mathrm{Var}(N_{h^*}^{\text{other}}) / m^2 \le 5.0580 \times 10^{-8}$.
2. **`CAND_CAP = 2^{24}` at $h^*$ (One-Line Markov):** Expected false 176-bit cross-pool candidates in $h^*$ conditioned on $(Z^*, c_1^*, c_2^*)$ is bounded by:
   - pairs of other segments: $\frac{1}{2} S_{\max}^2 q_{176}^{\text{ub}} q_h^{\text{ub}} \le 0.141$;
   - one leaf in $\{c_1^*, c_2^*\}$ with one other leaf: $\le 2 L_{\text{seg\_leaves}} S_{\max} q_{176}^{\text{ub}} < 2^{-11}$;
   - other pairs inside $(c_1^*, c_2^*)$: non-colliding steps give $\le L_{\text{seg\_leaves}}^2 q_{176}^{\text{ub}} \frac{r}{r-1} < 2^{-100}$, and colliding-step pairs $(X_1, X_2) \ne (X_1^*, X_2^*)$ have non-zero difference $D \ne \mathcal{O}$ by Lemma 1, hence $\le (2 M_X)^2 \cdot \frac{12(2\Delta_{176}+1)}{|E_{\text{good}}|} < 2^{-146}$ by Lemma 3!
   By Markov's inequality (reserving 1 slot for the winner): $\delta_{\text{CAND\_CAP}} = \mathbb{E}[C_{h^*}^{\text{false}}] / (\mathrm{CAND\_CAP} - 1) \le 8.4016 \times 10^{-9}$.
3. **`REQ_CAP_GRP = 2^{46}` per-group request buffer at $g_1^*$ or $g_2^*$ (One-Line Markov):** Even bounding a single group's false requests by the full-lifetime expected number of false 176-bit cross-pool candidates touching $g_1^*$ (or identically $g_2^*$), $\mathbb{E}[R_{g^*}^{\text{false}}] \le L_{\text{gen}} S_{\max} q_{176}^{\text{ub}} + L_{\text{gen}}^2 q_{176}^{\text{ub}} \frac{r}{r-1} + (2 M_X)^2 p_{176}^{\text{sameY}} < 2^{24.2}$. Union bound over both endpoints via Markov against the allocated per-group buffer capacity `REQ_CAP_GRP = 2^{46}` (`2 PiB/gen`, exact memory match in `fabric.md`): $\delta_{\text{REQ\_CAP}} \le 2 \mathbb{E}[R_{g^*}^{\text{false}}] / (\mathrm{REQ\_CAP\_GRP} - 1) \le 2.6833 \times 10^{-7}$.

Summing all failure probabilities in exact rationals (`ledger.py`):
$$\mathrm{lo\_run} = 1 - (p_{\text{no\_coll}} + \delta_{\text{CAP\_H}} + \delta_{\text{CAND\_CAP}} + \delta_{\text{REQ\_CAP}}) \ge 0.999873176038568.$$
Setting $K_{\text{gate}} = \lceil \frac{39}{100} \cdot 2^{128} / \mathrm{lo\_run} \rceil = 132726956057521940839243861151014276341$ gives $p_{\text{gate}} = K_{\text{gate}} / 2^{128} \le 0.390049467618638$, with exact rational checks `p_gate * lo_run >= 39/100` and `(K_gate - 1)/2^128 * lo_run < 39/100` verified in `ledger.py` and `experiment.py`.

---

## 6. Unconditional Semi-Reduced Blinded Carry Theorems & Chain-Deletion Factorization

### 6.1 Unconditional Carry/Fold Theorems (Zero `H_T` Heuristic)

Every 4-limb Montgomery multiplication uses the 27-instruction `extr`-fused P-256 reduction (`_mont_red_27_bcc`) taking arbitrary semi-reduced inputs $u, v \in [0, 2^{256})$ and outputting $M = (u v + q p) / 2^{256} < p + 2^{256}$ (where $q = (-u v p^{-1}) \bmod 2^{256}$), subtracting $p$ (`+4` instructions) iff $M \ge 2^{256}$, closing identically onto $[0, 2^{256})$.

**Theorem 1 (Semi-Reduced Montgomery Sign-Pairing Bound).**
For any canonical $u \in [\varepsilon, p - \varepsilon]$ and any semi-reduced $v \in [0, 2^{256})$ (including $v \ge p$), at most one of $\mathrm{MontRed}(u v)$ and $\mathrm{MontRed}((p - u) v)$ is $\ge 2^{256}$.

*Proof.* Let $T_1 = u v$, $T_2 = (p - u) v$, so $T_1 + T_2 = p v$. Then $q_1 + q_2 \equiv -(T_1 + T_2) p^{-1} \equiv -v \pmod{2^{256}}$. Since $0 \le q_1, q_2 < 2^{256}$ and $0 \le v < 2^{256}$, necessarily $q_1 + q_2 \le 2 \cdot 2^{256} - v$. Thus:
$$M_1 + M_2 = \frac{p v + (q_1 + q_2) p}{2^{256}} \le \frac{p v + (2 \cdot 2^{256} - v) p}{2^{256}} = 2 p < 2 \cdot 2^{256}.$$
Hence $M_1 \ge 2^{256}$ and $M_2 \ge 2^{256}$ cannot both hold. $\square$

**Application to all 5 `MontMul`s per triple (zero conditioning gap on $I_g^{\text{surv}}$, since $(r_1, \varepsilon_2, Y)$ in group $g$ are fresh and independent of groups $< g$):**
- Note that any semi-reduced value $z \in [0, 2^{256})$ whose residue $\bar{z} = z \bmod p$ lies in $[\varepsilon, p - \varepsilon]$ is **automatically canonical ($z < p$)** (since $z \ge p \implies z - p \in [0, \varepsilon)$).
- `fwd` $A_j = \mathrm{MontMul}(A_{j-1}, e_j)$ and `bwd` $B_{\text{next}} = \mathrm{MontMul}(B_j, e_j)$: $A_{j-1} \bmod p$ and $B_j \bmod p$ are uniform in $\mathbb{F}_p^\times$ (from fresh $r_1$). Excluding residue $\notin [\varepsilon, p - \varepsilon]$ (prob $\le \frac{2\varepsilon}{p - 1}$), pairing $r_1 \leftrightarrow -r_1$ fixes $e_j \in [0, 2^{256})$ and pairs $u \leftrightarrow p - u$. By Theorem 1, $\Pr[\text{carry}] \le \frac{1}{2} + \frac{2\varepsilon}{p - 1}$.
- `bwd` $I_{123} = \mathrm{MontMul}(A_{j-1}, B_j)$: Fix $r_1$ (fixing $A_{j-1} \in [0, 2^{256})$ and excluding $B_j \bmod p \notin [\varepsilon, p - \varepsilon]$ with prob $\le \frac{2\varepsilon}{p-1}$); pairing $\varepsilon_2 = 0 \leftrightarrow 1$ pairs $B_j \leftrightarrow p - B_j$. By Theorem 1, $\Pr[\text{carry}] \le \frac{1}{2} + \frac{2\varepsilon}{p - 1}$.
- `bwd` $I_{12} = \mathrm{MontMul}(I_{123}, d_3)$: Since $e_j(t)$ has degree $3$ in $t$, at most $3$ values of $t$ (at most $6$ points $Y$) hit any value of $e_j(t)^{-1}$. Hence over uniform marginal $Y$, $\Pr_Y[I_{123} \bmod p \notin [\varepsilon, p - \varepsilon]] \le \frac{12 \varepsilon}{r}$. Outside this set, pairing $\varepsilon_2 = 0 \leftrightarrow 1$ pairs canonical $I_{123} \leftrightarrow p - I_{123}$ with fixed $d_3 \in [0, p)$, giving $\Pr[\text{carry}] \le \frac{1}{2} + \frac{12\varepsilon}{r}$.
- `bwd` $i_1 = \mathrm{MontMul}(I_{12}, d_2)$: Identically, $(t - x_1)(t - x_2)$ has degree $2$, giving $\Pr[\text{carry}] \le \frac{1}{2} + \frac{8\varepsilon}{r}$.

**Theorem 2 (Exact Carry-Fold Characterization for `D32`, `D21`, `D31`).**
Because each `(64, 96, 96)` lookup evaluates $c \cdot Z \equiv c \cdot (Z \bmod p) \pmod p$ identically for any semi-reduced $Z \in [0, 2^{256})$ (returning three canonical window terms $< p$) and adds a semi-reduced base $< 2^{256}$, the pre-fold sum has the form $S_{\text{raw}} = S + k p$ with $S \in [0, p)$ and integer $k \in \{0, 1, 2, 3, 4\}$, written $S_{\text{raw}} = c \cdot 2^{256} + S_{\text{lo}}$ ($c \in \{0, 1, 2, 3\}$, $S_{\text{lo}} \in [0, 2^{256})$). Then $S_{\text{lo}} + c \varepsilon \ge 2^{256}$ holds **if and only if** $\varepsilon \le S < k \varepsilon$. Consequently, since $4 \varepsilon < p / 2$, pairing $\varepsilon_2 = 0 \leftrightarrow 1$ (which pairs $S \leftrightarrow p - S$) triggers the `+4` fold subtraction at most once per pair, giving $\Pr_{\varepsilon_2}[\text{fold carry}] \le \frac{1}{2}$ deterministically for every $(X, Y)$.

*Proof.* Write $S_{\text{raw}} = k \cdot 2^{256} + (S - k \varepsilon)$. If $S \ge k \varepsilon$, then $c = k$, $S_{\text{lo}} = S - k \varepsilon$, and $S_{\text{lo}} + c \varepsilon = S < p < 2^{256}$ (no carry). If $S < k \varepsilon$ (so $k \ge 1$), then $c = k - 1$, $S_{\text{lo}} = 2^{256} + S - k \varepsilon$, and $S_{\text{lo}} + c \varepsilon = 2^{256} + S - \varepsilon$, which is $\ge 2^{256}$ iff $S \ge \varepsilon$. $\square$

All remaining conditional paths—`3x MontSqr` (`w_0, w_1, w_2`), `d_2`, `d_3`, and both `fwd` folds—are charged at **100% deterministic worst case** (zero heuristics).

### 6.2 Chain-Deletion Factorization for `CASP` Losses and `ovf_scan` Chain Walks

Let $I_g^{\text{surv}} \in \{0, 1\}$ indicate that no good collision occurred in groups $0, \dots, g - 1$. For any event $E$ depending on at most $4$ segments $S_4$ in groups $0 \dots g$, define $I_g^{\text{surv}}(\setminus S_4)$ to be the indicator of no good collision in groups $0 \dots g - 1$ among all segments outside $S_4$. Deterministically $I_g^{\text{surv}} \le I_g^{\text{surv}}(\setminus S_4)$, and because segments are 100% mutually independent, $I_g^{\text{surv}}(\setminus S_4)$ is independent of $E$. Hence:
$$\mathbb{E}\big[I_g^{\text{surv}} \mathbf{1}_E\big] \le \Pr\big[I_g^{\text{surv}}(\setminus S_4) = 1\big] \Pr[E] \le p_{\text{surv}}^{\text{del4}}(g) \Pr[E],$$
where deleting $\le 4$ segments removes fraction $\le 8 / C(g)$ of $\mu_g(g)$.

- **Expected `CASP` losses in group $g$:** Each loss in group $g$ corresponds to a leaf in group $g$ landing in a 131-bit slot occupied by an earlier leaf (either in groups $0..g-1$ with prob $\le q_s^{\text{ub}} \Sigma_s^{\text{ub}}$ per pair, or earlier in group $g$ with 2-wise factor $r/(r-1)$ on distinct-$Y$ pairs and Corollary 3.1 on same-$Y$ pairs).
- **Expected `ovf_scan_p256` chain visits in group $g$:** Deterministically, within each overflow bucket $B_{\text{ovf}}$ (grouping $2^{\text{HB} - \text{HB\_OVF}} = 4$ non-contiguous inline slots via `bkt & ovf_mask`), if slot $s$ receives $N_s$ leaves then $(N_s - 1)_+ \le \binom{N_s}{2}$ overflow records are written and within-slot visits satisfy $\binom{(N_s - 1)_+}{2} \le \binom{N_s}{3}$, while cross-slot visits between $s_1 \ne s_2 \in B_{\text{ovf}}$ satisfy $(N_{s_1}-1)_+(N_{s_2}-1)_+ \le \binom{N_{s_1}}{2}\binom{N_{s_2}}{2}$. Thus total visits are bounded deterministically by:
  - `V3` (3-leaf same-slot triples) and `V4` (4-leaf `{a,b}` in $s_1$, `{c,d}` in $s_2$, $\mathrm{ovf}(s_1) = \mathrm{ovf}(s_2)$).
  - Using the non-contiguous 4-to-1 bound $Q(B_{\text{ovf}}) = \sum_{s \in B_{\text{ovf}}} q_s \le 4 q_s^{\text{ub}}$, the main 4-leaf probability is strictly bounded by $P_4 \le (q_s^{\text{ub}})^2 (4 q_s^{\text{ub}}) \Sigma_s^{\text{ub}} (r/(r-1))^2$.
  - Every degenerate segment-overlap subcase (3-segment same-$Y$ subcases 3a & 3b, 2-segment same-$Y$, 3-on-$c_1$+1-on-$c_2$, and all-4-on-1-segment / all-3-on-1-segment) is bounded explicitly in `ledger.py` using only 2-wise segment uniformity and Corollary 3.1 (zero 3-wise or 4-wise affine-progression assumptions; because $L_{\text{seg}} = 2^{20}$, even the trivial 1-segment bound $C_{\text{tot}} L_{\text{seg\_leaves}}^4 / 8 \cdot p_{\text{slot}}^{\text{sameY}}$ contributes $< 10^{-9}$ insns/inc!).

---

## 7. Complete Assembly Instruction Audit & Exact Rational Cost Ledger

Every instruction constant below is parsed directly from `fwd_p256.s`, `bwd_p256.s`, and `home_p256.s` by `ledger.py:audit_assembly_counts` and audited with `clang -target aarch64-linux-gnu -march=armv8.7-a+ls64+lse+rng -Wall -Wextra -c` (`encoding_audit.json`, `4,130` static insns, `rc = 0`):

| Kernel / Component | Exact Static/WC Count | Blinded/Expected Cost |
|---|---|---|
| `fwd_triple_p256` loop (`6` inc/iter) | `301` WC (`53` pro/epi) | `301 - 8(1/2 - 2\varepsilon/(p-1)) = 297.000` / 6 inc = **`49.500` insns/inc** |
| `bwd_triple_p256` loop (`3` inc/iter) | `1,175` WC (`52` pro/epi) | `1,175 - 16(1/2 - O(\varepsilon/r)) - 6 = 1,161.000` / 3 inc = **`387.000` insns/inc** |
| `B_inv = 64` root inv (`gfp_inv_p256` WC `22,521`) | `44,789 / 64 = 699.83` / `Y` | `0.2278` insns/inc |
| `ychain_batch_p256` (`B_Y = 256` WC `220,960`) | `863.13` / `Y` (+ RCB exc) | `0.2810` insns/inc |
| `yprep_p256` (exact WC `2,088`) | `2,088` / `Y` | `0.6797` insns/inc |
| Per-segment re-seed (`RNDR` rejection $< 60$ + Shamir RCB `[r]Q+[c]P, [s]P` + Z-inv $\le 1{,}066{,}000 < 1{,}200{,}000$ / `2^20` `Y`) | `1.144` / `Y` | `0.0004` insns/inc |
| Call glue + `zero_flag_out` check | `169` / `Y` | `0.0550` insns/inc |
| **Total `row_leaf_hot`** | — | **`<= 437.7465` insns/inc (`97.032%` of `E_run`)** |
| `row_casp_cold` (`L_cp`/`L_cm` delta `+9` WC) | `+9` / overflow leaf | **`<= 2.5445` insns/inc (`0.564%`)** |
| `row_ovf_scan` (`18`/rec + `11`/visit + `12`/hit + `32`/grp) | exact parsed blocks | **`<= 5.8240` insns/inc (`1.291%`)** |
| `row_zero_init` (`zero_zva_256`: `130` / 16 KiB, 256B `DC ZVA`) | `544 TiB/H` × `2^87` H | **`<= 4.8560` insns/inc (`1.076%`)** |
| `row_bank_build` (`tbld_*`: `34/19/25/44` WC + outer init) | `512` pools × `10` × `1,024` × `(2^64 + 2^97)` | **`<= 0.1637` insns/inc (`0.036%`)** |
| `row_sync_res` (barriers `128`/ep/grp + 2×`700k` endpoint RCB + 6-way disambig `15k` + mod-$r$ inv `30k` + `[x]P == Q` `600k` $\le 2.05\text{M} < 3\text{M}$/cand) | exact | **`<= 0.0001` insns/inc (`0.000%`)** |
| **Opened-Run Total `E_run`** | — | **`<= 451.134538` eff. insns/inc (`<= 2^{135.647492}` insns = `<= 2^{125.681707}` units)** |
| **Gated Total `E_total = 256 + p_gate * E_run`** | `p_gate <= 0.390049467618638` | **`<= 2^{134.289221}` insns = `<= 2^{124.323435997745585}` units** |

### Exact Rational Verification Summary (`ledger.py` & `experiment.py`)

- **Exact rational claim:** `24864687199549117 / 200000000000000` (`124323435997745585 / 1000000000000000` = `124.323435997745585`).
- **Exact rational `log2(E_total / 1000)` enclosure (160-bit 50-term `atanh`):** `[124.323435997745584595, 124.323435997745584596]`.
- **All-path deterministic worst case:** Charging full `G_grp = 1,024` groups, 100% worst-case carries/overflows on every incidence, worst-case `CAP_H^2 / 2` uncapped `ovf_scan` walks per home, and full `N_HOME * CAND_CAP` candidate resolutions yields a finite deterministic upper bound $\le 2^{167.493648}$ units.

---

## 8. Disclosed Scope, Limitations, and Machine Premises

1. This submission establishes an **analytical classical complexity upper bound** under the `tracks/classical-group-work-v2.json` scalar AArch64 instruction-count model; it is **not** a practical break of NIST P-256 and does not claim production-scale execution or hardware latency/power feasibility.
2. All analytical machine premises (blocking single-outstanding in-order decode bridge with per-initiator route latches, Normal Non-Cacheable PoC atomic serialization with `<= 2^56` per-home in-flight cold `LDADD` backpressure, `FEAT_LS64`, `FEAT_LSE`, ideal `FEAT_RNG`, 256B `DC ZVA`, and global group barriers) are stated explicitly in `fabric.md`. Under `no-LS64` (replacing all `ld64b`/`st64b` with `4x ldp/stp`), the recomputed bound is `124.454830268729560`.
3. `experiment.py` verifies the exact-rational certificate, assembly hashes/encodings, instruction-exact simulation of all 12 kernels, zero-synthesis integrated pipeline and builder-to-reader round-trip, cold `CASP`/`CAP_H` bounce-back, carry/fold theorems, RCB Alg 4/6, small-curve $a = -3$ end-to-end recovery, and 5 negative controls strictly at their finite tested scope.
