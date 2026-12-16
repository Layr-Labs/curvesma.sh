# Stage-4 Individual Logarithm Specification (`ADAPTIVE.md`)

This document specifies the clean Stage-4 individual-logarithm descent over $H_{39}$ into the
retained factor base $F_*$: exact `W5a-Easy` cyclotomic quotient uniformization, Zero-BKZ `48D L_24`
7-stage Bareiss LLL boot (`uses_bkz = false`), eager complete-ball sieving on the unified
fundamental domain $D_{\mathrm{Vor}} = V_{\mathrm{Vor}}^{\mathrm{lex}} \cap W_{60}^+$ (`m_u = 1`,
`R <= 88 <= 90`, zero subsampling), 6-line stopped-visit $q^{80}$ pathwise telescoping with the
second-moment Cauchy--Schwarz positivity inequality (`H5-PZ`), and live raw-row discrete moment
reconstruction.

---

## 1. `W5a-Easy` Cyclotomic Quotient Uniformization

Let $N = p^4 - p^2 + 1 = c_{\mathrm{hard}}\,r$ and $E = (p^6 - 1)(p^2 + 1)$, where
$\gcd(E, N) = \gcd(c_{\mathrm{hard}}, r) = 1$
(`audit_cm.py::verify_w5a_easy_and_zero_bkz_512_live`).
The map $\mathrm{Easy}(A) := A^E$ projects $\mathbb{F}_{p^{12}}^\times$ onto the cyclotomic subgroup
$C_N = G_T \times C_{c_{\mathrm{hard}}}$ of order $N$. For each root attempt $k \in \{1, \dots,
K_{\mathrm{retry}}\}$ on a target $z_{\mathrm{in}} \in G_T \setminus \{1\}$ with Stage-3 blinding
generator $\gamma \in G_T \setminus \{1\}$:

1. Draw fresh independent uniform $(s, R) \in [0, r - 1] \times \mathbb{F}_{p^{12}}^\times$ and set
   $h := z_{\mathrm{in}} \cdot \gamma^s \cdot \mathrm{Easy}(R)^r \in C_N$. Because $\gamma^s$ is
   uniform on $G_T$ and $\mathrm{Easy}(R)^r$ is independent and uniform on $C_{c_{\mathrm{hard}}}$,
   $h$ is exactly uniform on $C_N$ (if $h = 1$, resample).
2. Write $\mathbb{F}_{p^{12}} = \mathbb{F}_{p^4}[X]/(X^3 - g)$ with $q = p^2$, $\bar{t} = t^q$,
   $g = u_{\mathrm{BLS}} w_\pi \in \mathbb{F}_p^\times \subset \mathbb{F}_q^\times$, and cube root
   of unity $\omega = g^{(q-1)/3} \in \mathbb{F}_q^\times$ ($\omega^2 + \omega + 1 = 0$). Because
   $X^{q^3} = g^{(q^3-1)/3} X = X$ and $t^{q^2} = t$ for all $t \in \mathbb{F}_{p^4}$,
   $$(t + X)^{q^3 - 1} = \frac{\bar{t} + X}{t + X}, \qquad
     \mathrm{Easy}(t + X) = \frac{(\bar{t} + X)(t + \omega X)}{(t + X)(\bar{t} + \omega X)}.$$
3. Writing $h - 1 = a + b X + c X^2$ in $\mathbb{F}_{p^4}[X]/(X^3 - g)$, the denominator
   $\Delta(h) = a b - g c^2$ is nonzero everywhere on $C_N \setminus \{1\}$, recovering unique
   $t = \mathrm{inv\_easy}(h) \in \mathbb{F}_{p^4} \setminus \mathbb{F}_{p^2}$ such that
   $\mathrm{Easy}(t + X) = h$ and
   $(t + X)^{E c_{\mathrm{hard}}} = (z_{\mathrm{in}} \gamma^s)^{c_{\mathrm{hard}}}$.

---

## 2. Zero-BKZ `48D L_24` 7-Stage Bareiss LLL Boot (`uses_bkz = false`)

To lift $t \in \mathbb{F}_{p^4} \setminus \mathbb{F}_{p^2}$ without incurring $u_{\mathrm{BLS}}^4$
coefficient blowup, we restrict to the rank-48 subfield module $\mathcal{O}_{L_{24}} +
\mathcal{O}_{L_{24}} X \subset \mathcal{O}_{K_f}$, where $L_{24} = K_0[Z]/(Z^3 - Z^2 + W_1^2 Z -
W_1)$ satisfies $X^3 = W_1 Z$ (with $\mathrm{ev}_p(Z) \equiv u_{\mathrm{BLS}} \pmod p$) and
relative norm $N_{K_f/L_{24}}(N_u + X_u X) = N_u^3 + W_1 Z X_u^3$.

