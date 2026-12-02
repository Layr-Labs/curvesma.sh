# Complete Self-Contained Proof and Cost Certificate (`triple-bank-casp-v2`)

**Track:** `tracks/p256-ecdlp` (NIST P-256 / secp256r1, SEC 2 v2.0 Section 2.4.2)  
**Cost Model:** `tracks/classical-group-work-v2.json` (borrowed normalization unit $C = 1{,}000$ scalar AArch64 instruction equivalents per target-group operation; algorithmic success $\ge 0.39$ over uniform challenges $x \in [0, r)$ and fresh independent coins; cold single-target attack; zero free advice)  
**Exact Rational Score Claim:** `124325298851463301 / 1000000000000000` (`124.325298851463301`, exact rational $\log_2$ enclosure `[124.325298851463300578, 124.325298851463300579]`)  
**Peak Reserved Memory:** `223,278,505,696,967,841,019,049,169,169,481,153,380,352` bytes ($\le 2^{137.357897}$ bytes; nonuniform advice $= 0$ bytes)  
**Preprocessing (included in total work):** $\le 2^{119.191879}$ units (`bank_build` $\le 2^{114.253385}$ + `zero_init` via 256B `DC ZVA`)  
**All-Path Deterministic Worst-Case Work:** $\le 2^{130.653225}$ units (strictly finite; all `RNDR`, rejection-sampling, and `ovf_scan` loops carry hard deterministic caps `T_REJ = 16` and `OVF_WALK_CAP = 64`)  
**`no-LS64` Sensitivity:** `124.456531634454350` (`+43.00` insns/incidence)

---

## 1. Target Preservation, Input Validation, Bounded Gating, and Identity Target Handling

We preserve `tracks/p256-ecdlp/target-profile.json` identically:
- Prime field modulus $p = 2^{256} - 2^{224} + 2^{192} + 2^{96} - 1 = \text{0xFFFFFFFF00000001000000000000000000000000FFFFFFFFFFFFFFFFFFFFFFFF}$, with $\varepsilon := 2^{256} - p = 2^{224} - 2^{192} - 2^{96} + 1 < 2^{224}$.
- Curve $E/\mathbb{F}_p: y^2 = x^3 + a x + b$ with $a = p - 3 \equiv -3 \pmod p$ and $b = \text{0x5AC635D8AA3A93E7B3EBBD55769886BC651D06B0CC53B0F63BCE3C3E27D2604B}$.
- Prime subgroup order $r = |E(\mathbb{F}_p)| = \text{0xFFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551}$ (cofactor $1$), generator $P = (G_X, G_Y)$.
- Challenge: $x \xleftarrow{\$} \{0, 1, \dots, r - 1\}$, input $Q = [x] P$ (with $Q = \mathcal{O}$ when $x = 0$).

**Pre-gate check (strict deterministic WC `<= 256` instructions, charged on every run outside `p_gate`):**
1. If $Q = \mathcal{O}$ (`null`), output $x = 0$ immediately (succeeds with probability $1$ on $x = 0$ in $< 256$ instructions).
2. Otherwise ($Q \in E(\mathbb{F}_p) \setminus \{\mathcal{O}\}$), validate canonical coordinates $0 \le x_Q, y_Q < p$ and $y_Q^2 \equiv x_Q^3 - 3 x_Q + b \pmod p$, then invoke `gate_p256(K_lo, K_hi)` (`home_p256.s`).
3. **`gate_p256` bounded retry semantics:** `gate_p256` reads two 64-bit random words via `mrs x2, rndr` and `mrs x3, rndr`, each guarded by a hard deterministic retry counter **`T_REJ = 16`** (`movz x4, #16; ...; subs x4, x4, #1; b.ne`). Under ideal uniform random 64-bit bit words (`Z = 0` on attempt 1), `gate_p256` runs in `10` instructions; even on an adversarial stall sequence (`Z = 1` on all `16` attempts), `gate_p256` returns `0` cleanly in at most `1 + 16*4 + 1 + 16*4 + 4 = 134 <= 256` instructions!
4. If `gate_p256` returns `0`, halt immediately (counted as failure, deterministic work $\le 256$ instructions). If it returns `1` (`RNDR_128 < K_gate`, exact probability $p_{\text{gate}} = K_{\text{gate}} / 2^{128}$ under ideal uniform 64-bit words), open the full attack run.

---

## 2. Algorithm Architecture and Optimality of the $k = 3$ Triple Cascade

### 2.1 Deterministic Prime-Stride Public $X$-Pools (Zero Phase-0 Mining)

Let $N_{\text{pools}} = 512$, $T_X = 1{,}024$ triples per pool, and $M_X = 3 T_X = 3{,}072$ points per pool. Let $q_0 < q_1 < \dots < q_{511}$ be the first $512$ primes strictly greater than $2 M_X = 6{,}144$ ($q_0 = 6{,}151$, $q_{511} = 10{,}781$, verified in `ledger.py` and `experiment.py`). For each pool $p \in \{0, \dots, 511\}$ and $j \in \{0, \dots, 3{,}071\}$, define the fixed public point:
$$X_{p, j} := [(j + 1) q_p] P, \qquad a_{p, j} := (j + 1) q_p.$$

