# Stage-4 Individual Logarithm Specification (`ADAPTIVE.md`)

This document specifies Stage-4 descent over $H_{39}$ into retained factor base $F_*$: `W5a-Easy`
quotient uniformization, Zero-BKZ `48D L_24` 7-stage Bareiss LLL (`uses_bkz = false`), eager
complete-ball sieving on unified $D_{\mathrm{Vor}} = V_{\mathrm{Vor}}^{\mathrm{lex}} \cap W_{60}^+$
(`m_u = 1`, $R \le 88 \le 90$), 6-line stopped-visit $q^{80}$ telescoping (`H5-PZ`), and
quantitative conditional-thinning & resultant prime-exclusivity transfer to 381-bit scale.

---

## 1. `W5a-Easy` Cyclotomic Quotient Uniformization

Let $N = p^4 - p^2 + 1 = c_{\mathrm{hard}} r$ and $E = (p^6 - 1)(p^2 + 1)$ with $\gcd(E, N) =
\gcd(c_{\mathrm{hard}}, r) = 1$, so $\mathrm{Easy}(A) := A^E$ maps $\mathbb{F}_{p^{12}}^\times \to
C_N = G_T \times C_{c_{\mathrm{hard}}}$. On attempt $k \in \{1,\dots,K_{\mathrm{retry}}\}$ for
$z_{\mathrm{in}} \in G_T\setminus\{1\}$ with blinding $\gamma \in G_T\setminus\{1\}$, fresh uniform
$(s, R) \in [0, r-1]\times\mathbb{F}_{p^{12}}^\times$ gives uniform $h = z_{\mathrm{in}}\gamma^s
\mathrm{Easy}(R)^r \in C_N\setminus\{1\}$. In $\mathbb{F}_{p^{12}} = \mathbb{F}_{p^4}[X]/(X^3 - g)$
($q = p^2$, $\bar{t} = t^q$, $g = u_{\mathrm{BLS}} w_\pi$, $\omega = g^{(q-1)/3}$),
$$(t + X)^{q^3 - 1} = \frac{\bar{t} + X}{t + X}, \qquad
  \mathrm{Easy}(t + X) = \frac{(\bar{t} + X)(t + \omega X)}{(t + X)(\bar{t} + \omega X)}.$$
For $h - 1 = a + bX + cX^2$, $\Delta(h) = ab - gc^2 \neq 0$ across $C_N\setminus\{1\}$, uniquely
yielding $t = \mathrm{inv\_easy}(h) \in \mathbb{F}_{p^4}\setminus\mathbb{F}_{p^2}$ with
$(t + X)^{E c_{\mathrm{hard}}} = (z_{\mathrm{in}}\gamma^s)^{c_{\mathrm{hard}}}$.

---

## 2. Zero-BKZ `48D L_24` 7-Stage Bareiss LLL Boot (`uses_bkz = false`)

Lifting $t$ in $\mathcal{O}_{L_{24}} + \mathcal{O}_{L_{24}}X \subset \mathcal{O}_{K_f}$ ($L_{24} =
K_0[Z]/(Z^3 - Z^2 + W_1^2 Z - W_1)$, $X^3 = W_1 Z$, $N_{K_f/L_{24}}(N_u + X_u X) = N_u^3 + W_1 Z
X_u^3$) avoids $u_{\mathrm{BLS}}^4$ blowup:

- **Preconditioner & LLL (`VL-022`):** Unimodular $U_{24} \in \mathrm{GL}_{24}(\mathbb{Z})$ ($|\det
  U_{24}| = 1$, scale $32$, Bareiss Sylvester Weyl $\kappa < 37.18$) reduced by 7-stage Bareiss LLL
  at $(3/8, 1/2, 5/8, 3/4, 9/10, 19/20, 99/100)$ (`uses_bkz = false`) costs $W_{\mathrm{LLL,48}} =
  48,627,882,330,707\text{ Ir} = 2^{45.4668}\text{ Ir}$ (`+ 16,777,216 Ir` setup).
