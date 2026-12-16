# Stage-4 Individual Logarithm Specification (`ADAPTIVE.md`)

This document specifies Stage-4 descent over $H_{39}$ into retained $F_*$: `W5a-Easy` quotient
uniformization, Zero-BKZ `48D L_24` 7-stage Bareiss LLL (`uses_bkz = false`), eager
$\mathcal{O}_{K_0}$-primitive complete-ball sieving on $D_{\mathrm{Vor}}$ (`m_u_exact = 1`, $R \le
88 \le 90$), 6-line $q^{80}$ telescoping (`H5-PZ`), and matched $\deg\text{-(72, 24)}$ calibration.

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
  U_{24}| = 1$, scale $32$, Weyl $\kappa < 37.18$) reduced by 7-stage Bareiss LLL at $(3/8, 1/2, 5/8,
  3/4, 9/10, 19/20, 99/100)$ (`uses_bkz = false`) costs $48,627,882,330,707\text{ Ir} \le
  2^{45.4669}\text{ Ir}$ (`+ 16,777,216 Ir` setup).
- **Norm window & `H-EB1` (`BA = 4.0`, `S_det = 80`):** `2048 / 2048` $G_T$ and `512 / 512` `W5a-Easy`
  targets land in $[2269, 2369]\text{b}$ (`4` SHAKE256 witnesses; `CP95 = 0.994166`, KS $p =
  0.85418$). Root gate checks 5-gate ECM ($L_X = 70.0$, $n_1 = 210.0$, $k_A = 20$, mesh $224$),
  slots $\le 80$, and factors $\le 70.0\text{b}$ in $F_*$, charging $p_{\mathrm{lat}} =
  (e_{\mathrm{lo}}/4.0)\min(0.90, p_{\mathrm{gate,lb}})\cdot 0.95\cdot\mathrm{CF}\cdot\mathrm{det\_b}$
  (`CF = 0.89898`, `det_b = 0.99831`). Calibration verifies: (1) `260` 381b `48D` norms vs. `1040`
  controls give $\alpha_{\mathrm{boot48,emp}}(2^{16}) = -2.4486 \pm 0.7772\text{b} < 0$; (2) across
  `14,596` post-LLL `48D` norms over `13` multi-gate + $F_*$ regimes, `289` pass vs. `353.42` model
  (`obs / model = 0.8177`, min `0.4608 > 0.2500 = 1/BA`, min `b0 / ctrl = 0.6897`).

---

## 3. Eager $\mathcal{O}_{K_0}$-Primitive Complete-Ball Sieving on $D_{\mathrm{Vor}}$ (`R <= 88`)

Sieving quotients $\mathcal{O}_{K_0}^\times = \mu_6\times\langle\mathrm{FU}_{H_{39}}\rangle$
uniquely (`m_u_exact = 1`) on $D_{\mathrm{Vor}} = V_{\mathrm{Vor}}^{\mathrm{lex}} \cap W_{60}^+$
($32$ rays, regulator $1.1009585$, `175` orbits + `6` boundary pairs, `120 / 120` 5x5 Bareiss PD
cuts, `0` FN over `5,394,304` vectors, $\phi_{\mathrm{vor}} = 0.240$, `tile_test = 0.15 Ir`,
$\sum w_{24,\mathrm{vor}} \ge 0.0582$) and retains **$\mathcal{O}_{K_0}$-primitive** pairs $(a, b)$
with $\gcd_{\mathcal{O}_{K_0}}(a, b) = (1)$ in PID $\mathcal{O}_{K_0} = \mathbb{Z}[y]/(H_{39}(y))$
($h_{K_0} = 1$). This rejects nonunit multiples $v_1 = (11 + y)v_0$, is charged in `CF = 0.898980`
(`base_primitive = 0.959803`), and ensures distinct pairs span distinct lines in $\mathbb{P}^1(K_0)$
($\delta_{xy} \neq 0$).