**Lemma 1 (Prime-Stride Disjointness & Non-Colliding Sums/Differences).**
1. Every $a_{p, j}$ satisfies $1 \le a_{p, j} \le M_X q_{511} = 33{,}119{,}232 < r / 2$, so all $1{,}572{,}864$ points $X_{p, j}$ are pairwise distinct non-identity points with pairwise distinct $x$-coordinates.
2. For any distinct pools $p_1 \ne p_2$, any $j_1, j'_1, j_2, j'_2 \in \{0, \dots, M_X - 1\}$, and any signs $\tau_1, \tau_2, \tau_3 \in \{\pm 1\}$:
   $$a_{p_1, j_1} + \tau_1 a_{p_1, j'_1} \equiv \tau_2 a_{p_2, j_2} + \tau_3 a_{p_2, j'_2} \pmod r$$
   holds **if and only if** $\tau_1 = -1$, $j_1 = j'_1$, $\tau_3 = -\tau_2$, and $j_2 = j'_2$.

*Proof.* Write $c_1 = (j_1 + 1) + \tau_1 (j'_1 + 1)$ and $c_2 = \tau_2 (j_2 + 1) + \tau_3 (j'_2 + 1)$. Since $|c_1|, |c_2| \le 2 M_X < \min(q_{p_1}, q_{p_2})$ and $|c_1 q_{p_1}|, |c_2 q_{p_2}| \le 66{,}238{,}464 < r / 2$, congruence mod $r$ is exact integer equality $c_1 q_{p_1} = c_2 q_{p_2}$. Distinct primes $q_{p_1} \ne q_{p_2}$ force $q_{p_2} \mid c_1$ and $q_{p_1} \mid c_2$, hence $c_1 = c_2 = 0$, which forces $\tau_1 = -1, j_1 = j'_1$ and $\tau_3 = -\tau_2, j_2 = j'_2$. $\square$

### 2.2 Optimal $k = 3$ Triple Partial-Fraction Batch-Inversion Cascade

Within pool $p$, partition $X_{p,0}, \dots, X_{p,3071}$ sequentially into $T_X = 1{,}024$ triples $(X_{3t}, X_{3t+1}, X_{3t+2})$ with $x$-coordinates $(x_1, x_2, x_3)$ and symmetric polynomials $s_1 = x_1 + x_2 + x_3$, $s_2 = x_1 x_2 + x_1 x_3 + x_2 x_3$, $s_3 = x_1 x_2 x_3 \pmod p$. For $Y = (t, y_Y) \in E(\mathbb{F}_p) \setminus \{\mathcal{O}\}$ with $t \notin \{x_{p,j}\}$, let $d_m = t - x_m \bmod p$ and $e_t = d_1 d_2 d_3 = t^3 - s_1 t^2 + s_2 t - s_3 \pmod p$.

1. **Forward pass (`fwd_triple_p256`, `fwd_p256.s`):** `yprep_p256` writes the six `(64, 96, 96)` forward latches for $t$ and $t^2 \bmod p$ once per $Y$. Each loop iteration processes a pair of triples (`6` incidences) using `6` paired `LD64B` reads from `FWD_T1`/`FWD_T2`, `t^3 R mod p`, two folds, `2` prefix `MontMul`s (`0.333` `MontMul`/inc, seeded with fresh uniform $r_1 \in \mathbb{F}_p^\times$ sampled with hard cap `T_REJ = 16`), and `2` `ST64B` writes `[e_t, A_{t-1}]` to `BATCH_BUF`. A post-loop integral-domain check sets `zero_flag_out = 1` iff final $A_{\text{out}} \equiv 0 \pmod p$, which occurs iff $t = x_{p, j}$ ($Y = \pm X_{p,j}$), immediately recovering $x = r_c^{-1}(\pm a_{p,j} - c_c - u s_c) \bmod r$.
2. **Root batch inversion (`B_inv = 64`):** Each of `64` $Y$-points draws fresh independent $(r_1, \varepsilon_2) \in \mathbb{F}_p^\times \times \{0, 1\}$ (bounded `T_REJ = 16` rejection sampling; aborting the batch cleanly if all `16` tries fail) and verifies `zero_flag_out == 0` before entering the 64-way Montgomery batch inversion (`1` call to `gfp_inv_p256`, WC `22,521` insns), yielding $B_{\text{in}} = \sigma A_{\text{out}}^{-1} R \bmod p$ where $\sigma = (-1)^{\varepsilon_2}$.
3. **Backward cascade (`bwd_triple_p256`, `bwd_p256.s`):** For $t = T_X - 1$ down to $0$:
   $$B_{t-1} = \mathrm{MontMul}(B_t, e_t), \quad I_{123} = \mathrm{MontMul}(A_{t-1}, B_t) = \frac{\sigma}{d_1 d_2 d_3} R, \quad I_{12} = \mathrm{MontMul}(I_{123}, d_3) = \frac{\sigma}{d_1 d_2} R,$$
   $$I_{13} = I_{12} + (x_3 - x_2) I_{123} = \frac{\sigma}{d_1 d_3} R, \quad i_1 = \mathrm{MontMul}(I_{12}, d_2) = \frac{\sigma}{d_1} R,$$
   $$i_2 = i_1 + (x_2 - x_1) I_{12} = \frac{\sigma}{d_2} R, \quad i_3 = i_1 + (x_3 - x_1) I_{13} = \frac{\sigma}{d_3} R.$$
   *Optimality of $k = 3$:* Among zero-mining $k$-point partial-fraction trees (`(1 + 2/k)` `MontMul`s/inc at `~93` insns + `(k-1)/2` `D`-lookups/inc at `~39` insns), $k = 3$ achieves the strict global minimum (`194.0` vs `205.5` for $k = 2$ and `198.0` for $k = 4$).

