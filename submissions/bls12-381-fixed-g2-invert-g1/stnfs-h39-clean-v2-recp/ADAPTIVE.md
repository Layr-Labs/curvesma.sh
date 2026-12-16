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
- **Root Acceptance Gate & 2-Pillar `H-EB1` Smoothness Calibration (`BA = 4.0`, `p_gate_cap = 0.90`,
  `S_det = 80`):** Vector $b_0 = (N_u, X_u)$ qualifies iff $X_u \neq 0$,
  $\mathrm{ev}_p(N_u) = t\,\mathrm{ev}_p(X_u)$, $|N_{K_f/\mathbb{Q}}(N_u + X_u X)|$ lies in
  $[2269, 2369]$ bits, all prime factors above $L_X = 70.0$ bits pass the 5-gate ECM cascade
  ($\le n_1 = 210.0$ bits, $\le 1$ factor in $(180.0, 210.0]$, $\le k_A = 20$ factors in
  $(70.0, 180.0]$, mesh $224$) with deterministic subtree slot sum $\le S_{\det} = 80$, and all
  factors $\le 70.0$ bits lie in retained $F_*$. Under `H-EB1`, `verify_stage4.py` charges
  $$p_{\mathrm{lat}} = \frac{e_{\mathrm{lo}}}{\mathrm{BA}} \cdot \min(0.90, p_{\mathrm{gate,lb}})
    \cdot 0.95 \cdot \mathrm{CF} \cdot \mathrm{det\_b}$$
  (`BA = 4.0`, `CF = 0.89898`, `det_b = 0.99831`). Beyond the `2048 / 2048` + `512 / 512` norm
  window counts, `h39_boot48_matched_gate_cal` (`verify_vl022_zero_bkz_boot48_live`) directly tests
  post-LLL algebraic smoothness on both pillars:
  1. *381-bit `48D L_24` Murphy-$\alpha$ (`pillar1_prod381`):* Across `260` production 381-bit
     `48D L_24` post-LLL $b_0$ norms vs. `1040` size-matched random controls, algebraic norms have
     **higher** smooth-prime yield at every cutoff $2^{10}..2^{18}$
     ($\alpha_{\mathrm{boot48,emp}}(2^{16}) = -2.4486 \pm 0.7772\text{ bits} < 0$, vs. neutral
     $\alpha = 0$ billed in $e_{\mathrm{lo}}$).
  2. *Direct post-LLL multi-gate + retained-FB smoothness
     (`pillar2_toy_matched_gate_post_selection`):*
     Across `14,596` post-LLL `48D` $b_0$ norms over `3` prime fields and `13` multi-gate +
     retained-$F_*$ regimes ($\ge 2$ expected hits), `289` post-LLL $b_0$ vectors pass the full
     multi-gate + retained-FB event vs. `353.42` predicted by the exact thinned Dickman--Volterra
     model (`pooled obs / model = 0.8177`, worst regime `0.4608 > 0.2500 = 1 / BA`, minimum
     post-selection ratio vs. matched random integers `0.6897`).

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
  $$9,004,224,041,667,735,112\text{ B} = 2^{62.9654}\text{ B} < 2^{63}\text{ B}.$$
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

## 5. Law-of-Total-Variance Production Transfer & Live 1,000-Rep Bootstrap

### 5.1 Variance Decomposition, Unbiased `H_sub = 1.00`, and 381-Bit Transfer

