# Stage-4 Individual Logarithm Specification (`ADAPTIVE.md`)

This document specifies Stage-4 descent over $H_{39}$ into retained factor base $F_*$: `W5a-Easy`
quotient uniformization, Zero-BKZ `48D L_24` 7-stage Bareiss LLL (`uses_bkz = false`), eager
$\mathcal{O}_{K_0}$-primitive complete-ball sieving on unified
$D_{\mathrm{Vor}} = V_{\mathrm{Vor}}^{\mathrm{lex}} \cap W_{60}^+$ (`m_u_exact = 1`, $R \le 88 \le
90$), 6-line stopped-visit $q^{80}$ telescoping (`H5-PZ`), and Mode-A empirical calibration across
multi-step stopped-visit trees, multi-seed $H_{39}$ BLS12 parameters, and scoped 381-bit checks.

---

## 1. `W5a-Easy` Cyclotomic Quotient Uniformization

Let $N = p^4 - p^2 + 1 = c_{\mathrm{hard}} r$ and $E = (p^6 - 1)(p^2 + 1)$ with $\gcd(E, N) =
\gcd(c_{\mathrm{hard}}, r) = 1$, so $\mathrm{Easy}(A) := A^E$ maps $\mathbb{F}_{p^{12}}^\times \to
C_N = G_T \times C_{c_{\mathrm{hard}}}$. On attempt $k \in \{1,\dots,K_{\mathrm{retry}}\}$ for
$z_{\mathrm{in}} \in G_T\setminus\{1\}$ with blinding $\gamma \in G_T\setminus\{1\}$, fresh uniform
$(s, R) \in [0, r-1]\times\mathbb{F}_{p^{12}}^\times$ (resampling if $h = 1$, prob $1/N <
2^{-381}$) gives uniform $h = z_{\mathrm{in}}\gamma^s \mathrm{Easy}(R)^r \in C_N\setminus\{1\}$.
In $\mathbb{F}_{p^{12}} = \mathbb{F}_{p^4}[X]/(X^3 - g)$ ($q = p^2$, $\bar{t} = t^q$, $g =
u_{\mathrm{BLS}} w_\pi$, $\omega = g^{(q-1)/3}$),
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
  48,627,882,330,707\text{ Ir} \le 2^{45.4669}\text{ Ir}$ (`+ 16,777,216 Ir` setup).
- **Norm window & 2-pillar `H-EB1` (`BA = 4.0`, `S_det = 80`):** `2048 / 2048` $G_T$ and `512 / 512`
  `W5a-Easy` targets land in $[2269, 2369]$ bits (`4` 381-bit SHAKE256 witnesses replayed live;
  `CP95 LB = 0.994166`, KS $p = 0.85418$). Root gate checks 5-gate ECM ($L_X = 70.0$, $n_1 = 210.0$,
  $k_A = 20$, mesh $224$), slots $\le 80$, and factors $\le 70.0\text{b}$ in $F_*$, charging
  $p_{\mathrm{lat}} = (e_{\mathrm{lo}}/4.0)\min(0.90, p_{\mathrm{gate,lb}})\cdot 0.95\cdot
  \mathrm{CF}\cdot\mathrm{det\_b}$ (`CF = 0.89898`, `det_b = 0.99831`). Direct calibration verifies:
  (1) on `260` 381b `48D L_24` norms vs. `1040` controls, $\alpha_{\mathrm{boot48,emp}}(2^{16}) =
  -2.4486 \pm 0.7772\text{b} < 0$; (2) across `14,596` post-LLL `48D` norms over `13` multi-gate +
  retained-$F_*$ regimes, `289` pass vs. `353.42` model (`obs / model = 0.8177`, min `0.4608 >
  0.2500 = 1/BA`, min `b0 / ctrl = 0.6897`).

---

## 3. Eager $\mathcal{O}_{K_0}$-Primitive Complete-Ball Sieving on $D_{\mathrm{Vor}}$ (`R <= 88`)