---

## 3. Linearized P-256 Labels, `[-14, +12]` Error Bound, and Zero-Weil Guard Band

For $X = (x_X, y_X)$ and $Y = (x_Y, y_Y)$ on $y^2 = x^3 - 3x + b$ ($x_X \ne x_Y$), with $i = (x_Y - x_X)^{-1}$, $w = i^2$, $c_1 = 3 x_X^2 - 3$, $c_2 = 2 y_X^2$:
$$x(X \pm Y) \equiv x_X + c_1 i + c_2 w \mp 2 y_Y (y_X w) \pmod p.$$
Let $\theta(u) := 2^{192} (u \bmod p) / p$ and $E_{\text{true}}(Z) := \lfloor \theta(x(Z)) \rfloor$. Using exact drift-free Euclidean `(q, rem)` `(64, 96, 96)` tables:
- `C1` (3 exact-floor windows): $L_{C1} \equiv \theta(\sigma c_1 i) - \delta_{C1} \pmod{2^{192}}$, $\delta_{C1} \in [0, 3)$.
- `COMB` (3 exact-floor windows, $x_X$ folded into W0): $L_{C2} \equiv \theta(c_2 w + x_X) - \delta_{C2} \pmod{2^{192}}$, $\delta_{C2} \in [0, 3)$, and canonical sum $N_1 = (n_0, n_1, n_2, n_3) + c \cdot 2^{256}$ with $c \in \{0, 1, 2\}$.
- Combined $M = L_{C2} + \sigma L_{C1} \bmod 2^{192}$: error $M - \theta_M \in (-6, 0]$ ($\sigma = +1$) and $(-3, +3)$ ($\sigma = -1$), union $(-6, +3)$.
- Truncated product $D = \mathrm{PRE}[c] + \sum_{k=0}^{3} \mathrm{TP}(n_k, r_k) \bmod 2^{192}$ (`yprep_frac256_p256` exact 256-bit rows): $< 1$ ULP from `PRE[c]` + $< 2$ ULPs per limb $\implies D - \theta(2 y_Y y_X w) \in (-9, 0]$.
- Emitted labels $L_+ = M - D$ ($X + Y$, error vs $\theta$ in $(-6, +12)$) and $L_- = M + D$ ($X - Y$, error vs $\theta$ in $(-15, +3)$). Since $E_{\text{true}} = \theta - f$ ($f \in [0, 1)$), integer error $\Delta = L - E_{\text{true}} \in (-15, +13)$, hence:
  $$\Delta \in [-14, +12] \qquad (26 \text{ bad residues modulo } 2^{16}).$$

**Lemma 2 (Zero-Weil Guard-Band & Bucket-Mass Bounds).**
Any contiguous block of $m$ integers in $[0, 2^{192})$ contains at most $\lceil m p / 2^{192} \rceil$ integers $x \in [0, p)$, hence at most $2 \lceil m p / 2^{192} \rceil$ curve points $(x, \pm y) \in E(\mathbb{F}_p)$.
1. Defining $E_{\text{good}} := \{Z \in E(\mathbb{F}_p) \setminus \{\mathcal{O}\} : E_{\text{true}}(Z) \bmod 2^{16} \in [14, 2^{16} - 13]\}$, every label emitted for $Z \in E_{\text{good}}$ has identical top 176 bits `L >> 16 == E_true(Z) >> 16` (identical `home_id`, `bkt`, and 45-bit `L0[60:16]`), with excluded fraction:
   $$\eta_{\text{guard}} := \frac{2 \cdot 2^{176} (\lceil 14 p / 2^{192} \rceil + \lceil 12 p / 2^{192} \rceil)}{r - 1} \le 0.000793458.$$
2. Any bucket of width $W$ integers in $E_{\text{true}}$ expands to $W + 26$ integers, giving single-bucket mass $q_b \le q_W^{\text{ub}} := 2 \lceil (W + 26) p / 2^{192} \rceil / r$ and total expanded mass $\sum_{b=0}^{N_W - 1} q_b \le \Sigma_W^{\text{ub}} := 1 + 2 N_W \lceil 26 p / 2^{192} \rceil / r$, hence $\sum_b q_b^2 \le q_W^{\text{ub}} \Sigma_W^{\text{ub}}$.