- **Certified Unimodular Preconditioner (`VL-022`):** Basis vectors are preconditioned by
  $U_{24} \in \mathrm{GL}_{24}(\mathbb{Z})$ ($|\det U_{24}| = 1$, scale $S = 32$). Exact Bareiss
  Sylvester positive-definiteness checks on $M_{N,32}$ and $M_{D,32}$ in
  `verify_stage4_cohorts.py::verify_vl022_zero_bkz_boot48_live` certify Weyl condition number
  $< 37.18$.
- **Exact 7-Stage Bareiss Knuth-D LLL Bound:** Reduced solely by 7-stage integer Bareiss LLL at
  thresholds $(3/8, 1/2, 5/8, 3/4, 9/10, 19/20, 99/100)$ with zero BKZ tours (`uses_bkz = false`),
  giving analytically certified cost
  $$W_{\mathrm{LLL,48}} = 48,627,882,330,707\text{ Ir} = 2^{45.4668}\text{ Ir}$$
  plus $16,777,216\text{ Ir}$ basis assembly (`blind_basis_ir`).
- **Unseen 381-Bit Norm-Window Calibration (`[2269, 2369]` bits):** Across `2048` unseen $G_T$
  benchmark targets (`vl022_boot48_s32`) and `512` fresh `W5a-Easy` quotient targets outside $G_T$
  (`w5a_easy_lll48_512`), `2048 / 2048` and `512 / 512` reduced shortest vectors land inside
  $[2269, 2369]$ bits, with `4` raw 381-bit $(s_i, R_i, b_0)$ witnesses replayed live from
  `SHAKE256` seeds in `audit_cm.py`.
- **Root Acceptance Gate (`BA = 4.0`, `p_gate_cap = 0.90`, `S_det = 80`):** Vector
  $b_0 = (N_u, X_u)$ qualifies iff $X_u \neq 0$, $\mathrm{ev}_p(N_u) = t\,\mathrm{ev}_p(X_u)$,
  bit-length of $|N_{K_f/\mathbb{Q}}(N_u + X_u X)|$ lies in $[2269, 2369]$, all prime factors above
  $L_X = 70.0$ bits pass the 5-gate ECM smoothness cascade ($\le n_1 = 210.0$ bits, at most one
  factor in $(n_A, n_1] = (180.0, 210.0]$, at most $k_A = 20$ factors in $(70.0, 180.0]$, mesh
  $224$), all factors $\le 70.0$ bits lie in retained $F_*$, and total deterministic subtree slot
  budget is $\le S_{\det} = 80$.

---

## 3. Eager Complete-Ball Sieving on Unified $D_{\mathrm{Vor}}$ (`R <= 88 <= 90`)

### 3.1 Unified Fundamental Domain (`m_u = 1`, `120 / 120` Bareiss PD) & 16D Node LLL

To quotient out $\mathcal{O}_{K_0}^\times = \mu_6 \times \langle \mathrm{FU}_{H_{39}} \rangle$
uniquely (`m_u_exact = 1`), sieving restricts to $D_{\mathrm{Vor}} = V_{\mathrm{Vor}}^{\mathrm{lex}}
\cap W_{60}^+$, where $V_{\mathrm{Vor}}^{\mathrm{lex}}$ is the 10-cut logarithmic Voronoi cell
($32$ extreme rays, $0$ completeness violations, regulator $1.1009585$) and $W_{60}^+$ is the
$60^\circ$ complex sector modulo $\mu_6$ (`175` orbits + `6` boundary witnesses verified at up to
640-digit adaptive precision). Across `12` witness 16D lattices ($12 \times 10 = 120$ cuts), exact
5x5 integer Bareiss Sylvester pivots certify `120 / 120` positive-definite interior cuts, and
`5,394,304` lattice vectors exhibit $0$ false negatives with fundamental-domain occupancy below
$\phi_{\mathrm{vor}} = 0.240$ (`tile_test = 0.15 Ir/cell`, $\sum w_{24,\mathrm{vor}} \ge 0.0582$).