Sieving quotients $\mathcal{O}_{K_0}^\times = \mu_6\times\langle\mathrm{FU}_{H_{39}}\rangle$
uniquely (`m_u_exact = 1`) on $D_{\mathrm{Vor}} = V_{\mathrm{Vor}}^{\mathrm{lex}} \cap W_{60}^+$
($32$ rays, regulator $1.1009585$, `175` orbits + `6` boundary pairs at up to 640d precision,
`120 / 120` 5x5 Bareiss PD cuts across `12` lattices, `0` FN over `5,394,304` vectors,
$\phi_{\mathrm{vor}} = 0.240$, `tile_test = 0.15 Ir`, $\sum w_{24,\mathrm{vor}} \ge 0.0582$) and
retains **$\mathcal{O}_{K_0}$-primitive** pairs $(a, b) \in (\mathcal{O}_{K_0}\times
\mathcal{O}_{K_0})\setminus\{(0, 0)\}$ satisfying $\gcd_{\mathcal{O}_{K_0}}(a, b) = (1)$ in the
monogenic PID $\mathcal{O}_{K_0} = \mathbb{Z}[y]/(H_{39}(y))$ ($h_{K_0} = 1$). This exact predicate
(`_is_ok0_primitive` in `verify_stage4_cohorts.py`) rejects nonunit $\mathcal{O}_{K_0}$-multiples
$y = cx$ even when $\gcd_{\mathbb{Z}}(y) = 1$ (verified live on planted $v_1 = (11 + y)v_0$) and is
already charged inside `CF = 0.898980` (`base_primitive = 0.959803` in `omitted_law`). Because
$h_{K_0} = 1$ and `m_u_exact = 1`, distinct $\mathcal{O}_{K_0}$-primitive pairs $x \neq y \in
D_Q(R)\cap D_{\mathrm{Vor}}$ span distinct lines in $\mathbb{P}^1(K_0)$ and satisfy $\delta_{xy} =
a_x b_y - a_y b_x \neq 0$.

Across 140 interior bins ($[70.0, 245.0]$ bits), `G8_T2_S32` setup + 5-stage 16D Bareiss LLL cost
$1,256,869,788\text{ Ir}$ and $11,581,029,192\text{ Ir}$. Every node traverses $D_Q(R)\cap
D_{\mathrm{Vor}}$ completely (`eager_complete_ball = true`, zero subsampling, $16 \le R \le 88 \le
90$, `64`-lattice `4072`-hit `0`-FN `PT-3D` ratio `0.846 < 0.85` vs. `c_env = 2.00`, strict bit
descent $n_A, n_v < b_0$, $\Lambda_{\min,24} = 300.29$, `min_mu_ray_strict6 = 179.56`, Band-1 RAM
$9,004,224,041,667,735,112\text{ B} \le 2^{62.9654}\text{ B} < 2^{63}\text{ B}$, Suyama-12 `mont5 =
262 Ir` miss $\le 0.0000016$, taking first verified $\mathcal{O}_{K_0}$-primitive relation `K = 1`).

---

## 4. 6-Line Stopped-Visit $q^{80}$ Telescoping & `H5-PZ` Renewal

Order visits of a qualifying attempt on fixed $F_*$ as $s = 1,\dots,\tau \le 80$, set $A_s =
\mathbf{1}\{G_s = 0\}$, and $T = \min\{s \le \tau : A_s = 1\}$ (or $\tau$ if all succeed). For $q
\in (0, 1)$, $0 < q^{80-\tau} \le 1$ gives pointwise on every sample path:
$$q^{80} + \sum_{s=1}^T q^{80-s}\bigl((1 - q) - A_s\bigr)
  = \mathbf{1}_{\{\text{ok}\}}\cdot q^{80-\tau} \le \mathbf{1}_{\{\text{ok}\}}.$$
Under stopped-visit measure $d\nu_{\mathrm{stop}}(\omega, s) \propto \mathbf{1}_{T(\omega)\ge s}
q^{80-s} dP(\omega\mid F_*)$, $\nu_{\mathrm{stop}}(A_s = 1) \le 1 - q \implies \Pr(\text{tree ok}
\mid F_*) \ge q^{80}$. Under Mode-A premise `H5-PZ` at conservatively cushioned $(m_0 = 0.5000,
\tilde{c} = 0.0350, H_{\mathrm{shot}} = 1.2000, \Lambda_{\min,24} = 300.29)$ on $Z = G(Q; F_*)/
\Lambda_{\mathrm{an}}(Q)$: $\mathrm{shot\_ub} = 0.007992275$, $\kappa_{\mathrm{ub}} = 0.042992275$,
$p_{\mathrm{pz,ub}} = 0.041220128$, $p_{\mathrm{slot,ub}} = 0.041221728$, $q_{\mathrm{lb}} =
0.958778272$, and $a_{\min} = 0.034471$. Over $K_{\mathrm{retry}} = 106$ IID renewals/target,
$s_K \ge 0.97572695$, $s_{K,2} \ge 0.95145391 > 0.95$, and $\mathbb{E}[\mathrm{runs}] \le
28.305735$.

---

## 5. Mode-A Empirical Calibration & Epistemic Scope (`16` Live-Bootstrapped Slices)