---

## 4. Degree-6 Monic Polynomial Lemma for Same-$Y$ Pairs

**Lemma 3 (Same-$Y$ Coordinate-Difference Bound).**
For any fixed $D = (x_D, y_D) \in E(\mathbb{F}_p) \setminus \{\mathcal{O}\}$ and any fixed $\delta \in \mathbb{F}_p$, at most $6$ values of $x_1 \in \mathbb{F}_p$ (at most $12$ points $P_1 \in E(\mathbb{F}_p)$) satisfy $x(P_1 + D) - x(P_1) \equiv \delta \pmod p$.

*Proof.* For $x_1 \ne x_D$, $x(P_1 + D) - x_1 = \delta \iff y_1^2 + y_D^2 - (2 x_1 + x_D + \delta)(x_1 - x_D)^2 = 2 y_1 y_D$. Substituting $y_1^2 = x_1^3 - 3 x_1 + b$ yields $g(x_1) = -x_1^3 + O(x_1^2)$; squaring and subtracting $4 y_D^2 (x_1^3 - 3 x_1 + b)$ yields a monic degree-6 polynomial $+x_1^6 + O(x_1^5) \in \mathbb{F}_p[x_1]$ (identically non-zero for every $D \ne \mathcal{O}$ and $\delta$), which has $\le 6$ roots in $\mathbb{F}_p$ and $\le 12$ points on $E(\mathbb{F}_p)$. $\square$

**Corollary 3.1.** For any distinct $(X_1, \sigma_1) \ne (X_2, \sigma_2)$ with $X_1 \pm X_2 \ne \mathcal{O}$ and uniform $Y \in E(\mathbb{F}_p)$, $\Pr_Y[|x(X_1 + \sigma_1 Y) - x(X_2 + \sigma_2 Y)| \le \Delta] \le \frac{12 (2 \Delta + 1)}{r}$.

---

## 5. Independent Segments, Chen–Stein Bound, Selection-Bias-Free Capacity Budget, and Actual Stopping

### 5.1 Mutually Independent Re-Seeded Segments ($C_{\text{tot}} = 2^{97}$) and Bounded Sampling (`T_REJ = 16`)

Each of the $N_G = 2^{61}$ generators executes $G_{\text{grp}} = 1{,}024$ groups of $B_Y = 256$ parallel lanes, re-seeding each lane every $L_{\text{seg}} = 2^{20}$ steps (`2^18` segments/lane/group, $C_{\text{tot}} = 2^{97}$ mutually independent segments full horizon, $L_{\text{seg\_leaves}} = 3 \cdot 2^{31}$ leaves/segment). Each segment samples $(r_c, c_c, s_c) \in \mathbb{F}_r^\times \times \mathbb{F}_r \times \mathbb{F}_r^\times$ via **bounded `T_REJ = 16` rejection sampling** from ideal uniform 256-bit `RNDR` words (per-try rejection $\le (2^{256} - r + 1)/2^{256} < 2^{-127.99}$), computes $Y_0^{(c)} = [r_c] Q + [c_c] P$ and $S^{(c)} = [s_c] P$ via complete RCB Alg 4/6 (`<= 1,066,000 < 1,200,000` insns including `T_REJ = 16` sampling WC), archives $(r_c, c_c, s_c)$ in `seed_archive`, and steps $Y_u^{(c)} = Y_0^{(c)} + [u] S^{(c)}$ via `ychain_batch_p256`. Similarly, each $Y$-point samples $r_1 \in \mathbb{F}_p^\times$ via bounded `T_REJ = 16` rejection sampling (per-try rejection $\le (\varepsilon + 1)/2^{256} < 2^{-31.99}$). If any `T_REJ = 16` loop exhausts all 16 tries, that segment/batch aborts deterministically; across the entire full horizon ($3 C_{\text{tot}}$ mod-$r$ draws and $Y_{\text{tot}} = 2^{117}$ mod-$p$ draws), the union-bound rejection-exhaustion probability is:
$$\delta_{\text{rej}} := 3 C_{\text{tot}} \left(\frac{2^{256} - r + 1}{2^{256}}\right)^{16} + Y_{\text{tot}} \left(\frac{\varepsilon + 1}{2^{256}}\right)^{16} \le 1.2392 \times 10^{-119}.$$
Whenever no rejection abort occurs, every $Y_u^{(c)}$ is marginally uniform on $E(\mathbb{F}_p)$ independent of $r_c$, and for any $u_1 \ne u_2$ on the same segment, $(Y_{u_1}^{(c)}, Y_{u_2}^{(c)})$ is exactly uniform on $\{(A, B) \in E^2 : A \ne B\}$ (2-wise factor $r/(r-1)$).

### 5.2 Exact Chen–Stein Collision Bound ($b_3 \equiv 0$)

