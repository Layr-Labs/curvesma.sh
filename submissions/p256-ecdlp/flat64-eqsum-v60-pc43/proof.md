# Zero-Heuristic Proof of Correctness, Success Probability, and Complexity (`flat64-eqsum-v60-pc43`)

## 1. Main Theorem

Let $E/\mathbb{F}_p: y^2 = x^3 - 3x + b$ be NIST P-256 (SEC 2 v2.0 Section 2.4.2) of prime order $r$, with generator $P$ and uniform challenge $Q = [x]P$ (including $Q = O$, $x = 0$). On the flat 64-bit role-separated scalar ARMv8.7-A cluster `grid73_sep` (`machine.md`), the cold classical algorithm `flat64-eqsum-v60-pc43` with fresh independent coins and zero nonuniform advice:

1. **Terminates on every execution path** with worst-case work at most $2^{132.691993}$ target-group-operation equivalents ($C = 1{,}000$ scalar ARMv8.7-A instructions per unit).
2. **Succeeds with provable probability at least $0.39$:** a 6-instruction constant-time startup gate (`gate_p256`) opens the main run with probability $p_{\mathrm{gate}} = K_{\mathrm{gate}} / 2^{128} \le 0.390010713424034$, and conditional on opening, the algorithm outputs the exact secret scalar $x$ (verified by $Q = [x]P$) with probability at least $\mathrm{lo\_run} \ge 0.999972530436562$, satisfying $p_{\mathrm{gate}} \cdot \mathrm{lo\_run} \ge 39/100$.
3. **Has total expected classical work at most**
   $$\mathbb{E}[W_{\mathrm{tot}}] \;\le\; 2^{124.341598773031549} \quad\text{units} \quad\left(\text{exact rational } \frac{124341598773031549}{1000000000000000}\right),$$
   certified with exact `fractions.Fraction` arithmetic in `ledger.py` (enclosure $[124.341598773031548673, 124.341598773031548674]$).
4. **Uses strictly private flat 64-bit per-node memory** ($17{,}584{,}343{,}387{,}892{,}462{,}080\text{ B} \le 2^{63.930926}\text{ B} < 2^{64}\text{ B}$ per $G$-node; $9{,}239{,}135{,}735{,}330{,}749{,}632\text{ B} \le 2^{63.002464}\text{ B} < 2^{64}\text{ B}$ per $H$-node; cluster total $\le 2^{136.007817}\text{ B}$) and includes all preprocessing (zeroing, table build, Phase 0: $\le 2^{116.868687}$ units) inside the total bound.

All bounds are purely elementary and zero-heuristic: no Weil character sums, no Fourier/Parseval approximations, no 3-wise same-chain assumptions, and no unproved independence hypotheses. Complete proofs of the five supporting analytical modules (`K_DIR` table build, Chen-Stein survival, Abel-summation flush, Lemma 4B capacity tails, and 2-slot Spitzer-Renewal with independent-copy resampling coupling) appear in `lemmas.md`.

## 2. Equal-Sum Hexad Algebra and Newton Telescoping

Each $G$-node holds one Equal-Sum Hexad $(X_0, X_1, X_2, X_3, X_4, X_5)$ mined in Phase 0 (`phase0.md`), with $x_j := x(X_j)$, $y_j := y(X_j)$, and common pair sum
$$x_0 + x_1 \equiv x_2 + x_3 \equiv x_4 + x_5 \equiv s \pmod{p}.$$
Define pair products $c_m := x_{2m} x_{2m+1} \bmod p$ and differences $d_m := x_{2m+1} - x_{2m} \bmod p$ for $m \in \{0, 1, 2\}$.

### 2.1 Startup Blinding and Sign-Unified Newton Telescoping

At startup, the cluster draws fresh independent coins $(\lambda_u, \sigma_Q, \sigma_2) \sim \mathrm{Unif}(\mathbb{F}_p^* \times \{+1, -1\}^2)$ and an independent affine hash $(M, A_{\mathrm{aff}}) \sim \mathrm{Unif}(\mathbb{F}_p^* \times \mathbb{F}_p)$. Set $\lambda_p := \lambda_u \sigma_2 \bmod p$, $c'_m := \lambda_p c_m \bmod p$, $m_{01} := (c'_0 + c'_1)/2 \bmod p$, and $\delta_{01} := (c'_0 - c'_1)/2 \bmod p$.

For any $Y = (t, y_Y)$ in a batch of $B_Y = 65{,}536$ chain points ($t = x(Y)$, $y_Y = y(Y)$), define
$$u'(t) := \lambda_p(t^2 - st) \bmod p, \qquad v_{01}(t) := u'(t) + m_{01} \bmod p.$$
Because $(t - x_{2m})(t - x_{2m+1}) = t^2 - st + c_m = \lambda_p^{-1}(u'(t) + c'_m)$, the degree-6 denominator polynomial factors as
$$Q_{01}(t) := \sigma_Q\big(v_{01}(t)^2 - \delta_{01}^2\big) = \sigma_Q (u' + c'_0)(u' + c'_1), \qquad Q_6(t) := Q_{01}(t)\big(u'(t) + c'_2\big) = \sigma_Q \lambda_p^3 \prod_{j=0}^{5}(t - x_j).$$
Each batch multiplies $Q_6(t_k)$ into a Montgomery prefix product $P_k = P_{k-1} Q_6(t_k)$ seeded by a fresh random blind $P_0 = r_1 \sim \mathrm{Unif}(\mathbb{F}_p^*)$ (`fwd_hexad_pos_p256` for $\sigma_Q = +1$, `fwd_hexad_neg_p256` for $\sigma_Q = -1$). One canonical Fermat inversion `gfp_inv_p256` computes $B_{B_Y} = P_{B_Y}^{-1}$, and the single sign-unified backward kernel `bwd_hexad_p256` recovers all six scaled reciprocals $i'_j := \sigma_Q \lambda_u^{-1} (t - x_j)^{-1}$ via Newton telescoping:

1. **Batch peel:** $B_{k-1} = B_k Q_6(t_k)$, $J_3 = B_k P_{k-1} = Q_6(t_k)^{-1}$.
2. **Pair-product reciprocals:**
   $$J_2 = J_3 (u' + c'_2) = \frac{\sigma_Q}{(u' + c'_0)(u' + c'_1)}, \qquad I_{p,0} = J_2 (u' + c'_1) = \frac{\sigma_Q}{u' + c'_0}.$$
   By exact partial-fraction identities (with constants $k_{01} = c'_0 - c'_1$, $k_{02} = c'_0 - c'_2$, $k_{12} = (c'_1 - c'_2)(c'_0 - c'_2)$),
   $$I_{p,1} = \frac{\sigma_Q}{u' + c'_1} = I_{p,0} + k_{01} J_2, \qquad I_{p,2} = \frac{\sigma_Q}{u' + c'_2} = I_{p,0} + k_{02} J_2 + k_{12} J_3.$$
   One dual 5-window table on $J_2$ and one single 5-window table on $J_3$ compute both $I_{p,1}$ and $I_{p,2}$ without extra multiplications.