- **Norm window & 2-pillar `H-EB1` (`BA = 4.0`, `S_det = 80`):** `2048 / 2048` $G_T$ and `512 / 512`
  `W5a-Easy` targets land in $[2269, 2369]$ bits (`4` 381-bit SHAKE256 witnesses replayed live;
  `CP95 LB = 0.994166`, KS $p = 0.85418$). Root gate checks 5-gate ECM ($L_X = 70.0$, $n_1 = 210.0$,
  $k_A = 20$, mesh $224$), slots $\le 80$, and factors $\le 70.0\text{b}$ in $F_*$, charging
  $p_{\mathrm{lat}} = (e_{\mathrm{lo}}/4.0)\min(0.90, p_{\mathrm{gate,lb}})\cdot 0.95\cdot\mathrm{CF}
  \cdot\mathrm{det\_b}$ (`CF = 0.89898`, `det_b = 0.99831`). Direct calibration verifies: (1) on
  `260` 381b `48D L_24` norms vs. `1040` controls, $\alpha_{\mathrm{boot48,emp}}(2^{16}) = -2.4486
  \pm 0.7772\text{b} < 0$; (2) across `14,596` post-LLL `48D` norms over `13` multi-gate +
  retained-$F_*$ regimes, `289` pass vs. `353.42` model (`obs / model = 0.8177`, min `0.4608 >
  0.2500 = 1/BA`, min `b0 / ctrl = 0.6897`).

---

## 3. Eager Complete-Ball Sieving on Unified $D_{\mathrm{Vor}}$ (`R <= 88 <= 90`)

Sieving quotients $\mathcal{O}_{K_0}^\times = \mu_6\times\langle\mathrm{FU}_{H_{39}}\rangle$
uniquely (`m_u_exact = 1`) on $D_{\mathrm{Vor}} = V_{\mathrm{Vor}}^{\mathrm{lex}} \cap W_{60}^+$
($32$ rays, regulator $1.1009585$, `175` orbits + `6` boundary pairs at up to 640d precision,
`120 / 120` 5x5 Bareiss PD cuts across `12` lattices, `0` FN over `5,394,304` vectors,
$\phi_{\mathrm{vor}} = 0.240$, `tile_test = 0.15 Ir`, $\sum w_{24,\mathrm{vor}} \ge 0.0582$). Across
140 interior bins ($[70.0, 245.0]$ bits), `G8_T2_S32` setup + 5-stage 16D Bareiss LLL cost
$1,256,869,788\text{ Ir}$ and $11,581,029,192\text{ Ir}$. Every node traverses $D_Q(R)\cap
D_{\mathrm{Vor}}$ completely (`eager_complete_ball = true`, zero subsampling, $16 \le R \le 88 \le
90$, `64`-lattice `4072`-hit `0`-FN `PT-3D` ratio `0.846 < 0.85` vs. `c_env = 2.00`, strict bit
descent $n_A, n_v < b_0$, $\Lambda_{\min,24} = 300.29$, `min_mu_ray_strict6 = 179.56`, Band-1 RAM
$9,004,224,041,667,735,112\text{ B} = 2^{62.9654}\text{ B} < 2^{63}\text{ B}$, Suyama-12 `mont5 =
262 Ir` miss $\le 0.0000016$, taking first verified relation `K = 1`).

---

## 4. 6-Line Stopped-Visit $q^{80}$ Telescoping & `H5-PZ` Renewal

Order visits of a qualifying attempt on fixed $F_*$ as $s = 1,\dots,\tau \le 80$, set $A_s =
\mathbf{1}\{G_s = 0\}$, and $T = \min\{s \le \tau : A_s = 1\}$ (or $\tau$ if all succeed). For $q
\in (0, 1)$, $0 < q^{80-\tau} \le 1$ gives pointwise on every sample path:
$$q^{80} + \sum_{s=1}^T q^{80-s}\bigl((1 - q) - A_s\bigr)
  = \mathbf{1}_{\{\text{ok}\}}\cdot q^{80-\tau} \le \mathbf{1}_{\{\text{ok}\}}.$$