Over the first $g \in \{1, \dots, G_{\text{grp}}\}$ groups ($C(g) = g \cdot 2^{87}$ independent segments, $\Gamma(g) = (g/G_{\text{grp}})^2 \Gamma_{\text{tot}}$ cross-pool unordered leaf pairs $e$), let $I_e = 1$ iff $\ell_1 \in E_{\text{good}}$, $\ell_2 = \pm \ell_1$, $r_{c_1} \not\equiv \pm r_{c_2} \pmod r$, and $Y_i \ne \pm X_i$. Then $\mathbb{E}[I_e] \ge p_{\text{good}} = \frac{r-3}{r-1} \frac{2 |E_{\text{good}}|}{r^2} \frac{r-4}{r}$, giving $\mu_g \ge 8.975294711$ and $\mu_{\text{ub}} = \Gamma_{\text{tot}} \cdot 2/r \approx 8.982422$. With $B_e(g)$ = all pairs sharing $\ge 1$ segment with $e$:
- $b_3(g) \equiv 0$ (total mutual independence of segments);
- $b_1(g) \le 4 \mu_{\text{ub}}(g)^2 / C(g)$;
- $b_2(g) \le b_1(g) + \frac{4 r}{r-1} \mu_{\text{ub}}(g)^2 / C(g)^2 \le 5 \mu_{\text{ub}}(g)^2 / C(g)$ (one-shared-segment pairs factor identically; two-shared-segment pairs with $(u_1, u_2) = (u'_1, u'_2)$ are impossible or fix $(Y_1, Y_2)$ by **Lemma 1**, and $(u_1, u_2) \ne (u'_1, u'_2)$ satisfy $\mathbb{E}[I_e I_f] \le 4/(r(r-1))$ via independent uniform $(s_1, s_2)$).
Hence $\Pr[W_g = 0] \le \exp(-\mu_g (g/G_{\text{grp}})^2) + 9 \mu_{\text{ub}}(g)^2 / C(g)$, giving $p_{\text{no\_coll}} := \Pr[W = 0] \le 1.2650 \times 10^{-4}$ at $g = G_{\text{grp}}$.

### 5.3 Selection-Bias-Free Weighted Pair Bound for Capacity Failures

Let $\mathcal{E}$ be all $\Gamma_{\text{tot}}$ cross-pool leaf pairs, $W = \sum_{e \in \mathcal{E}} I_e$, and for each **fixed** pair $e = (\ell_1 \in c_1, \ell_2 \in c_2) \in \mathcal{E}$ let $F_e \in \{0, 1\}$ indicate that any capacity or walk cap fails for $e$: specifically, at $e$'s landing home $h(e)$, overflow bucket $B_{\text{ovf}}(e)$, or generators $(g_1(e), g_2(e))$, either $O_{h(e)} \ge \mathrm{CAP}_H$, $C_{h(e)} \ge \mathrm{CAND\_CAP}$, $R_{g_1(e)} \ge \mathrm{REQ\_CAP\_GRP}$, $R_{g_2(e)} \ge \mathrm{REQ\_CAP\_GRP}$, or the `HH_OVF` bucket count reaches $\mathrm{OVF\_WALK\_CAP} = 64$. Let $D = \sum_{e \in \mathcal{E}} I_e (1 - F_e)$ be the number of detected good collisions, and define the global detection/abort failure event:
$$E_{\text{fail\_det}} := \left\{\sum_{e \in \mathcal{E}} I_e F_e \ge 1\right\} \cup E_{\text{rej\_abort}}.$$

**Theorem 0 (Zero-Selection-Bias Inclusion & Weighted Union Bound).**
Deterministically, $\{D = 0\} \subseteq \{W = 0\} \cup E_{\text{fail\_det}}$; moreover, for every group $g \in \{0, \dots, G_{\text{grp}} - 1\}$, the actual algorithm execution indicator $A_g^{\text{run}} := \mathbf{1}[\text{algorithm has not terminated before group } g]$ satisfies deterministically:
$$A_g^{\text{run}} \;\le\; \mathbf{1}[W_g = 0] + \mathbf{1}_{E_{\text{fail\_det}}} \;=\; I_g^{\text{surv}} + \mathbf{1}_{E_{\text{fail\_det}}}.$$
By Markov's inequality and linearity of expectation over all **fixed** pairs $e \in \mathcal{E}$ (never conditioning on a data-dependent winner!):
$$\Pr[E_{\text{fail\_det}}] \;\le\; \sum_{e \in \mathcal{E}} \Pr[I_e = 1] \cdot \Pr[F_e = 1 \mid I_e = 1] \;+\; \delta_{\text{rej}} \;\le\; \mu_{\text{ub}} \cdot \max_{e \in \mathcal{E}} \Pr[F_e = 1 \mid I_e = 1] \;+\; \delta_{\text{rej}}.$$