3. **Individual reciprocals:** Since $\sigma_2^2 = 1$, for each $m \in \{0, 1, 2\}$,
   $$i'_{2m} = I_{p,m} \cdot \big(\sigma_2(t - x_{2m+1})\big) = \frac{\sigma_Q \lambda_u^{-1}}{t - x_{2m}}, \qquad i'_{2m+1} = i'_{2m} + (\sigma_2 d_m) I_{p,m} = \frac{\sigma_Q \lambda_u^{-1}}{t - x_{2m+1}}.$$
   Because $\sigma_2 d_m$ is baked into the 5-window $I_{p,m}$ table and $\sigma_2 t$ is baked into `yprep_hexad_p256`, the same `bwd_hexad_p256` binary executes identically for all four $(\sigma_Q, \sigma_2) \in \{+1, -1\}^2$.

### 2.2 Affine Hash Evaluation and Centered 10-Row Torus Rounding

Expanding $y_Y^2 = t^3 - 3t + b$ around $x_j$ yields the exact elliptic curve chord identity
$$x(X_j \pm Y) = 2 y_j^2 (t - x_j)^{-2} + (3 x_j^2 - 3)(t - x_j)^{-1} + x_j \mp 2 y_j y_Y (t - x_j)^{-2}.$$
Because $\sigma_Q^2 = 1$, $(i'_j)^2 = \lambda_u^{-2}(t - x_j)^{-2}$ is independent of $\sigma_Q$. Applying the affine map $f(z) = (M z + A_{\mathrm{aff}}) \bmod p$:

- The 5-window table $c_{1,j}(i'_j)$ (built by `tbld_c1_p256`) stores 192-bit torus words $\lfloor (I_0 + k d) / 2^{64} \rfloor \bmod 2^{192}$ from the 256-bit fixed-point recurrence $I_0 + k d$ for $M (3 x_j^2 - 3) \sigma_Q \lambda_u w_k / p$, with Window 0 adding $M x_j + A_{\mathrm{aff}}$ plus the centering bias $+5 \cdot 2^{64}$.
- Branchless `MontSqr(i'_j)` produces a 256-bit value $w'_j$ and carry bit $c \in \{0, 1\}$ in `NZCV.C`. The 5-window table $\mathrm{comb}_j(w'_j, c)$ (built by `tbld_comb_p256` with a dedicated Window-4 slab for $c = 1$ via `csel`) accumulates both the 192-bit torus term $M \cdot 2 y_j^2 \lambda_u^2 (i'_j)^2$ and the 256-bit mod-$p$ multiplier $u_j = M \lambda_u^2 y_j (i'_j)^2$ with carry $c_{\mathrm{acc}} \in \{0, 1, 2, 3, 4\}$.
- A 39-instruction split-word `TP_448` product (`bwd_hexad_p256.s`) multiplies $u_j$ by the 448-bit fractional expansion $F = \lfloor 2^{448} (2 y_Y \bmod p) / p \rfloor = \sum_{j=0}^{6} f_j 2^{64 j}$ (stored in `yprep` line 0) and folds $c_{\mathrm{acc}}$ via a single `ld64b` from `yprep` line $3 + c_{\mathrm{acc}}$ (`carry_fold[0..4]`, each word storing $\mathrm{cf}_k + 4 \bmod 2^{64}$).

**Lemma 1 (Exact Centered 10-Row Error Envelope Including Table-Builder Drift).** Let $T(z) = (T_2(z), T_1(z), T_0(z)) \in [0, 2^{64})^3$ denote the exact 192-bit torus value $\lfloor 2^{192} f(z) / p \rfloor$. Every emitted 3-word label $(\hat{L}_2, \hat{L}_1, \hat{L}_0)$ of `bwd_hexad_p256` satisfies
$$\hat{L}_0 - T_0 \in [-10, +10] \pmod{2^{64}}, \qquad \hat{L}_1 - T_1 \in [-5, +5] \pmod{2^{64}}, \qquad \hat{L}_2 - T_2 \in [-5, +5] \pmod{2^{64}}.$$

*Proof.* Split the exact real torus sum into $R_A \pm R_B \pmod{2^{192}}$, where $R_A = T_A + \theta_A$ is the exact linear + $2 y_j^2$ part and $R_B = T_B + \theta_B$ is the exact $2 y_j y_Y$ part ($\theta_A, \theta_B \in [0, 1)$).

1. **10-row linear torus sum $A_{\mathrm{emit}}$ with full $2^{52}$-row table-builder drift:** In `tbld_c1_p256` (linear sweep of length $\le 2^{52}$) and `tbld_comb_p256` (`K_DIR` progressions of length $\le 2^{52}$), each 256-bit increment $d = \lfloor \Delta \rfloor$ (including backward Dirichlet strides via `dt_bwd = floor(2^{256} ((-s \beta) \bmod p) / p)`, `lemmas.md` Lemma L1) drops $\theta = \Delta - d \in [0, 1)$ per step, and the initial value $I_0$ drops $\theta_0 \in [0, 1)$. At any row index $k < 2^{52}$, the cumulative 256-bit deficit is $\theta_0 + k \theta < 2^{52}$; truncating the low 64-bit word drops $\phi_k < 2^{64}$, so dividing by $2^{64}$ gives a per-row deficit $\eta_i = (\phi_k + \theta_0 + k \theta) / 2^{64} \in [0, 1 + 2^{-12})$. Summing 10 rows with full carry propagation (`adds/adcs/adc`) and Window-0 bias $+5$ yields an integer error
   $$e_A := A_{\mathrm{emit}} - T_A \equiv 5 + \theta_A - \sum_{i=1}^{10} \eta_i \in \big(-5 - 10 \cdot 2^{-12},\; +6\big) \cap \mathbb{Z} = \{-5, -4, \dots, +5\} \pmod{2^{192}}.$$
   Word-by-word, $A_0 = (T_{A,0} + e_A) \bmod 2^{64}$ with carry $\delta_{A,0} \in \{-1, 0, +1\}$ ($\delta_{A,0} = -1 \implies T_{A,0} \le 4$; $\delta_{A,0} = +1 \implies T_{A,0} \ge 2^{64} - 5$), $A_1 = (T_{A,1} + \delta_{A,0}) \bmod 2^{64}$ with carry $\delta_{A,1} \in \{-1, 0, +1\}$ ($\delta_{A,1} = -1 \implies T_{A,1} = 0$; $\delta_{A,1} = +1 \implies T_{A,1} = 2^{64} - 1$), and $A_2 = (T_{A,2} + \delta_{A,1}) \bmod 2^{64}$.
2. **9-term `TP_448` column sums $B_{\mathrm{emit}}$:** Each output word of `TP_448` (`bwd_hexad_p256.s`) sums **9** unsigned 64-bit terms (`carry_fold` word $\mathrm{cf}_k$, 4 `madd` lows, and 4 `umulh` highs) plus `+4` baked into `carry_fold`, dropping carries between words. Let $S_k$ be the exact integer sum of those 9 terms before adding `+4`:
   $$S_0 = \mathrm{cf}_0 + \sum_{i=0}^{3}\big((u_i f_{4-i})_{\mathrm{lo}} + (u_i f_{3-i})_{\mathrm{hi}}\big), \qquad S_1 = \mathrm{cf}_1 + \sum_{i=0}^{3}\big((u_i f_{5-i})_{\mathrm{lo}} + (u_i f_{4-i})_{\mathrm{hi}}\big),$$
   and similarly $S_2$. The exact fractional part dropped below $2^{256}$ is
   $$\mathrm{drop}_B = \theta_{\mathrm{cf}} + \frac{u_{\mathrm{low}} \phi_F}{2^{256}} + \sum_{i=0}^{3} \frac{(u_i f_{3-i})_{\mathrm{lo}}}{2^{64}} + \sum_{i=0}^{2} \frac{u_i \sum_{j=0}^{2-i} f_j 2^{64(i+j)}}{2^{256}} \in [0, 9),$$
   so $d_0 := \lfloor \mathrm{drop}_B \rfloor \in \{0, \dots, 8\}$ and $T_B \equiv (S_0 + d_0) + S_1 2^{64} + S_2 2^{128} \pmod{2^{192}}$. Because every 64-bit product satisfies $u_i f_j \le (2^{64}-1)^2 = (2^{64}-2) 2^{64} + 1$, each `_hi` word is $\le 2^{64} - 2$ and $\sum_{i=0}^{3} \big((u_i f_{3-i})_{\mathrm{hi}} + (u_i f_{3-i})_{\mathrm{lo}} / 2^{64}\big) \le 4(2^{64} - 2 + 2^{-64})$. Summing all terms yields
   $$S_0 + \mathrm{drop}_B < 2^{64} + 4(2^{64}-1) + 4(2^{64}-2+2^{-64}) + 1 + 3 = 9 \cdot 2^{64} - 8 + 4 \cdot 2^{-64} \implies S_0 + d_0 \le 9 \cdot 2^{64} - 8,$$
   and
   $$S_1 + c_0 \le (2^{64}-1) + 4(2^{64}-1) + 4(2^{64}-2) + 8 = 9 \cdot 2^{64} - 5.$$
   Hence $c_0 := \lfloor (S_0 + d_0) / 2^{64} \rfloor \in \{0, \dots, 8\}$ with $c_0 = 8 \implies T_{B,0} \le 2^{64} - 8$, and $c_1 := \lfloor (S_1 + c_0) / 2^{64} \rfloor \in \{0, \dots, 8\}$ with $c_1 = 8 \implies T_{B,1} \le 2^{64} - 5$. Adding `+4` centers all three words: $B_{\mathrm{emit},0} - T_{B,0} \equiv 4 - d_0 \in [-4, +4]$, $B_{\mathrm{emit},1} - T_{B,1} \equiv 4 - c_0 \in [-4, +4]$, and $B_{\mathrm{emit},2} - T_{B,2} \equiv 4 - c_1 \in [-4, +4]$.
3. **Final wordwise `add`/`sub` and exact cross-word exclusion of $\pm 6$:**
   - On `L0`: $L_0^+ - T_0^+ \equiv e_A + (4 - d_0) - \kappa^+ \in [-10, +9]$ and $L_0^- - T_0^- \equiv e_A - (4 - d_0) + \kappa^- \in [-9, +10]$ ($\kappa^\pm \in \{0, 1\}$), both strictly inside $[-10, +10]$.
   - On `L1`: $L_1^+ - T_1^+ \equiv \delta_{A,0} + (4 - c_0) - c_0^+ \le +5$; reaching $-6$ requires $\delta_{A,0} = -1$ ($T_{A,0} \le 4$), $c_0 = 8$ ($T_{B,0} \le 2^{64} - 8$), and $c_0^+ = 1$, which is impossible since $T_{A,0} + T_{B,0} + \kappa^+ \le 2^{64} - 3 < 2^{64} \implies c_0^+ = 0$. Symmetrically, $L_1^- - T_1^- \equiv \delta_{A,0} - (4 - c_0) + b_0^- \ge -5$; reaching $+6$ requires $\delta_{A,0} = +1$ ($T_{A,0} \ge 2^{64} - 5$), $c_0 = 8$ ($T_{B,0} \le 2^{64} - 8$), and $b_0^- = 1$, impossible since $T_{B,0} + \kappa^- \le 2^{64} - 7 < T_{A,0} \implies b_0^- = 0$.
   - On `L2`: $L_2^+ - T_2^+ \equiv \delta_{A,1} + (4 - c_1) - c_1^+ \le +5$; reaching $-6$ requires $\delta_{A,1} = -1$ ($T_{A,1} = 0$) and $c_1 = 8$ ($T_{B,1} \le 2^{64} - 5$), giving $T_{A,1} + T_{B,1} + c_0^+ \le 2^{64} - 4 < 2^{64} \implies c_1^+ = 0$. Symmetrically, $L_2^- - T_2^- \equiv \delta_{A,1} - (4 - c_1) + b_1^- \ge -5$; reaching $+6$ requires $\delta_{A,1} = +1$ ($T_{A,1} = 2^{64} - 1$) and $c_1 = 8$ ($T_{B,1} \le 2^{64} - 5$), giving $T_{B,1} + b_0^- \le 2^{64} - 4 < T_{A,1} \implies b_1^- = 0$. $\square$

## 3. Zero-Heuristic Branch Expectations (All Cold Folds)

Every conditional branch in `fwd_hexad_{pos|neg}_p256` and `bwd_hexad_p256` has an elementary, exact upper bound requiring zero heuristics:

| Branch Site | Mechanism | Exact Upper Bound |
|---|---|---|
| `fwd: P_y`, `bwd: B_next`, `bwd: i'_0, i'_2, i'_4` (5 `MontMul`s) | **Theorem 1C** (sign-paired uniform factors via $r_1, \lambda_u, \sigma_Q, \sigma_2$) | $\le \frac{1}{4} + \frac{16\varepsilon}{r}$ |
| `fwd: Q_6`, `bwd: J_3`, `bwd: J_2`, `bwd: I_{p,0}` (4 `MontMul`s) | **Pointwise $\sigma_Q$-sign-pairing** (note $\gcd(3, p-1) = 3$ on P-256, so $J_3$ uses exact $\sigma_Q$-parity) | $\le \frac{1}{2} + \frac{16\varepsilon}{r}$ |
| `fwd: u'_c2`, `bwd: u'_c1` (2 mod-$p$ additions) | **Pointwise $\sigma_2$-sign-pairing** ($u' \mapsto -u'$ under $\sigma_2 \mapsto -\sigma_2$) | $\le \frac{1}{2} + \frac{16\varepsilon}{r}$ |
| `fwd: v_01` (`t2_efold` carry) | Pointwise $\lambda_p$-sign-pairing | $\le \frac{1}{2} + \frac{64\varepsilon}{r}$ |
| `fwd: Q_01` (`w_lo - K_c` vs `K_c - w_lo` with double-borrow guard in `neg`) | **Pointwise disjoint over $\sigma_Q \in \{+1, -1\}$** (`4` insts in `pos` on $w_{\mathrm{lo}} < K_c$, `5` or `9` insts in `neg` on $w_{\mathrm{lo}} > K_c$) | $\le \frac{9}{2}$ insts/hexad |
| `bwd: 3x t_diff` ($\sigma_2(t - x_{2m+1})$) | **Theorem 1B** (pointwise disjoint under $\sigma_2 \mapsto -\sigma_2$) | $\le \frac{1}{2}$ |
| `bwd: I_{p,1}`, `I_{p,2}`, `3x i'_o` (`efold` overflow) | **Deterministic 3-line `efold` lemma** (Lemma 2, lazy inputs $\in [0, p + \varepsilon)$) | $\le \frac{6\varepsilon}{p-1}$ (`12` for $I_{p,2}$) |

**Lemma 2 (Exact 3-Line `efold` Bound and Universal `fwd: Q_01` Lazy-Domain Exactness).** First, in `fwd_hexad_{pos|neg}_p256`, the lazy input $v_{01} \in [0, R)$ produces an unreduced Montgomery square $s = (v_{01}^2 + m p)/R \le ((R-1)^2 + (R-1)p)/R = R + p - 2 < 2R$, written $s = c R + w_{\mathrm{lo}}$ with $c \in \{0, 1\}$, $w_{\mathrm{lo}} \in [0, R)$, and $w_{\mathrm{lo}} \le p - 2$ when $c = 1$; the selected table entry $K_c \in [0, p)$ satisfies $K_0 = \delta^2 \bmod p$ and $K_1 = (\delta^2 - R) \bmod p$.
- In `fwd_hexad_pos_p256`, $w_{\mathrm{lo}} - K_c \in (-p, R)$: if $w_{\mathrm{lo}} \ge K_c$ (`b.cs`), the result lies in $[0, R)$; if $w_{\mathrm{lo}} < K_c$, a single $+p$ places $w_{\mathrm{lo}} - K_c + p \in (0, p) \subset [0, R)$.
- In `fwd_hexad_neg_p256`, $D := K_c - w_{\mathrm{lo}} \in (-R, p)$ (where $D < -p$ is reachable when $c = 0$ and $w_{\mathrm{lo}} \in [p, R)$, e.g. $v_{01} = p - 2^{129}$ giving $w_{\mathrm{lo}} = p + 4$ and $K_0 = 1$). On `b.cs`, $D \in [0, p)$. On borrow ($D \in (-R, 0)$), the 4-limb addition $U_0 + p = (D + p) + R$ (`subs #1; adcs x24; adcs xzr; adcs x25`) sets carry `C = 1` iff $D + p \ge 0$ (since $D < 0 \implies D + p < p < R$); `b.cs` returns $D + p \in [0, p)$, and fall-through ($D + p \in (-\varepsilon, 0)$) adds $p$ a second time to return $D + 2p \in (2p - R, p) \subset [0, p) \subset [0, R)$ deterministically for every $(v_{01}, K_c) \in [0, R) \times [0, p)$.
- Both outputs lie in $[0, R)$ and satisfy $Q_{01} \equiv \sigma_Q(v_{01}^2 R^{-1} - \delta^2) \pmod{p}$; downstream $Q_6 = \mathrm{MontMul}(Q_{01}, u'_{c2})$ takes inputs in $[0, R) \times [0, R)$ and produces $(a b + m p)/R \le R + p - 2 < 2R$, so a single carry-fold $-p$ lands in $[0, R)$. Averaging pointwise over uniform $\sigma_Q \in \{+1, -1\}$ (which is independent of $(v_{01}, w_{\mathrm{lo}}, K_c)$) bounds expected `Q_01` cold-fold work by $\frac{1}{2}(4\,\mathbf{1}[w_{\mathrm{lo}} < K_c] + 5\,\mathbf{1}[w_{\mathrm{lo}} > K_c] + 4\,\mathbf{1}[w_{\mathrm{lo}} > K_c + p]) \le \frac{9}{2}$ instructions per hexad with zero distributional assumptions on $(w_{\mathrm{lo}}, K_c)$.

Second, for `bwd_hexad_p256` 3-line `efold`, let $S = \sum_{\ell=1}^{k} v_\ell = A + m p$ with canonical table entries plus at most one lazy `MontMul` input in $[0, p + \varepsilon)$ ($A = S \bmod p \in [0, p)$, integer quotient $m \in \{0, \dots, c_{\max}\}$ with $c_{\max} = 6$ for $I_{p,1}, i'_{2m+1}$ and $c_{\max} = 12$ for $I_{p,2}$). Set $c_{\mathrm{hi}} = \lfloor S / 2^{256} \rfloor$ and $r_{\mathrm{lo}} = S \bmod 2^{256}$. Then the carry-fold addition $r_{\mathrm{lo}} + (c_{\mathrm{hi}} \varepsilon \bmod p)$ overflows $2^{256}$ iff $m \ge 1$ and $A \in [\varepsilon, m \varepsilon)$.

*Proof.* Write $S = m \cdot 2^{256} + (A - m \varepsilon)$. If $A \ge m \varepsilon$, then $c_{\mathrm{hi}} = m$ and $r_{\mathrm{lo}} = A - m\varepsilon$, so $r_{\mathrm{lo}} + c_{\mathrm{hi}}\varepsilon = A < p < 2^{256}$ (never overflows). If $A < m \varepsilon$, then $c_{\mathrm{hi}} = m - 1$ and $r_{\mathrm{lo}} = 2^{256} + A - m\varepsilon$, so $r_{\mathrm{lo}} + c_{\mathrm{hi}}\varepsilon = 2^{256} + A - \varepsilon$, which is $\ge 2^{256}$ iff $A \ge \varepsilon$. Since $A$ is uniform on $\mathbb{F}_p^*$ (blinded by $\lambda_u, \sigma_Q$) and $m \le c_{\max} \in \{6, 12\}$, the branch probability is at most $c_{\max} \varepsilon / (p - 1) < 2^{-28.3}$. $\square$

**Theorem 1C (Exact Sign-Paired $1/4$ Montgomery Carry Bound).** Let $R = 2^{256} = p + \varepsilon$ and $M(a, b) := (a b + m(a, b) p) / R$ where $m(a, b) := (-a b p^{-1}) \bmod R \in [0, R)$. For canonical $a, b \in \{1, \dots, p - 1\}$, put $m_1 := m(a, b)$ and $m_2 := m(p - a, b)$, and let $N(b) := |\{a \in \{1, \dots, p - 1\} : M(a, b) \ge R\}|$. Then:

1. **Exact pair sum:** Since $a b + (p - a) b = p b$, reducing modulo $R$ gives $m_1 + m_2 \equiv -p b p^{-1} \equiv -b \pmod{R}$. Because $0 \le m_1, m_2 < R$ and $1 \le b < p < R$, only two cases exist:
   - *Case 1 ($m_1 + m_2 = R - b$):* $M(a, b) + M(p - a, b) = (p b + (R - b) p) / R = p < R$, so **neither** overflows $R$ (`0` overflows).
   - *Case 2 ($m_1 + m_2 = 2 R - b$):* $M(a, b) + M(p - a, b) = (p b + (2 R - b) p) / R = 2 p < 2 R$, so **at most one** overflows $R$ (`<= 1` overflow).
2. **Exact fixed-$b$ bound:** Case 2 requires $m_1 + m_2 = 2 R - b$, hence $m_1, m_2 \in [R - b + 1, R - 1]$ (an interval of $b - 1$ integers). Write $b = 2^k b'$ with $k = v_2(b)$ and $b'$ odd. Since $m(a, b) = ((-a b' p^{-1}) \bmod 2^{256 - k}) \cdot 2^k$ is a multiple of $2^k$ and $a \mapsto (-a b' p^{-1}) \bmod 2^{256 - k}$ is injective on residues mod $2^{256 - k}$, the interval $[R - b + 1, R - 1]$ contains exactly $b' - 1$ multiples of $2^k$, each attained by at most $2^k$ values of $a \in \{1, \dots, p - 1\}$. Thus at most $2^k(b' - 1) = b - 2^{v_2(b)}$ values of $a$ fall in Case 2, forming at most $(b - 2^{v_2(b)})/2$ pairs $\{a, p - a\}$, so
   $$N(b) \;\le\; \frac{b - 2^{v_2(b)}}{2} \;\le\; \frac{b - 1}{2}.$$
3. **Pointwise sign-paired $1/4$ average:** Averaging over an independent uniform sign pair $\{b_0, p - b_0\}$ gives
   $$\frac{N(b_0) + N(p - b_0)}{2(p - 1)} \;\le\; \frac{(b_0 - 1)/2 + (p - b_0 - 1)/2}{2(p - 1)} = \frac{p - 2}{4(p - 1)} < \frac{1}{4}$$
   pointwise for **every** $b_0 \in \{1, \dots, p - 1\}$. Accounting for redundant lazy Montgomery inputs in $[p, R)$ (width $\varepsilon$) adds at most $16\varepsilon / r$, yielding $\le 1/4 + 16\varepsilon / r$ for all five independent `MontMul`s (`P_y`, `B_next`, `i'_0`, `i'_2`, `i'_4`). For the four $\sigma_Q$-paired `MontMul`s (`Q_6`, `J_3`, `J_2`, `I_{p,0}`), Cases 1 and 2 give $M(a, b) + M(p - a, b) \in \{p, 2p\} < 2 R$ deterministically for every pair, yielding $\le 1/2 + 16\varepsilon / r$. $\square$

## 4. Carry-Invariant Thickened-Box Dominating Process and Fixed-Difference Degree-4 Fiber Lemma

Because `bwd_hexad_p256` uses lazy carry reduction and randomized blinding coins $(\lambda_u, \sigma_Q, \sigma_2, r_1)$, the emitted rounded label $\hat{L}(Q)$ of a leaf $Q = X_j \pm Y$ can vary by up to the Lemma 1 error envelope as those internal coins vary. The **exact** field abscissa $x(Q)$ and **exact** torus triple $T(Q) = \lfloor 2^{192} f(x(Q)) / p \rfloor$, however, depend strictly on $(X_j, Y, M, A_{\mathrm{aff}})$ and are 100% invariant to $(\lambda_u, \sigma_Q, \sigma_2, r_1)$, batching, carries, and arrival order.

### 4.1 Guard Exclusion and Exact Bucket Determinism

Define the guard exclusion set $S_{\mathrm{guard}} \subset \mathbb{F}_p$ of residues $u = f(x)$ whose exact torus $T(u) = (T_2, T_1, T_0)$ lies within the forbidden boundary strip of any guard window:

- $T_0 \bmod 2^{20} \in [0, 10) \cup [2^{20} - 10, 2^{20})$ (`BAD0_RESIDUES = 20` forbidden residues mod $2^{20}$),
- $T_1 \bmod 2^{14} \in [0, 5) \cup [2^{14} - 5, 2^{14})$ (`BAD1_RESIDUES = 10` forbidden residues mod $2^{14}$),
- $T_2 \bmod 2^{14} \in [0, 5) \cup [2^{14} - 5, 2^{14})$ (`BAD2_RESIDUES = 10` forbidden residues mod $2^{14}$).

By Lemma 1:

1. **Zero false negatives on good points:** Whenever $f(x(Q)) \notin S_{\mathrm{guard}}$, every guard window keeps $\hat{L}_k$ strictly inside the exact cell of $T_k$ regardless of $(\lambda_u, \sigma_Q, \sigma_2, r_1)$ and carries. Consequently, the routing tuple $(d_0, d_1)$, 64-bit packed word $w_0 = [\hat{L}_{1,\mathrm{hi}}(50\text{b}) \mid \hat{L}_{2,\mathrm{hi}}(14\text{b})]$, bucket index $b = (w_0 \bmod 2^{63}) \gg 6$, and 7-bit tag $\mathrm{L0\_tag} = \hat{L}_0[26:20]$ are **100% deterministically fixed by $T(Q)$ alone**, and any true collision $x(Q_1) = x(Q_2)$ satisfies $|\hat{L}_0(Q_1) - \hat{L}_0(Q_2)| \le 20 \pmod{2^{20}}$, passing Stage-2 (`#20/#40`) with zero false negatives.
2. **2-wise Chebyshev concentration of $E_{\mathrm{bad}}(f)$:** Over the uniform affine hash $f = (M, A_{\mathrm{aff}})$, the number of curve points with $f(x(Q)) \in S_{\mathrm{guard}}$ has mean $\mu_{\mathrm{bad},f} = (r-1)|S_{\mathrm{guard}}|/p$ and pairwise variance bounded by $2 \mu_{\mathrm{bad},f}$, yielding $\Pr[|E_{\mathrm{bad}}(f)| > E_{\mathrm{bad}}^{\mathrm{ub}}] \le \delta_{\mathrm{bad},f} \le 1.5319 \times 10^{-62}$ and $\eta_{\mathrm{guard}} = E_{\mathrm{bad}}^{\mathrm{ub}} / r \le 0.001239778$.

### 4.2 Single-Side Fixed-Cell vs Two-Sided Pair-Thickened Dominating Process

By Lemma 1, every actual occupancy, probe length, candidate count, and request count is **pointwise bounded above** by the corresponding deterministic count defined strictly on exact torus triples $\{T(Q)\}$, completely independent of $(\lambda_u, \sigma_Q, \sigma_2, r_1)$ and arrival order. `ledger.py` uses three distinct thickened preimage widths matched to each event type:

1. **Single-side fixed-bucket / fixed-node widths** (when bucket $b$ or $H$-node $(d_0, d_1)$ is fixed): dilating each coordinate by $\pm 5$ (`L1, L2`) and $\pm 10$ (`L0`) gives `L2_SUB_UB = L1_SUB_UB = 2^{14} + 10`, `w_164_exp`, `w_node_exp`, and for an $L$-bucket span under `and x29, x4, #0x7fffffffffffffc0` ($w_0[63] \in \{0, 1\}$, $128 L$ values of $w_0$),
   $$V_{\mathrm{thick}}(L) = (128 L) \cdot (2^{14} + 10) \cdot (2^{14} + 10) \cdot \left(\left\lceil \frac{(2^{27} + 20) p}{2^{192}} \right\rceil + 4\right).$$
2. **Two-sided pair-thickened widths** (for independent leaf pairs $(Q_1, Q_2)$ matching on any common cell, `q_key_det`, `q_l144_det`, `q_l1_det`): summing the squared single-side cell probabilities over all cells $c$ of width $W$ with thickening $\Delta$ gives $\sum_c ((W + \Delta) / 2^{64})^2 = (W + 2\Delta + \Delta^2 / W) / 2^{64} < (W + 2\Delta + 1) / 2^{64}$, yielding `L2_PAIR_UB = L1_PAIR_UB = 2^{14} + 21`, `w_174_pair`, and `w_164_pair`. For Stage-2 `#20/#40` wrap-safe matching inside a $2^{20}$ cell $c_0$, $t_1, t_2 \in [c_0 2^{20} - 10, (c_0 + 1) 2^{20} + 10)$ with $(t_2 - t_1) \bmod 2^{20} \in [-40, +40]$ yields at most `81` values of $t_2$ for the $2^{20} - 80$ interior values of $t_1$ and at most `162` values for the `100` boundary values, averaging $< 82 / 2^{64}$ (`w_bot_g0_pair`). Inside any fixed $H$-node $h$, summing over the $2^{71}$ cells of $h$ factors directly as $\le q_{\mathrm{node,det}} \cdot q_{\mathrm{key,det}}$ with zero boundary bias.
3. **Pointwise worst-case fixed-$Q_1$ widths** (for shared-leaf / fixed-endpoint conditionals `E_cand_own`, `E_req_own`, shared-leaf and same-$Y$ second-moment terms in `E_cand_x2`/`E_req_x2`, and `delta_res_blk_coll`): a fixed leaf $Q_1$ straddling a cell boundary can land in either of 2 adjacent cells, giving `L2_2M_UB = L1_2M_UB = 2 * 2^{14} + 10` and `w_bot_g0_2m` (`161` values covering `[-40, +40]` plus both $\pm 2^{20}$ wrap strips), yielding `q_key_2m = 2 * w_cand_2m / r`.

### 4.3 Fixed-Difference-Window and Degree-4 Pole-Divisor Fiber Lemma

To bound same-$Y$ collisions between two distinct leaves $Q_1(Y) = X_{j_1} + s_1 Y$ and $Q_2(Y) = X_{j_2} + s_2 Y$ **for every fixed affine hash $(M, A_{\mathrm{aff}}) \in \mathbb{F}_p^* \times \mathbb{F}_p$**:

**Lemma 3 (Fixed-Difference-Window + Degree-4 Fiber).** Fix any $(M, A_{\mathrm{aff}}) \in \mathbb{F}_p^* \times \mathbb{F}_p$ and any two distinct same-$Y$ leaves $(X_{j_1}, s_1) \neq (X_{j_2}, s_2)$ in a cohort satisfying $E_{\mathrm{sidon}}$. Put $d(Y) := (f(x(Q_2(Y))) - f(x(Q_1(Y)))) \bmod p = M \cdot (x(Q_2(Y)) - x(Q_1(Y))) \bmod p$. Then:

1. **Exact Torus Difference Identity:** Writing $2^{192} u / p = T(u) + \theta(u)$ with $\theta(u) \in [0, 1)$ gives
   $$T(d(Y)) \equiv T(f(x(Q_2(Y)))) - T(f(x(Q_1(Y)))) + \eta \pmod{2^{192}}, \qquad \eta \in \{-1, 0\},$$
   unconditionally for both $u_2 \ge u_1$ and $u_2 < u_1$. Thus any matching condition on $(\hat{L}(Q_1), \hat{L}(Q_2))$ (`q_diff_cand` with wrap-inclusive `206` $T_0$-differences covering `[-40, +40]` and both $\pm 2^{20}$ wrap strips, `q_diff_l144`, `q_diff_l1`, or `q_diff_L_bkts_exact(L)`) forces $d(Y)$ into a **single fixed set $S_{\mathrm{diff}} \subset \mathbb{F}_p$ independent of $Y, X, M, A_{\mathrm{aff}}$**.
2. **Exact Bijection in $M$:** $d(Y) \in S_{\mathrm{diff}} \iff x(Q_2(Y)) - x(Q_1(Y)) \in M^{-1} S_{\mathrm{diff}}$, with $|M^{-1} S_{\mathrm{diff}}| = |S_{\mathrm{diff}}|$ deterministically for every $M \in \mathbb{F}_p^*$.
3. **Degree-4 Pole-Divisor Bound:** Put $P_1 := -s_1 X_{j_1}$ and $P_2 := -s_2 X_{j_2}$. Under $E_{\mathrm{sidon}}$ and odd prime order $r$ ($[2]X_j \neq O$), $P_1 \neq P_2$. On the smooth projective curve $E$, $g(Y) := x(X_{j_2} + s_2 Y) - x(X_{j_1} + s_1 Y)$ has exact pole divisor $2(P_1) + 2(P_2)$ of degree $4$, so $|\{Y \in E(\mathbb{F}_p) : g(Y) = c\}| \le 4$ for every $c \in \mathbb{F}_p$. Adding the 2 pole points gives
   $$\Pr_{Y \sim \mathrm{Unif}(E \setminus \{O\})}\big[(Q_1(Y), Q_2(Y)) \text{ match}\big] \;\le\; \frac{4 |S_{\mathrm{diff}}| + 2}{r - 1},$$
   uniformly for every fixed $(M, A_{\mathrm{aff}})$. $\square$

## 5. Survival, Flush Convolution, Capacity Caps, and Probing (`lemmas.md`)

1. **Cross-Pool and Strictly-Ordered Same-Pool Chen-Stein Stopping (`lemmas.md` Lemma L2):** `G_GRP = 93,000`, `SEGS_PER_GRP = 3,200,000`, `L_SEG = 2^24` yield $\mu_g^{\mathrm{lb}} \ge 10.531198608$ and full-run Chen-Stein no-collision tail `p_no_coll_full <= 2.6691e-05` (with extended $E_{\mathrm{sidon}}$ eliminating all rank-1 two-shared-segment pairs including repeated-index 3-term progressions $2 X_a \pm X_b \pm X_c = O$, strictly ordered same-pool indices $j_1 < j_2$, and explicit $\le 4/r^2$ full-rank bound).
2. **Exact Abel-Summation $T_1 + T_2$ Flush Convolution (`lemmas.md` Lemma L3, `L_LAG = 75`):** $\mu_{\mathrm{fl},1} \ge 9{,}026.4$, $\mu_{\mathrm{fl},2} \ge 647.7$, giving `delta_flush_1leaf <= 4.5998e-07`, `max_flush_prob_g <= 9.6844e-06`, and stopping factor `E_factor <= 0.273903970`.
3. **Lemma 4B Forward Non-Wrapping Right-Pinned Probing and Capacity Tails (`lemmas.md` Lemma L4):** Across `268` dyadic scales pinned at $b_{\mathrm{clip}} = \min(b^* + 42, 2^{57} - 1)$ with explicit boundary padding and $L \in (2^{57}, 2^{57} + 42]$ subsumption (`load_slot_asymp <= 0.406495 < 1/2`), `delta_probe_fixed <= 9.1653e-09`, `delta_cand_fixed <= 5.0818e-09`, `delta_req_fixed <= 2.1434e-08`, `delta_res_blk_coll <= 1.2421e-44`, and `delta_cap_tot <= 3.7623e-07`.
4. **Global Failure Budget and Startup Gate:** Combining Phase 0 (`4.0273e-07`), capacity tails (`3.7623e-07`), `T_rej = 16` rejection tails (`1.0482e-121`), zero-batch exclusion (`1.9090e-38`), and guard concentration (`1.5319e-62`) gives `delta_fail_det <= 7.7895e-07` and $\mathrm{lo\_run} = 1 - p_{\mathrm{no\_coll}} - \delta_{\mathrm{fail,det}} \ge 0.999972530436562$.
5. **Backlog-Aware 2-Slot Spitzer-Renewal Probing, Actual-Bucket Classwise Poissonization, and Resampling Coupling (`lemmas.md` Lemma L5):** Conditioning on startup state $(X, M, A_{\mathrm{aff}}, C_{\mathrm{blind}})$ so every leaf emits a unique non-overlapping actual bucket $b_{\mathrm{actual}}(Q)$, actual-bucket classwise Poissonization across all `N_POOLS = 1,024` independent $X$-pools (`C_SEG_POOL_GRP = 2^43 * 3.2e6`, `p_pois_under < 10^{-56}`) with Lemma-1 marginal domination and independent top-up to exact i.i.d. $\mathrm{Pois}(2 u)$ buckets, exact Spitzer-Renewal PGF ($\mathbb{E}[C_{\mathrm{probe}}] = 6 u + (1 - e^{-A(1)}) + 10 \sum p_L$), and thickened-window independent-copy resampling coupling (`delta_es_resamp <= 10^{-20}`) bound cold probing and Stage-1/Stage-2 verification at `row_home_cold <= 1.1976` instructions per $X$-incidence.

## 6. Distributed Round R1-R4 Resolution and Both-Sign Trial Scalar Extraction

When `home_block_p256` records a candidate pair $(A, B)$ in `CAND_BUF` (`128 B` slot holding two 32-byte records carrying exact 27-bit `r_src = w2[63:37]`, 39-bit `seg = w2[36:0] | (w3[1:0] << 37)`, 24-bit `u = w3[25:2]`, and 37-bit `c_src = w3[62:26]` = 127 bits of provenance), Rounds R1-R4 execute over the existing 1-packet FIFOs (`route_p256.s`) using an exact 64-byte `(a, b)` coefficient-only reply format matched byte-for-byte to `res_rx_row_p256` and `res_relay_col_p256`:

- **Round R1 (1-line, `64 B` request, `mode = 0`):** For each candidate slot `cand_idx in [0, CAND_CAP)` and endpoint `ep_bit in {0, 1}`, the home $H$-node `(r_home, c_home)` packs one 64-byte request line: words `0..3` hold the 32-byte candidate record `(w0, w1, w2, w3)`, and words `4..7` hold return/slot metadata `(r_home, c_home, cand_idx, ep_bit)`. Calling `res_tx_col_sched_p256(ctx, r_src, req_ptr, 0)` sends the line along column `c_home` to `(r_src, c_home)`, where `res_relay_col_p256(ctx, 0)` extracts `c_src` via `ubfx x20, x11, #26, #37` and calls `res_tx_row_sched_p256(ctx, c_src, sp, 0)` along row `r_src`. At source $G$-node `(r_src, c_src)`, `res_rx_row_p256(ctx, 0)` stores all 64 bytes into `REQ_BUF[req_cnt * 128]` and increments `req_cnt`, followed by `res_quiesce_axis_p256`.
- **Round R2 (Exact endpoint reconstruction and 64-byte `(a, b)` packing):** Each source $G$-node reads its `REQ_BUF` entries, unpacks `(seg, u)` from `(w2, w3)`, loads `(b_seg, c_seg, s_seg)` from its private `SEED_ARCHIVE[seg]`, reconstructs $Y_u = (b_{\mathrm{seg}} + u s_{\mathrm{seg}}) P + c_{\mathrm{seg}} Q$, and scans all $M_X = 6$ hexad points and both signs $\pm Y_u$ via shared batch inversion (`RES_BLK_STEPS = 1`, `res_1endpt_wc = 3,611,982`) to locate the unique leaf $Z = X_j + \sigma Y_u = a P + b Q$ matching `(w0, w1)` within Lemma 1's error box (uniqueness at step $u$ holds off `delta_res_blk_coll <= 1.2421e-44`), where the hexad point's known representation $(a_j, b_j)$ — canonical in $[0, r)$ and delivered by the Phase-0 protocol of `phase0.md` Section 5.8, together with the true common sum $s = (x_0 + x_1) \bmod p$ this section consumes — gives $a = a_j + \sigma(b_{\mathrm{seg}} + u s_{\mathrm{seg}}) \bmod r$ and $b = b_j + \sigma c_{\mathrm{seg}} \bmod r$. No curve coordinates $(x(Z), y(Z))$ are transmitted. Instead, the source $G$-node packs a **2-line (`128 B`) R3 reply**:
  - *Line 0 (`64 B`, routing and slot metadata):* `w0 = status_valid` (`1` if a matching leaf is found, `0` otherwise), `w1..w3 = 0`, `w4 = r_home`, `w5 = c_home` (register `x13`), `w6 = cand_idx` (register `x14`), `w7 = ep_bit` (register `x15`).
  - *Line 1 (`64 B`, exact scalar pair `(a, b)`):* bytes `[0..31]` store $a \in [0, r)$ as four little-endian 64-bit limbs, and bytes `[32..63]` store $b \in [0, r)$ as four little-endian 64-bit limbs (all-zero `(0, 0)` sentinel if `status_valid = 0`).
- **Round R3 (2-line, `128 B` reply routing, `mode = 1`):** Each source $G$-node calls `res_tx_col_sched_p256(ctx, r_home, reply_ptr, 1)` along column `c_src` to `(r_home, c_src)`, where `res_relay_col_p256(ctx, 1)` reads `c_home` from `x13` (Line 0 word 5) and forwards both 64-byte lines along row `r_home`. At home $H$-node `(r_home, c_home)`, `res_rx_row_p256(ctx, 1)` consumes Line 0 into `x8..x15`, checks `x14 < CAND_CAP`, loads Line 1 (`(a, b)`) into `x0..x7`, and writes all 64 bytes verbatim via `st64b` to `CAND_BUF + cand_idx * 128 + (ep_bit & 1) * 64` (offset `+0` for endpoint $A$, `+64` for endpoint $B$), followed by `res_quiesce_axis_p256`.
- **Round R4 (Both-sign trial extraction and exact $[x]P = Q$ verification):** For each resolved 128-byte slot in `CAND_BUF`, the home $H$-node reads `(a_A, b_A)` from bytes `[0..63]` and `(a_B, b_B)` from bytes `[64..127]`. Without requiring curve coordinates, it tests **both** candidate signs $\varepsilon \in \{+1, -1\}$: whenever $d_\varepsilon := (\varepsilon b_B - b_A) \bmod r \neq 0$, it computes
  $$x_\varepsilon \;\equiv\; (a_A - \varepsilon a_B) \cdot d_\varepsilon^{-1} \pmod{r}$$
  and directly checks $Q = [x_\varepsilon] P$ using complete RCB-2016 scalar multiplication. Both modular inversions mod $r$ and both complete-formula `[x]P = Q` verifications are billed explicitly in `ledger.py` (`res_final_verify_wc = cnt["res_net_per_cand_wc"] + 2 * (50_000 + 256 * (rcb_dbl_wc + rcb_add_wc) + 5_000) = 2,465,754`). The `50_000`-insn block per sign bounds the mod-$r$ inversion and extraction analytically: since $r$ is prime and $d_\varepsilon \in [0, r)$, the inverse $d_\varepsilon^{-1} \bmod r$ is computed by the **binary extended Euclidean algorithm on 4-limb 64-bit integers** — the same `madd`/`umulh`/`adds`/`subs` primitives as the field kernels, not the mod-$p$ Montgomery path — in at most $2 \cdot 256 = 512$ shift/subtract iterations, each $\le 40$ insns (parity/zero test, shift, conditional subtract, cofactor add/sub with occasional `madd`, compare/branch), giving $\le 20{,}480$ insns; the extraction adds $d_\varepsilon = (\varepsilon b_B - b_A) \bmod r$ ($\le 20$), one 4-limb subtract ($\le 10$), and one 256-bit integer multiply with Barrett reduction modulo the fixed order $r$ ($\le 150$), totalling $\le 20{,}660 \le 50{,}000$ per sign (a `2.4x` margin). The experiment's `pow(denom, -1, R)` check verifies this extraction algebra exactly; the instruction ceiling is analytic, not from the run. Any true collision $Z_A = \varepsilon_{\mathrm{true}} Z_B$ with $(\varepsilon_{\mathrm{true}} b_B - b_A) \not\equiv 0 \pmod{r}$ succeeds on $\varepsilon = \varepsilon_{\mathrm{true}}$ and returns the exact secret scalar $x$, while wrong signs and false-positive candidates fail $[x_\varepsilon] P = Q$ with zero false positives (exercised end-to-end through `res_tx_col_sched_p256`, `res_relay_col_p256`, and `res_rx_row_p256` on a concurrent `MeshClusterSim` in `experiment.py`). Bit-3 payload-mode barrier passes (`bar_tree_pass_p256` mode 12 row then mode 10 col, `164` instructions/pass) propagate the winning 256-bit scalar $x$ to node $(0, 0)$.

## 7. Certified Pure-`Fraction` Cost Ledger (`ledger.py`)

Every row below is parsed directly from the 7 assembled `.s` units and evaluated in exact `fractions.Fraction` arithmetic (`E_inc_open = (S_MAX / 2) * E_factor`):

| Ledger Row | Instructions per $X$-Incidence (ceil) | Share of `E_run` |
|---|---:|---:|
| `leaf_hot` (`fwd = 53.4168`, `bwd = 368.1668`, `perY = 6.0060`) | `<= 427.5896` | `93.665%` |
| `xport_hot` (`btx_512 = 770`, `r1 = 2,836`, `hb = 2,328` over 512 recs) | `<= 26.6524` | `5.839%` |
| `home_cold` (Spitzer-Renewal probe + Stage-1/2 + `CAND_BUF` writes) | `<= 1.1976` | `0.263%` |
| `zero_init` (`zero_zva_2048` across $N_H$ + $N_G$) | `<= 0.5643` | `0.124%` |
| `tbl_build` (18 all-5-window tables on $N_G = 2^{64}$ $G$-nodes, `lemmas.md` L1) | `<= 0.2630` | `0.058%` |
| `phase0` (unconditional 2-stage 3-collision hexad mining + Sidon filter) | `<= 0.1750` | `0.039%` |
| `cap_tail` (`delta_fail_det * W_opened_wc`) | `<= 0.0457` | `0.010%` |
| `sync_res` (group barriers + seed broadcast + R1-R4 resolution + extract) | `<= 0.0263` | `0.006%` |
| `grp_drain` (final partial-buffer drain) | `<= 0.0001` | `0.001%` |
| **Total Effective Work per $X$-Incidence (`E_run / E_inc_open`)** | **`<= 456.512087`** | **`100.000%`** |

Multiplying `E_run` ($\le 2^{135.665798}$ instructions, $\le 2^{125.700014}$ units) by $p_{\mathrm{gate}} \le 0.390010713424034$ and adding the 256-instruction startup gate budget yields the exact certified claim:

- **Primary Certified Bound:** `124.341598773031549` (`124341598773031549/1000000000000000`)
- **Exact `no-LS64` Sensitivity:** `124.650101789684133` (`+108.65` insts/inc)
- **Exact `256B-ZVA` Sensitivity:** `124.354026714297604` (`+3.95` insts/inc)
- **Exact `sw8-13st` Scalar-Switched-Fabric Sensitivity:** `124.645477674585452` (`+107.04` insts/inc)