Conditioning on the reached special-$q$ lattice $Q$ over the complete fundamental-domain ball
$\mathcal{B}(Q) = D_Q(R) \cap D_{\mathrm{Vor}}$ (`m_u_exact = 1`, zero subsampling), write
$G(Q; F_*) = \sum_{x \in \mathcal{B}(Q)} I_x$ and $Z = G(Q; F_*) / \Lambda_{\mathrm{an}}(Q)$. The
Law of Total Variance decomposes $\mathrm{CV}_w^2(Z) = \operatorname{Var}_w(Z) / \mathbb{E}_w[Z]^2$
into three exact pieces:
$$\mathrm{CV}_w^2(Z)
  = \underbrace{\frac{\operatorname{Var}_w(\mathbb{E}[Z \mid Q])}{\mathbb{E}_w[Z]^2}}_{\tilde{c}_{\mathrm{between}}}
  + \underbrace{\frac{\mathbb{E}_w\!\bigl[\sum_{x \neq y \in \mathcal{B}(Q)} \operatorname{Cov}(I_x, I_y \mid Q) / \Lambda_{\mathrm{an}}(Q)^2\bigr]}{\mathbb{E}_w[Z]^2}}_{\tilde{c}_{\mathrm{pair}}}
  + \underbrace{\frac{\mathbb{E}_w\!\bigl[\sum_{x \in \mathcal{B}(Q)} p_x(1 - p_x) / \Lambda_{\mathrm{an}}(Q)^2\bigr]}{\mathbb{E}_w[Z]^2}}_{\le\, H_{\mathrm{shot}} / (m_0 \Lambda_{\min,24})}.$$

1. **Unbiased cohort subtraction (`H_sub = 1.00`) vs. forward billing (`H_shot = 1.2000`):** Because
   $\mathbb{E}[G(G - 1) \mid Q] = \operatorname{Var}(G \mid Q) + \mathbb{E}[G \mid Q]^2 -
   \mathbb{E}[G \mid Q]$, subtracting `1.00 * E_w[G / Lam^2] / E_w[Z]^2` (never `1.20`) is the
   exact unbiased second-factorial-moment estimator of $\tilde{c}_{\mathrm{between}} +
   \tilde{c}_{\mathrm{pair}} - \mathbb{E}_w[\sum_x p_x^2 / \Lambda^2]/\mathbb{E}_w[Z]^2$
   (`verify_stage4_cohorts.py`, `H_sub = 1.0`). Conversely, in the forward production bound (`§4`),
   pure Bernoulli shot noise satisfies $\sum_x p_x(1 - p_x) \le \mathbb{E}[G \mid Q]$ (`H <= 1.0`),
   and charging $H_{\mathrm{shot}} = 1.2000$ adds $+20\%$ extra shot-noise cushion (supported by
   `deg72_3rung_fano_scaling`, where within-lattice Fano dispersion contracts monotonically with
   norm scale: `1.0023 -> 0.9874 -> 0.7637 < 1.2000`).
2. **381-bit production transfer (`h39_prod_variance_transfer`):** Because 381-bit $(80.25,
   79.75)$-smooth descent visits have mean $\Lambda \ge 300.29$ over astronomically large norm space,
   direct 381-bit smooth-count enumeration is infeasible; `H5-PZ` therefore transfers $(\tilde{c}
   \le 0.0300, m_0 \ge 0.5500)$ by combining four high-$\Lambda$ discrete `deg-(72, 24)` cohorts
   with direct 381-bit $u_{\mathrm{BLS}}$ measurements of $\tilde{c}_{\mathrm{between}}$ and
   $\tilde{c}_{\mathrm{pair}}$:
   - *Within-lattice pairwise GCD independence on 381-bit $u_{\mathrm{BLS}}$:* Across `128` 381-bit
     16D special-$q$ lattices (`4,096` vector pairs, `c_loc_prod_bridge`), local prime-divisibility
     covariance is slightly **negative** (`pop_weighted_c_loc = -0.00025275 < 0` on $N_f$,
     `-0.00020008 < 0` on $N_g$); distinct rays share $0 / 1024$ (`ctrl`) and $0 / 48$ (`d1_real_6`)
     nontrivial GCDs, and live Docker replay checks `56` distinct-ray 381-bit pairs (`0` shared
     primes $> 4093$).
   - *Between-lattice variance on 381-bit $u_{\mathrm{BLS}}$:* Across `1,024` 381-bit control ideals
     (`between_summary_pooled`), `0` collapse and debiased between-lattice $\mathrm{CV}^2$ is
     `2.8e-5 << 0.0300`; across `512` 381-bit lattices against the real degree-1 factor base up to
     $p \le 16384$ (`v17_detcap_box_calib`), `c_tilde_fb_95ub = 0.001363 <= 0.01`.