*Proof of $\max_e \Pr[F_e = 1 \mid I_e = 1]$ for a fixed pair $e = (\ell_1 \in c_1, \ell_2 \in c_2)$:* Conditioned on $I_e = 1$, the event $I_e$ depends **solely** on segments $(c_1, c_2)$; hence all remaining $C_{\text{tot}} - 2$ segments are **100% independent** of $I_e$, and the colliding point $Z^* = \ell_1$ is uniform on $E_{\text{good}}$ independent of all other $C_{\text{tot}} - 2$ segments.
1. **`CAP_H = 2^{44}` at $h(e)$ (Independent-Segment Chebyshev):** Deterministically $O_{h(e)} \le N_{h(e)} \le 2 L_{\text{seg\_leaves}} + N_{h(e)}^{\text{other}}$. Using $\mathbb{E}[N_{h(e)}^{\text{other}}] \le S_{\max} q_h^{\text{ub}}$ and $\mathrm{Var}(N_{h(e)}^{\text{other}}) \le S_{\max} q_h^{\text{ub}} + S_{\max}(2 M_X - 1) p_{\text{home}}^{\text{sameY}} + C_{\text{tot}} L_{\text{seg\_leaves}}^2 (q_h^{\text{ub}})^2 \frac{r}{r-1}$, Chebyshev gives $\delta_{\text{CAP\_H}}^{\text{fixed}} \le 5.0580 \times 10^{-8}$.
2. **`CAND_CAP = 2^{24}` at $h(e)$ (One-Line Markov):** Reserving 1 slot for $e$, $\mathbb{E}[C_{h(e)}^{\text{false}} \mid I_e = 1] \le \frac{1}{2} S_{\max}^2 q_{176}^{\text{ub}} q_h^{\text{ub}} + 2 L_{\text{seg\_leaves}} S_{\max} q_{176}^{\text{ub}} + L_{\text{seg\_leaves}}^2 q_{176}^{\text{ub}} \frac{r}{r-1} + (2 M_X)^2 p_{176}^{\text{sameY}}$ (Lemma 1 + Lemma 3 on colliding step), giving $\delta_{\text{CAND\_CAP}}^{\text{fixed}} \le 8.4016 \times 10^{-9}$.
3. **`REQ_CAP_GRP = 2^{48}` at $g_1(e), g_2(e)$ (One-Line Markov):** Bounding a single group's requests conservatively by the full-lifetime expectation touching $g_1(e)$ (or $g_2(e)$) against the allocated `8 PiB/gen` per-group buffer gives $\delta_{\text{REQ\_CAP}}^{\text{fixed}} \le 6.7082 \times 10^{-8}$.
4. **`OVF_WALK_CAP = 64` at $B_{\text{ovf}}(Z^*)$ (Two-Step Exact Bernoulli Chernoff):**
   - Probability that ANY other segment $c \notin \{c_1, c_2\}$ places $\ge 2$ leaves into $B_{\text{ovf}}(Z^*)$ (averaging over independent uniform $Z^* \in E_{\text{good}}$ using Lemma 3 + 2-wise segment uniformity):
     $p_{\ge 2} \le S_{\max}(2 M_X - 1) p_{\text{ovf}}^{\text{sameY}} (Q_{\text{ovf}}^{\text{ub}} \frac{r}{|E_{\text{good}}|}) + C_{\text{tot}} \frac{L_{\text{seg\_leaves}}^2}{2} (Q_{\text{ovf}}^{\text{ub}})^2 \frac{r}{r-1} < 2^{-94}$.
   - Probability that $(c_1, c_2)$ places any 3rd leaf into $B_{\text{ovf}}(Z^*)$ (Lemma 3 on colliding step + non-colliding steps): $p_{\text{extra}} < 2^{-94}$.
   - Otherwise, extra leaves in $B_{\text{ovf}}(Z^*)$ are a sum of $C_{\text{tot}} - 2$ **independent Bernoulli `{0, 1}`** random variables with mean $\le \mu_B = S_{\max} Q_{\text{ovf}}^{\text{ub}} \approx 3.001$. Multiplicative Chernoff gives $\Pr[\sum \mathrm{Bern} \ge 62] \le (e \mu_B / 62)^{62} < 2^{-180}$ (`ledger.py` uses exact rational $e < 2718281829 / 10^9$).
   - Total $\delta_{\text{walk}}^{\text{fixed}} \le 6.6265 \times 10^{-29}$.

Multiplying by $\mu_{\text{ub}} \le 8.982422$ and adding $\delta_{\text{rej}}$:
$$\Pr[E_{\text{fail\_det}}] \;\le\; \delta_{\text{cap}}^{\text{tot}} + \delta_{\text{rej}} \;\le\; 1.1324 \times 10^{-6} + 1.2392 \times 10^{-119},$$
$$\mathrm{lo\_run} = 1 - p_{\text{no\_coll}} - \Pr[E_{\text{fail\_det}}] \ge 0.999872370993749,$$
$$K_{\text{gate}} = 132727062922309275811905138019406561377, \quad p_{\text{gate}} = \frac{K_{\text{gate}}}{2^{128}} \le 0.390049781666023,$$
with exact rational assertions `p_gate * lo_run >= 39/100` and `(K_gate - 1)/2^128 * lo_run < 39/100`.

---