Under stopped-visit measure $d\nu_{\mathrm{stop}}(\omega, s) \propto \mathbf{1}_{T(\omega)\ge s}
q^{80-s} dP(\omega\mid F_*)$, $\nu_{\mathrm{stop}}(A_s = 1) \le 1 - q \implies \Pr(\text{tree ok}
\mid F_*) \ge q^{80}$. With $(m_0 = 0.5500, \tilde{c} = 0.0300, H_{\mathrm{shot}} = 1.2000,
\Lambda_{\min,24} = 300.29)$ on $Z = G(Q; F_*)/\Lambda_{\mathrm{an}}(Q)$: $\mathrm{shot\_ub} =
0.007265704$, $\kappa_{\mathrm{ub}} = 0.037265704$, $p_{\mathrm{pz,ub}} = 0.035926865$,
$p_{\mathrm{slot,ub}} = 0.035928465$, $q_{\mathrm{lb}} = 0.964071535$, and $a_{\min} = 0.053547$.
Over $K_{\mathrm{retry}} = 68$ IID renewals/target, $s_K \ge 0.97630069$, $s_{K,2} \ge 0.95260139 >
0.95$, and $\mathbb{E}[\mathrm{runs}] \le 18.232594$.

---

## 5. Quantitative Conditional-Thinning & Resultant Prime-Exclusivity Transfer

Factor each $x \in \mathcal{B}(Q) = D_Q(R)\cap D_{\mathrm{Vor}}$ (`m_u_exact = 1`) as $I_x(F_*) =
S_x(F_*^{\le 16384})\,L_x(F_*^{> 16384})$, separating the small-prime sieve survivor $S_x$ (measured
directly on 381-bit $u_{\mathrm{BLS}}$ lattices) from joint large-prime cofactor + 2-core-$F_*$
retention $L_x$. Unbiased `H_sub = 1.00` subtraction (`verify_stage4_cohorts.py`; forward billing
charges $H_{\mathrm{shot}} = 1.2000$ vs. contracting Fano `1.0023 -> 0.9874 -> 0.7637`) gives
$$\tilde{c}_{\mathrm{joint}}(F_*;\,\nu_{\mathrm{stop}})
  = \tilde{c}_{\mathrm{surv,\le 16384}}(\nu_{\mathrm{stop}})
  + \Delta\tilde{c}_{L\mid S}(\nu_{\mathrm{stop}}), \qquad
  m_{\mathrm{stop}}(F_*) = \gamma_{\mathrm{reach,geom}}\cdot\eta_{\mathrm{Buch\to disc}}(F_*).$$

1. **Direct 381-bit small-prime & between-lattice bounds:** On `512` 381b $u_{\mathrm{BLS}}$
   lattices up to $p \le 16384$ (`v17_detcap_box_calib`), `c_tilde_fb_95ub = 0.001363`; across
   `1,024` 381b ideals (`between_summary_pooled`), `0` collapse and debiased between-lattice
   $\mathrm{CV}^2$ is `0.000028`; across `204` 381b ideals (`geom_381b_dvor_exp4`, scoped strictly
   to `1st_moment_between_lattice_geometry_only`), $\gamma_{\mathrm{reach,geom}} = \min(0.96796,
   0.93035) = 0.93035$.
2. **Resultant prime-exclusivity for $p > 16384$:** Distinct $x \neq y \in D_{\mathrm{Vor}}$ (`m_u =
   1`) satisfy $\delta_{xy} = a_x b_y - a_y b_x \neq 0$; any common prime ideal divides
   $|N_{K_0/\mathbb{Q}}(\delta_{xy})| < 2^{512}$, leaving $< 37$ prime divisors $> 16384$ out of
   $U_p = 2^{71.669597}$ orbits (`0 / 1024` `ctrl`, `0 / 48` `d1_real_6`, and `0 / 56` live 381b
   pairs share any prime $> 4093$; 381b `c_loc = -0.00025275, -0.00020008 < 0`).