### 5.2 Live Primitive Reconstruction & 1,000-Rep Two-Sided 95% Bootstrap

Every discrete cohort in `empirical_tables.b85` stores raw integer counts, and
`verify_stage4_cohorts.py::verify_raw_cohorts_and_geom_live` reconstructs primitive Buchstab
$\Lambda_{\mathrm{ret}}$, exact `Fraction` pathwise $q^{80}$ telescoping, unbiased `H_sub = 1.00`
point estimates, and deterministic `1,000`-replicate two-sided $[2.5\%, 97.5\%]$ bootstrap
confidence limits **live in Docker**, feeding those live limits directly into `audit_cm.py`:

| Dataset in `empirical_tables.b85` | Size & Regime | Live `H_sub = 1.00` Point & 2-Sided 95% Bootstrap CI |
|---|---|---|
| `cohort_a_bfs48_highlam` | `48` FIFO BFS trees (`59` visits, $B_F = 2^{24}$, $\Lambda_{\mathrm{ret}} \in [59.43, 77.29]$, `0` empty, `4` Brent-factored witnesses `2f+2g`) | Residual $0$ on all `48` trees; point `(0.6537, -0.00483)`, 95% CI $m_0 \in [0.6298, 0.6753]$, $\tilde{c} \in [-0.00965, 0.00040]$ |
| `cohort_b_hm400` | `400` `deg-(72, 24)` orbits (`f_ctrl`, `f_d1`, `g_ctrl`, `g_d1`; `F1..F4` post-2-core-$F_*$) | `pooled_400` (`F4`): point `(0.7639, 0.00218)`, 95% LCB/UCB `(0.7397, 0.01867)`; `reached_d1_200`: `(0.7259, 0.02127)` |
| `cohort_c_hm95` | `40` high-mean `deg-(72, 24)` orbits (`F1..F4` post-2-core-$F_*$, $\bar{G} \approx 80$) | `pooled_40` (`F4`): point `(0.8468, -0.00092)`, 95% LCB/UCB `(0.8152, 0.00739)` |
| `cohort_d_ext20` | `20` adversarial top-2% orthogonality-defect (`522.5..1019.3`) `deg-(72, 24)` orbits | `pooled_20` (`F4`): point `(0.8156, -0.00372)`, 95% LCB/UCB `(0.7738, 0.00132)` |
| `geom_381b_dvor_exp4` | `204` 381-bit $u_{\mathrm{BLS}}$ ideals (`4` $|\det| = q$ LLL witnesses) | **`1st_moment_between_lattice_geometry_only`** (`reach/gen = 0.9680, 0.9304`); never cited for 2nd moments |

*Scope note on `cohort_b_hm400` single-arm `g` slices:* All `200` $g$-orbits (`g_ctrl` and `g_d1`,
low toy mean $\bar{G} \approx 5.8$ vs. production $\Lambda \ge 300.29$) are included in every
`B_hm400_pooled_*` ($n = 400$) and `B_hm400_d1_*` ($n = 200$) bootstrap slice above, and their
standalone `H_sub = 1.00` point estimates (`g_ctrl`: `(0.7460, 0.00919)`, `g_d1`: `(0.7242,
-0.00502)`) are verified live inside `(0.5500, 0.0300)`; standalone $n = 100, \bar{G} = 5.8$ arms
have pure-Poisson finite-sample SE $\sqrt{2/99}/\bar{G} \approx 0.0245$ and are therefore pooled
with $f$ ($n = 200, 400$) for 95% CI width $< 0.03$. Across all `25` bootstrapped slices of Cohorts
A--D, the live worst empirical point is `(0.6537, 0.00238)` and the live worst two-sided 95%
bootstrap bound is `(0.6298, 0.02260)`, both strictly inside primary `Claim 0` `(0.5500, 0.0300)`.