Across 140 bins ($[70.0, 245.0]\text{b}$), `G8_T2_S32` setup + 5-stage 16D Bareiss LLL cost
$1,256,869,788$ and $11,581,029,192\text{ Ir}$. Every node traverses $D_Q(R)\cap D_{\mathrm{Vor}}$
completely (`eager_complete_ball = true`, zero subsampling, $16 \le R \le 88 \le 90$, `64`-lattice
`4072`-hit `0`-FN `PT-3D` `0.846 < 0.85` vs. `c_env = 2.00`, strict descent $n_A, n_v < b_0$,
$\Lambda_{\min,24} = 300.29$, `min_mu_ray_strict6 = 179.56`, Band-1 RAM
$9,004,224,041,667,735,112\text{ B} \le 2^{62.9654}\text{ B} < 2^{63}\text{ B}$, Suyama-12 `mont5 =
262 Ir` miss $\le 0.0000016$, taking first verified $\mathcal{O}_{K_0}$-primitive relation `K = 1`).

---

## 4. 6-Line Stopped-Visit $q^{80}$ Telescoping & `H5-PZ` Second-Moment Renewal

Order visits of a qualifying attempt on fixed $F_*$ as $s = 1,\dots,\tau \le 80$, set $A_s =
\mathbf{1}\{G_s = 0\}$, and $T = \min\{s \le \tau : A_s = 1\}$ (or $\tau$ if all succeed). For $q
\in (0, 1)$, $0 < q^{80-\tau} \le 1$ gives pointwise on every sample path:
$$q^{80} + \sum_{s=1}^T q^{80-s}\bigl((1 - q) - A_s\bigr)
  = \mathbf{1}_{\{\text{ok}\}}\cdot q^{80-\tau} \le \mathbf{1}_{\{\text{ok}\}}.$$
Under stopped-visit measure $d\nu_{\mathrm{stop}}(\omega, s) \propto \mathbf{1}_{T(\omega)\ge s}
q^{80-s} dP(\omega\mid F_*)$, $\nu_{\mathrm{stop}}(A_s = 1) \le 1 - q \implies \Pr(\text{tree ok}
\mid F_*) \ge q^{80}$. Under Mode-A premise `H5-PZ` at conservatively cushioned $(m_0 = 0.5000,
\tilde{c} = 0.0450, H_{\mathrm{shot}} = 1.2000, \Lambda_{\min,24} = 300.29)$ on $Z = G(Q; F_*)/
\Lambda_{\mathrm{an}}(Q)$: $\mathrm{shot\_ub} = 0.007992275$, $\kappa_{\mathrm{ub}} = 0.052992275$,
$p_{\mathrm{pz,ub}} = 0.050325417$, $p_{\mathrm{slot,ub}} = 0.050327017$, $q_{\mathrm{lb}} =
0.949672983$, and $a_{\min} = 0.016066$. Over $K_{\mathrm{retry}} = 229$ IID renewals/target,
$s_K \ge 0.97549771$, $s_{K,2} \ge 0.95099542 > 0.95$, and $\mathbb{E}[\mathrm{runs}] \le
60.718145$.

---

## 5. Matched $\deg\text{-(72, 24)}$ Calibration & Epistemic Scope (`20` Live Slices)

Every discrete count slice is evaluated with the **same** unbiased `H5-PZ` ratio estimator
(`_eval_t` / `_boot_trees` / `_boot_iid` on $Z = Y / \Lambda$, $H_{\mathrm{sub}} = 1.00$) over exact
$\deg\text{-(72, 24)}$ $H_{39}$ polynomials:

1. **Direct 381b $u_{\mathrm{BLS}}$ survivor check (`prod381_deg72_twoside_surv`):** `64` 381b balls
   (`32` ctrl + `32` reached `d1` $q_{\mathrm{child}} \le \lfloor 0.80\,q\rfloor$, `37,461`
   $\mathcal{O}_{K_0}$-primitive pairs, `12,790` $B_0 = 16,384$, $10\text{b}$ survivors, `2` 381b
   `d1` witnesses) vs. the unramified degree-1 Hurwitz DP lower-bound baseline `p_an_both = 0.22418`
   (ramified $p \in \{3, 13\}$ and inertia-$f \ge 2$ small primes raise empirical mean ratio to
   `1.5263 > 1`, while constant scalar factors cancel identically in $\tilde{c}$): `pooled_64`
   `(1.5263, -0.00127)` CI `(1.5023, 0.00073)`, `ctrl_32` CI `(1.4745, 0.00309)`, `d1` CI `(1.5055,
   -0.00078)`, plus scoped 381b checks (`204` geom `0.96796, 0.93035`, `3,072` SPU `<= 0.46`,
   `1,024` between $\le$ `0.000028`, `128` `c_loc < 0`, `0/1024` + `0/48` prime-sharing $> 4093$).