## 6. Unconditional Carry Theorems, Chain-Deletion Factorization, and Actual-Stopping Work Bound

### 6.1 Unconditional Semi-Reduced Carry/Fold Theorems (Zero `H_T` Heuristic)

**Theorem 1 (Semi-Reduced Montgomery Sign-Pairing).**
For any canonical $u \in [\varepsilon, p - \varepsilon]$ and any semi-reduced $v \in [0, 2^{256})$ (including $v \ge p$), at most one of $\mathrm{MontRed}(u v)$ and $\mathrm{MontRed}((p - u) v)$ is $\ge 2^{256}$.

*Proof.* $T_1 + T_2 = p v \implies q_1 + q_2 \equiv -v \pmod{2^{256}} \implies q_1 + q_2 \le 2 \cdot 2^{256} - v \implies M_1 + M_2 = (v + q_1 + q_2) p / 2^{256} \le 2 p < 2 \cdot 2^{256}$. $\square$

Since any $z \in [0, 2^{256})$ with $z \bmod p \in [\varepsilon, p - \varepsilon]$ is automatically canonical ($< p$), pairing $r_1 \leftrightarrow -r_1$ or $\varepsilon_2 = 0 \leftrightarrow 1$ bounds all 5 `MontMul`s per triple unconditionally: `A_j`, `B_next`, `I_123` $\le \frac{1}{2} + \frac{2\varepsilon}{p-1}$; `I_12` $\le \frac{1}{2} + \frac{12\varepsilon}{r}$ (degree-3 cubic roots); `i_1` $\le \frac{1}{2} + \frac{8\varepsilon}{r}$ (degree-2 quadratic roots).

**Theorem 2 (Exact Carry-Fold Characterization for `D32`, `D21`, `D31`).**
Because each `(64, 96, 96)` lookup evaluates $c Z \equiv c(Z \bmod p) \pmod p$ for any semi-reduced $Z \in [0, 2^{256})$ and adds a semi-reduced base $< 2^{256}$, the pre-fold sum is $S_{\text{raw}} = S + k p = c \cdot 2^{256} + S_{\text{lo}}$ with $S \in [0, p)$, $k \in \{0, 1, 2, 3, 4\}$, $c \in \{0, 1, 2, 3\}$. Then $S_{\text{lo}} + c \varepsilon \ge 2^{256} \iff \varepsilon \le S < k \varepsilon$. Since $4 \varepsilon < p / 2$, pairing $\varepsilon_2 = 0 \leftrightarrow 1$ ($S \leftrightarrow p - S$) gives $\Pr_{\varepsilon_2}[\text{fold carry}] \le \frac{1}{2}$ deterministically.

All remaining conditional paths—`3x MontSqr`, `d_2`, `d_3`, and both `fwd` folds—are charged at **100% deterministic worst case**.

### 6.2 Actual-Stopping Expected Work via Theorem 0 + Chain-Deletion Factorization

By Theorem 0, for every group $g$, $A_g^{\text{run}} \le I_g^{\text{surv}} + \mathbf{1}_{E_{\text{fail\_det}}}$. Hence total opened-run expected work satisfies:
$$\mathbb{E}[W_{\text{opened}}] \;=\; \mathbb{E}\!\left[W_{\text{init}} + \sum_{g=0}^{G_{\text{grp}}-1} A_g^{\text{run}} W_g\right] \;\le\; \underbrace{W_{\text{init}} + \sum_{g=0}^{G_{\text{grp}}-1} \mathbb{E}[I_g^{\text{surv}} W_g]}_{E_{\text{run}}^{\text{ideal-stop}}} \;+\; \underbrace{\Pr[E_{\text{fail\_det}}] \cdot W_{\text{opened}}^{\text{WC}}}_{\text{row\_cap\_tail}}.$$

1. **Ideal-stop sum $\mathbb{E}[I_g^{\text{surv}} W_g]$ (Chain-Deletion Factorization):** For any event $E$ touching $\le 4$ segments $S_4$, deterministically $I_g^{\text{surv}} \le I_g^{\text{surv}}(\setminus S_4)$, which is independent of $E$ and deletes fraction $\le 8 / C(g)$ of $\mu_g(g)$, yielding $\mathbb{E}[I_g^{\text{surv}} \mathbf{1}_E] \le p_{\text{surv}}^{\text{del4}}(g) \Pr[E]$. This prices all `CASP` losses (`+10` insns WC cold delta including `ubfx x10, x10, #0, #44`) and all `ovf_scan_p256` chain visits (`V3` + `V4` across all 1/2/3/4-segment subcases using the exact non-contiguous 4-to-1 bound $Q(B_{\text{ovf}}) \le 4 q_s^{\text{ub}}$ and Corollary 3.1).
2. **Strict finite all-path worst case $W_{\text{opened}}^{\text{WC}}$ & `row_cap_tail`:** Because `gate_p256` (`<= 134` insns), all scalar rejection-sampling loops (`T_REJ = 16`), `ovf_scan_p256` (`OVF_WALK_CAP = 64`, charging worst-case `1 + 64 = 65` candidate hits per record!), `CAP_H`, `CAND_CAP`, and `G_grp = 1,024` are all hard-bounded deterministically, every single execution path has strict finite work:
   $$W_{\text{total}}^{\text{WC}} = 256 + W_{\text{opened}}^{\text{WC}} \le 2^{130.653225} \text{ units}.$$
   Multiplying $W_{\text{opened}}^{\text{WC}}$ by $\Pr[E_{\text{fail\_det}}] \le 1.1324 \times 10^{-6}$ adds `row_cap_tail <= 0.0161` insns/inc (`0.004%` of `E_run`), rigorously charging all possible post-capacity-loss continuation work until termination!