3. **Paired $\Delta\tilde{c}_{L\mid S}$ bootstrap, split-ball check & 5-rung WLS:** Across `440`
   $\deg\text{-(72, 24)}$ balls, paired `1,000`-rep $\Delta\tilde{c}_{L\mid S}$ is negative on all 5
   slices (`hm400_all_400 = -0.00881` $[-0.02382, 0.00788]$, `hm400_d1_200 = -0.01218` $[-0.03383,
   0.01080]$, `hm400_f_200 = -0.00559` $[-0.01488, 0.00428]$, `hm95_f_40 = -0.00571` $[-0.01260,
   0.00303]$, `hm95_f_d1_20 = -0.01416` $[-0.01798, -0.01013]$; max 95% UCB `+0.01080`). On `hm95`,
   4-quadrant split-ball counts (`2,716` rels, $\mathrm{df} = 120$) give $\chi^2/120 = 0.9762$.
   Across `511` $\deg\text{-(72, 24)}$ visits over 5 $\bar{\Lambda}$ rungs (up to `112.96`), WLS
   slope is `-0.0000522` $\le 0$, yielding transferred 381-bit bounds strictly inside `(0.5500,
   0.0300)`:
   $$\tilde{c}_{381,\mathrm{95UCB}} = 0.001363 + 0.000028 + 0.01080 = 0.012191 < 0.0300, \quad
     m_{0,381,\mathrm{95LCB}} = 0.93035 \times 0.6298 = 0.5859 > 0.5500.$$

| Dataset | Regime | Live `H_sub = 1.00` Point & 2-Sided 95% CI (`B = 1,000`) |
|---|---|---|
| `cohort_a_bfs48_highlam` | `48` BFS trees (`59` visits, $B_F = 2^{24}$, $\Lambda_{\mathrm{ret}} \in [59.429, 77.290]$, `4` witnesses) | $q^{80}$ residual $0$; `(0.6537, -0.00483)`, 95% CI $[0.6298, 0.6753]$, $[-0.00965, 0.00040]$ |
| `cohort_b_hm400` | `400` $\deg\text{-(72, 24)}$ orbits (`g` pts `(0.7460, 0.00919)`, `(0.7242, -0.00502)`, SE `0.0245`) | `pooled_400`: `(0.7639, 0.00218)`, CI `(0.7397, 0.01867)`; `d1_200`: `(0.7259, 0.02127)` |
| `cohort_c_hm95` | `40` $\deg\text{-(72, 24)}$ orbits (`2,716` 4-quadrant rels, $\chi^2/120 = 0.9762$) | `pooled_40`: `(0.8468, -0.00092)`, 95% LCB/UCB `(0.8152, 0.00739)` |
| `cohort_d_ext20` | `20` top-2% OD (`522.501..1019.288`) $\deg\text{-(72, 24)}$ orbits | `pooled_20`: `(0.8156, -0.00372)`, 95% LCB/UCB `(0.7738, 0.00132)` |
| `cohort_e_hm110` | `12` 54-bit-$q$ $\deg\text{-(72, 24)}$ orbits ($\bar{\Lambda} = 112.96$, `2` Brent witnesses) | `pooled_12`: `(0.7195, 0.00201)`, 95% LCB/UCB `(0.6787, 0.01196)` |
| `subtower_himu250_500` | `500` $H_{39}$ $\deg\text{-(24, 8)}$ orbits (`min_G = 239`, `mean_G = 327.08`, `0/500` empty; scoped) | All 4 arms $\tilde{c} < 0$ (`-0.00138, -0.00152, -0.00002, -0.00087`); `d1/ctrl = 0.9986, 0.9965` |

Across all `26` $\deg\text{-(72, 24)}$ slices (Cohorts A--E), worst point `(0.6537, 0.00238)` and
worst 95% CI `(0.6298, 0.02260)` sit strictly inside `(0.5500, 0.0300)`.