2. **3-rung multi-step ($s = 1..12$) stopped ladder & high-$\Lambda$ cohorts
   (`deg72_stopped_ladder_raw`, `Cohorts A..E`):** `150` disjoint fixed-$F_*$ trees (`50`/rung at
   $B_F \in \{16384, 32768, 65536\}$, `292` raw visits incl. `127` empty stops $G_s = 0$, `23` ok,
   `rung_G_totals = [59, 90, 131]`, exact `Fraction` $q^{12}$ telescoping $= 0$, `6` witnesses on
   $u \in \{4, -5, -185, 229\}$). Because low-cutoff $G$ ($\bar{G} \approx 1$) is intentionally in
   the discrete shot-noise stopping regime, stopped-visit ratio moments $Z_s = S_s / \Lambda_{S,s}$
   are audited across **all 3 rungs and pooled** (`Rung 0`: `(1.1201, 0.03497)` CI `(1.0733,
   0.04454)` $\to$ `Rung 1`: `(1.0372, 0.03082)` CI `(0.9960, 0.03869)` $\to$ `Rung 2`: `(0.9873,
   0.02712)` CI `(0.9474, 0.03341)`, `pooled`: `(1.0417, 0.03351)` CI `(1.0146, 0.03842)`), while
   unsaturated post-2-core-$F_*$ $Z = G / \Lambda_G$ is calibrated across `511` visits in Cohorts
   A--E ($\bar{\Lambda}_G = 7.91 \to 112.96$, WLS `-0.0000522`), alongside `240`-root `d1 + d2`
   (`562` visits, `2` fails), `240` `exp4` paths (`167` ok), `49` 4-seed orbits, and live ball
   descent (`528` pts) in `audit_cm.py`.

| Dataset (`deg-(72, 24)`) | Regime | Live `H_sub = 1.00` Point & 2-Sided 95% CI (`B = 1,000`) |
|---|---|---|
| `prod381_deg72_twoside_surv` | `64` 381b balls (`32` ctrl + `32` `d1`, `37,461` vecs) | `pooled`: `(1.5263, -0.00127)`, CI `(1.5023, 0.00073)`; `d1` CI `(1.5055, -0.00078)` |
| `deg72_stopped_ladder_raw` | `150` 3-rung stopped trees (`292` visits, `127` empty) | `S` pooled `(1.0417, 0.03351)` CI `(1.0146, 0.03842)`; Rungs `0..2` UCB `0.04454 -> 0.03869 -> 0.03341` |
| `cohort_a_bfs48_highlam` | `48` BFS trees (`59` visits, $\Lambda \in [59.429, 77.290]$) | $q^{80}$ residual $0$; `(0.6538, -0.00484)`, 95% LCB/UCB `(0.6299, 0.00039)` |
| `cohort_b_hm400` | `400` orbits (`g` pts `(0.7460, 0.00919)`, `(0.7242, -0.00502)`) | `pooled`: `(0.7639, 0.00218)` CI `(0.7397, 0.01867)`; `d1` CI `(0.7259, 0.02127)` |
| `cohort_c_hm95` & `d_ext20` | `40` orbits (`2,716` rels, $\chi^2/120 = 0.9762$) + `20` top-OD | `C`: `(0.8468, -0.00092)` CI `(0.8152, 0.00739)`; `D`: `(0.8156, -0.00372)` CI `(0.7738, 0.00132)` |
| `cohort_e_hm110` | `12` 54b-$q$ orbits ($\bar{\Lambda} = 112.96$) | `pooled_12`: `(0.7195, 0.00201)`, 95% LCB/UCB `(0.6787, 0.01196)` |

**Mode-A Scope:** Across all `20` live-bootstrapped $\deg\text{-(72, 24)}$ slices, worst point
`(0.6538, 0.03497)` and worst two-sided 95% CI `(0.6299, 0.04454)` sit strictly inside `(0.5000,
0.0450)`. Finite-scale CIs and 381b survivor checks are calibration evidence, not proved 381b
post-2-core bounds; extrapolating $(m_0 = 0.5000, \tilde{c} = 0.0450)$ under $\nu_{\mathrm{stop}}$
to 381b ($L_X = 70.0$, $s \le 80$, $\Lambda_{\min,24} = 300.29$) scale is an explicit, unresolved
exploratory-v1 Mode-A modeling hypothesis (`H5-PZ`).