1. **Multi-step stopped-visit trees, $\deg\text{-(72, 24)}$ multi-depth & 4-seed $u$-ladder:**
   - `stopped_trees_640_raw`: `640` disjoint multi-step ($s = 1..12$) adaptive fixed-$F_*$ trees
     (`2,458` raw visits incl. `216` empty stopping visits, `424` succeeded, `0` stored `Lam_an`
     floats, exact `Fraction` $q^{12}$ telescoping $= 0$, `4` analytic-denominator witnesses).
   - `deg72_multilevel_exp4` & `deg72_multiseed_u4`: `240`-root exact $\deg\text{-(72, 24)}$ `d1 +
     d2` (`562` reached child visits, `2` fails, `oe_work = 1.0006`, `0` collisions) + `240` `exp4`
     stopped paths across $u \in \{-5, 4\}$ (`167` ok, exact $q^{80}$ telescoping $= 0$); `4` valid
     prime-order $H_{39}$ BLS12 curve parameters $u \in \{4, -5, -185, 229\}$ (`49` exact
     $\deg\text{-(72, 24)}$ orbits, max Fano `1.2393`, `0` joint 2-core failures); `16` raw
     $\mathcal{O}_{K_0}$-primitive witnesses (`22 / 22` total across all cohorts); plus seed-driven
     16D Bareiss LLL complete-ball ($256$-pt) parent$\to$child descent in `audit_cm.py`.
2. **Scoped 381-bit $u_{\mathrm{BLS}}$ diagnostics (no cross-population CI arithmetic):** Across
   `204` 381b ideals (`geom_381b_dvor_exp4`, strictly `1st_moment_between_lattice_geometry_only`),
   reached/generic ratios are `0.96796, 0.93035`; across `3,072` 381b `D_Q(80)` primitive vectors
   (`12` lattices, $B_F = 16384$), joint SPU ratios are `0.01900..0.45611 <= 0.46`; on `512` 381b
   lattices (`deg1_fb_p16384`), `c_tilde_fb_95ub = 0.001363`; across `1,024` 381b ideals, `0`
   collapse and between-lattice norm-predictor $\mathrm{CV}^2 \le$ `0.000028`; 381b `c_loc =
   -0.00025275, -0.00020008 < 0`; and `0 / 1024` `ctrl`, `0 / 48` `d1_real_6`, and `0 / 56` live
   381b $\mathcal{O}_{K_0}$-primitive pairs share any prime $> 4093$. Note that resultant
   prime-sharing bounds rule out projective duplicates ($\delta_{xy} = 0$) and bound large-prime
   collisions, not by themselves smoothness/retention covariance across distinct polynomials.

| Dataset | Regime | Live `H_sub = 1.00` Point & 2-Sided 95% CI (`B = 1,000`) |
|---|---|---|
| `stopped_trees_640_raw` | `640` multi-step trees (`2,458` visits, `216` empty stops, `424` ok) | `pooled`: `(0.8834, 0.00685)`, CI `(0.8653, 0.02632)`; `g` CI `(0.9482, 0.02798)` |
| `cohort_a_bfs48_highlam` | `48` $\deg\text{-(72, 24)}$ BFS trees (`59` visits, $\Lambda_{\mathrm{ret}} \in [59.429, 77.290]$) | $q^{80}$ residual $0$; `(0.6537, -0.00484)`, 95% LCB/UCB `(0.6298, 0.00039)` |
| `cohort_b_hm400` | `400` $\deg\text{-(72, 24)}$ orbits (`g` pts `(0.7460, 0.00919)`, `(0.7242, -0.00502)`) | `pooled`: `(0.7639, 0.00218)`, CI `(0.7397, 0.01867)`; `d1` CI `(0.7259, 0.02127)` |
| `cohort_c_hm95` | `40` $\deg\text{-(72, 24)}$ orbits (`2,716` 4-quadrant rels, $\chi^2/120 = 0.9762$) | `pooled_40`: `(0.8468, -0.00092)`, 95% LCB/UCB `(0.8152, 0.00739)` |
| `cohort_d_ext20` | `20` top-2% OD $\deg\text{-(72, 24)}$ orbits | `pooled_20`: `(0.8156, -0.00372)`, 95% LCB/UCB `(0.7738, 0.00132)` |
| `cohort_e_hm110` | `12` 54-bit-$q$ $\deg\text{-(72, 24)}$ orbits ($\bar{\Lambda} = 112.96$; `511`-visit WLS `-0.0000522`) | `pooled_12`: `(0.7195, 0.00201)`, 95% LCB/UCB `(0.6787, 0.01196)` |

**Mode-A Epistemic Scope:** Across all `16` live-bootstrapped slices, worst point `(0.6537,
0.00685)` and worst two-sided 95% CI `(0.6298, 0.02798)` sit strictly inside `(0.5000, 0.0350)`.
These finite-scale bootstrap CIs and scoped 381-bit diagnostics are calibration evidence rather than
proved 381-bit confidence bounds; extrapolating $(m_0 = 0.5000, \tilde{c} = 0.0350)$ under
$\nu_{\mathrm{stop}}$ to full 381-bit ($L_X = 70.0$, $s \le 80$) scale is an explicit, unresolved
exploratory-v1 Mode-A modeling hypothesis (`H5-PZ`).