---

## 7. Complete Assembly Instruction Audit & Exact Rational Cost Ledger

All counts below are parsed directly from `fwd_p256.s` (`1,108` insns), `bwd_p256.s` (`2,571` insns), and `home_p256.s` (`476` insns) by `ledger.py` and audited with `clang -target aarch64-linux-gnu -march=armv8.7-a+ls64+lse+rng -Wall -Wextra -c` (`encoding_audit.json`, `4,155` static insns, `rc = 0`):

| Cost Row / Kernel | Exact Parsed Count | Upper Bound (insns/inc) | Share of `E_run` |
|---|---|---|---|
| `fwd_triple_p256` (`6` inc/iter, `53` pro/epi) | `301` WC (`297.000` blinded) | `49.5000` | — |
| `bwd_triple_p256` (`3` inc/iter, `52` pro/epi) | `1,175` WC (`1,161.000` blinded) | `387.0000` | — |
| `B_inv=64` inv + `T_REJ=16` `r_1` (`gfp_inv` `22,521`) + `ychain` (`220,960`) + `yprep` (`2,088`) + reseed (`1.2M/2^20`) + glue | exact WC | `1.3299` | — |
| **Total `row_leaf_hot`** | — | **`<= 437.8299`** | **`96.926%`** |
| `row_ovf_scan` (`18`/rec + `14`/visit + `12`/hit + `32`/grp) | exact parsed | **`<= 6.0244`** | **`1.334%`** |
| `row_zero_init` (`zero_zva_256`: `130` / 16 KiB, 256B `DC ZVA`) | `544 TiB/H × 2^87` | **`<= 4.8560`** | **`1.075%`** |
| `row_casp_cold` (`L_cp`/`L_cm` with `ubfx #0,#44`: `+10` WC) | `+10` / overflow leaf | **`<= 2.8272`** | **`0.626%`** |
| `row_bank_build` (`tbld_*`: `34/19/25/44` WC + outer init) | `512` pools × `10` × `1,024` × `(2^64 + 2^97)` | **`<= 0.1637`** | **`0.036%`** |
| `row_cap_tail` ($\Pr[E_{\text{fail\_det}}] \cdot W_{\text{opened}}^{\text{WC}}$) | exact | **`<= 0.0161`** | **`0.004%`** |
| `row_sync_res` (barriers `128`/ep/grp + `3,000,000`/cand RCB + 6-way disambig + `[x]P == Q`) | exact | **`<= 0.0001`** | **`0.000%`** |
| **Opened-Run Total `E_run`** | — | **`<= 451.717070` eff. insns/inc (`<= 2^{135.649353}` insns = `<= 2^{125.683569}` units)** | **`100.000%`** |
| **Gated Total `E_total = 256 + p_gate * E_run`** | `p_gate <= 0.390049781666023` | **`<= 2^{134.291084}` insns = `<= 2^{124.325298851463301}` units** | — |

---

## 8. Disclosed Scope, Limitations, and Machine Premises

1. This submission establishes an **analytical classical complexity upper bound** under `tracks/classical-group-work-v2.json`; it is **not** a practical break of NIST P-256 and does not claim production execution or physical hardware feasibility.
2. All analytical machine premises (blocking single-outstanding decode bridge with per-initiator route latches, Normal Non-Cacheable PoC atomic serialization with `<= 2^56` per-home in-flight cold `LDADD` backpressure, `FEAT_LS64`, `FEAT_LSE`, ideal `FEAT_RNG` with hard `T_REJ = 16` bounds, 256B `DC ZVA`, and global group barriers) are disclosed in `fabric.md`. Under `no-LS64`, the recomputed claim is `124.456531634454350`.
3. `experiment.py` verifies the exact-rational certificate, assembly hashes/encodings, instruction-exact simulation of all 12 kernels including an end-to-end zero-synthesis `bwd_triple_p256 -> R2_OVERFLOW -> ovf_scan_p256 -> dlog recovery` test on genuine NIST P-256 points at a non-zero `(H mod 2^20) != 0` home, builder-to-reader equality, `CAP_H` bounce-back, `OVF_WALK_CAP = 64` truncation, bounded `T_REJ = 16` `gate_p256` exhaustion, Theorems 1–2 (`k = 1..4`), RCB Alg 4/6, small-curve $a = -3$ trials, and 5 negative controls strictly at their finite tested scope.