At every special-$q$ ideal in the 140 interior bins ($[70.0, 245.0]$ bits in $2.5$-bit steps on
sides $f$ and $g$), basis construction (`pair_setup_ir = 1,256,869,788 Ir = 2^30.2272 Ir`) and
5-stage integer Bareiss LLL on the unimodularly preconditioned metric `G8_T2_S32` ($\det U_{L,T2} =
+1$, $\lambda_{\min}(32 G_L) \ge 42.75$) execute in
$$W_{\mathrm{LLL,16}} = 11,581,029,192\text{ Ir} = 2^{33.4311}\text{ Ir}.$$

### 3.2 Complete-Ball Traversal (`eager_complete_ball = true`, Zero Subsampling)

Every reached node traverses $D_Q(R) \cap D_{\mathrm{Vor}}$ **completely** with zero stream
subsampling and zero bucket-quota truncation:

- **Radii & 0-FN PT-3D Calibration:** Across all 140 bins, radii satisfy $16 \le R \le 88 \le 90$.
  Live verification against `pt3d_descbk_calib` (`64` 16D special-$q$ lattices, `4072` brute-force
  hits, `0` false negatives) confirms measured `PT-3D` cell cost stays $< 0.85$ of the analytic
  envelope, while charging `c_env = 2.00` (`leaf_ir = 6.35`, `scan_cell = 0.18164`, `bound_cell =
  8.0`, `zero_cell = 0.05`).
- **Strict Monotonicity & High Mean Yield:** Every child factor satisfies $n_A, n_v < b_0$ (strict
  bit-length descent), 24-subbin retained-$F_*$ analytic mean yield satisfies
  $\Lambda_{\min,24} = 300.29 \ge 300.0$ (`min_mu_ray_strict6 = 179.56 >= 100.0`), and 50-digit
  `Decimal` Band-1 bucket memory is at most
  $$9,004,224,041,667,735,112\text{ B} = 2^{62.9641}\text{ B} < 2^{63}\text{ B}.$$
- **Eager Suyama-12 Cofactorization:** All post-sieve norm survivors (`SLACK = 96.0`) undergo trial
  division and `mont5 = 262.0 Ir` Suyama-12 ECM (`ecm_succ = 0.99999999`, per-visit missed-smooth
  rate $\epsilon_{\mathrm{ecm}} \le$ `1.54e-06` $\le$ `1.6e-06`). The node selects
  the first verified usable relation (`K = 1`), aborting the root attempt immediately if none
  exists.

---

## 4. 6-Line Stopped-Visit $q^{80}$ Telescoping & `H5-PZ` Renewal

Fix the deterministic retained factor base $F_*$ passing the Pre-Stage-4 Validation Gate and a
target $z_{\mathrm{in}}$. Order the special-$q$ visits of a qualifying root attempt
deterministically as $s = 1, \dots, \tau(\omega) \le S_{\det} = 80$. Let $A_s =
\mathbf{1}\{\text{visit } s \text{
finds } 0 \text{ verified usable relations}\}$, and let $T = \min\{s \le \tau : A_s = 1\}$ if the
tree fails (with $T = \tau$ if all $\tau$ visits succeed). For any $q \in (0, 1)$, since
$0 < q^{80 - \tau} \le 1$, exact pathwise telescoping gives
$$q^{80} + \sum_{s=1}^T q^{80 - s}\bigl((1 - q) - A_s\bigr)
  = \begin{cases}
      0 = \mathbf{1}_{\{\text{tree succeeds}\}} & \text{if the tree fails at visit } T, \\
      q^{80 - \tau} \le 1 = \mathbf{1}_{\{\text{tree succeeds}\}} & \text{if the tree succeeds.}
    \end{cases}$$
Hence $\mathbf{1}_{\{\text{tree succeeds}\}} \ge q^{80} + \sum_{s=1}^T q^{80 - s}((1 - q) - A_s)$
holds pointwise on every sample path. Taking expectation over the attempt coin $\omega$ conditional
on $F_*$ and defining the stopped-visit weighted measure $dP_w(\omega, s) \propto
\mathbf{1}_{T(\omega) \ge s}\,q^{80-s}\,dP(\omega \mid F_*)$, any bound $P_w(A_s = 1) \le 1 - q$
immediately implies
$$\Pr(\text{tree succeeds} \mid F_*) \ge q^{80}.$$

Under Layer-III premise `H5-PZ` on normalized post-2-core-$F_*$ usable count $Z = G(Q; F_*) /
\Lambda_{\mathrm{an}}(Q)$ with conservative billed parameters $m_0 = 0.5500$, $\tilde{c} = 0.0300$,
$H_{\mathrm{shot}} = 1.2000$, and $\Lambda_{\min,24} = 300.29$:

1. $\mathrm{shot\_ub} = \lceil H_{\mathrm{shot}} / (m_0 \Lambda_{\min,24}) \rceil_{10^{-9}} =
   0.007265704$ and $\kappa_{\mathrm{ub}} = \tilde{c} + \mathrm{shot\_ub} = 0.037265704$.
2. By the second-moment Cauchy--Schwarz positivity inequality $\Pr(G = 0) \le \operatorname{Var}(Z)
   / (\mathbb{E}[Z]^2 + \operatorname{Var}(Z)) = \kappa / (1 + \kappa)$,
   $$p_{\mathrm{pz,ub}} = \left\lceil \frac{\kappa_{\mathrm{ub}}}{1 + \kappa_{\mathrm{ub}}}
     \right\rceil_{10^{-9}} = 0.035926865, \qquad
     p_{\mathrm{slot,ub}} = p_{\mathrm{pz,ub}} + 0.0000016 = 0.035928465.$$
3. Hence $q_{\mathrm{lb}} = 1 - p_{\mathrm{slot,ub}} = 0.964071535$ and per-attempt tree completion
   satisfies $a_{\min} = \lfloor q_{\mathrm{lb}}^{80} \rfloor_{10^{-6}} = 0.053547$.
4. Across $K_{\mathrm{retry}} = 68$ IID fresh-$(s, R)$ renewals per target (stopping on first
   success), per-target success is $s_K \ge 1 - (1 - a_{\min})^{68} \ge 0.97630069$, joint
   two-target success is $s_{K,2} \ge 2 s_K - 1 \ge 0.95260139 > 0.95 = p_{\mathrm{floor}}$, and
   expected attempts per target is $\mathbb{E}[\mathrm{runs}] \le s_K / a_{\min} \le 18.232594$.

---

## 5. Scoped Raw-Row Empirical Calibration & Estimand Separation

All discrete count cohorts in `empirical_tables.b85` store raw per-visit/per-orbit integer rows
`(tau, G, Lam_an_x100)` rather than pre-aggregated summary floats; `verify_stage4_cohorts.py`
recomputes all $q^{80-s}$-weighted and unweighted moments and checks the exact `Fraction` pathwise
telescoping identity (residual `== 0` on all `204` trees) live in Docker:

| Dataset in `empirical_tables.b85` | Size | Estimand Scope | Live Check vs. Billed `(0.5500, 0.0300)` |
|---|---:|---|---|
| `cohort_a_bfs204` | `204` BFS trees (`485` visits, `4` witnesses) | Discrete post-2-core-$F_*$ $G$ on strictly decreasing `deg-(72,24)` trees (`child < q`) | Exact telescoping residual $0$; $q^{80-s}$-weighted $\mathbb{E}_w[G/\Lambda] > 0.5500$, $\tilde{c}_w < 0.0300$ |
| `cohort_b_hm400` | `400` `deg-(72,24)` orbits (`4` arms) | Unsaturated high-mean post-2-core-$F_*$ discrete $G$ (`F1..F4`, reached `d1` & control) | Every pooled and reached arm satisfies $\mathbb{E}[G/\Lambda] > 0.5500$, $\tilde{c} < 0.0300$ |
| `cohort_c_hm95` | `40` `deg-(72,24)` orbits | Higher-mean post-2-core-$F_*$ discrete $G$ scaling check | Every `F1..F4` slice satisfies $\mathbb{E}[G/\Lambda] > 0.5500$, $\tilde{c} < 0.0300$ |
| `geom_381b_dvor_exp4` | `204` 381-bit $u_{\mathrm{BLS}}$ ideals (`4` $|\det|=q$ witnesses) | **`1st_moment_between_lattice_geometry_only`** (reached vs. general 381-bit ideal geometry) | Confirms 381-bit 1st-moment alignment; **never** cited for discrete count 2nd moments |

Across all 35 discrete count slices in Cohorts A, B, and C, the worst two-sided $95\%$ bootstrap
confidence limits are $(m_{0,\mathrm{LCB}}, \tilde{c}_{\mathrm{UCB}}) = (0.6661, 0.01942)$ and the
central empirical point estimate is $(0.7600, 0.0020)$. Because primary `Claim 0` bakes conservative
cushions $(0.5500, 0.0300)$ strictly outside every cohort's $95\%$ confidence interval, both
empirical and $95\%$-CI rows in `part="sensitivity"` evaluate strictly lower than `Claim 0`.
