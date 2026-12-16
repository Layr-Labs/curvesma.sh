# Stage-4 Individual Logarithm Specification (`ADAPTIVE.md`)

This document specifies Stage-4 descent over $H_{39}$ into retained $F_*$: `W5a-Easy` quotient
uniformization, Zero-BKZ `48D L_24` 7-stage Bareiss LLL (`uses_bkz = false`), eager
$\mathcal{O}_{K_0}$-primitive complete-ball sieving on $D_{\mathrm{Vor}}$ (`m_u_exact = 1`, $R \le
88 \le 90$), 6-line $q^{80}$ telescoping (`H5-PZ`), and pure-$G(Q; F_*)$ $\deg\text{-(72, 24)}$
calibration.

---

## 1. `W5a-Easy` Cyclotomic Quotient Uniformization

Let $N = p^4 - p^2 + 1 = c_{\mathrm{hard}} r$ and $E = (p^6 - 1)(p^2 + 1)$ with $\gcd(E, N) =
\gcd(c_{\mathrm{hard}}, r) = 1$, so $\mathrm{Easy}(A) := A^E$ maps $\mathbb{F}_{p^{12}}^\times \to
C_N = G_T \times C_{c_{\mathrm{hard}}}$. On attempt $k \in \{1,\dots,K_{\mathrm{retry}}\}$ for
$z_{\mathrm{in}} \in G_T\setminus\{1\}$ with blinding $\gamma \in G_T\setminus\{1\}$, fresh uniform
$(s, R) \in [0, r-1]\times\mathbb{F}_{p^{12}}^\times$ (resampling if $h = 1$, prob $1/N < 2^{-381}$)
gives uniform $h = z_{\mathrm{in}}\gamma^s \mathrm{Easy}(R)^r \in C_N\setminus\{1\}$. In
$\mathbb{F}_{p^{12}} = \mathbb{F}_{p^4}[X]/(X^3 - g)$ ($q = p^2$, $\bar{t} = t^q$, $g =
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
  U_{24}| = 1$, scale $32$, Weyl $\kappa < 37.18$) reduced by 7-stage Bareiss LLL $(3/8, 1/2, 5/8,
  3/4, 9/10, 19/20, 99/100)$ (`uses_bkz = false`) costs $48,627,882,330,707\text{ Ir} \le
  2^{45.4669}\text{ Ir}$ (`+ 16,777,216 Ir` setup).
- **Norm window & `H-EB1` (`BA = 4.0`, `S_det = 80`):** `2048/2048` $G_T$ and `512/512` `W5a-Easy`
  targets land in $[2269, 2369]\text{b}$ (`4` SHAKE256 witnesses; `CP95 = 0.994166`, KS $p =
  0.85418$). Root gate checks 5-gate ECM ($L_X = 70.0$, $n_1 = 210.0$, $k_A = 20$, mesh $224$),
  slots $\le 80$, and factors $\le 70.0\text{b}$ in $F_*$ (`CF = 0.89898`, `det_b = 0.99831`),
  backed by `260` 381b `48D` norms ($\alpha_{\mathrm{boot48,emp}}(2^{16}) = -2.4486 \pm
  0.7772\text{b} < 0$) and `14,596` post-LLL `48D` norms (`289 / 353.42 = 0.8177`, min `0.4608 >
  0.2500`, min `b0 / ctrl = 0.6897`).

---

## 3. Eager $\mathcal{O}_{K_0}$-Primitive Complete-Ball Sieving on $D_{\mathrm{Vor}}$ (`R <= 88`)

Sieving quotients $\mathcal{O}_{K_0}^\times = \mu_6\times\langle\mathrm{FU}_{H_{39}}\rangle$
uniquely (`m_u_exact = 1`) on $D_{\mathrm{Vor}} = V_{\mathrm{Vor}}^{\mathrm{lex}} \cap W_{60}^+$
($32$ rays, regulator $1.1009585$, `175` orbits + `6` boundary pairs, `120/120` 5x5 Bareiss PD cuts,
`0` FN over `5,394,304` vectors, $\phi_{\mathrm{vor}} = 0.240$, `tile_test = 0.15 Ir`, $\sum
w_{24,\mathrm{vor}} \ge 0.0582$) and retains **$\mathcal{O}_{K_0}$-primitive** pairs $(a, b)$ with
$\gcd_{\mathcal{O}_{K_0}}(a, b) = (1)$ in PID $\mathcal{O}_{K_0} = \mathbb{Z}[y]/(H_{39}(y))$
($h_{K_0} = 1$), rejecting nonunit multiples $v_1 = (11 + y)v_0$ (`CF = 0.898980`, `base_primitive =
0.959803`). Moreover, for any two distinct primitive pairs $v = (a_1, b_1), w = (a_2, b_2) \in L_Q
\cap D_{\mathrm{Vor}}$, monicity of $f, g$ forces every shared factor-base prime ideal $\mathfrak{P}
\in F_*\setminus\{Q\}$ to divide the integer quotient $\Delta_{vw} = |N_{K_0/\mathbb{Q}}(a_1 b_2 -
a_2 b_1)| / q \in \mathbb{Z}_{\ge 1}$, which is bounded by $O(R^{16})$ **independent of 381b $p$ and
$q$** (`max_proj_det_qbits = 19` and `shared_gt4093 = 0` across `56` live 381b pairs).

Across 140 bins ($[70.0, 245.0]\text{b}$), `G8_T2_S32` setup + 5-stage 16D Bareiss LLL cost
$1,256,869,788$ and $11,581,029,192\text{ Ir}$; each node scans $D_Q(R)\cap D_{\mathrm{Vor}}$
completely (`eager_complete_ball = true`, $16 \le R \le 88 \le 90$, `PT-3D` `0.846 < 0.85` vs.
`c_env = 2.00`, strict $n_A, n_v < b_0$, $\Lambda_{\min,24} = 300.29$, `min_mu_ray_strict6 =
179.56`, Band-1 RAM $9,004,224,041,667,735,112\text{ B} \le 2^{62.9654}\text{ B} < 2^{63}\text{ B}$,
Suyama-12 `mont5 = 262 Ir` miss $\le 0.0000016$, taking first verified relation `K = 1`).

---

## 4. 6-Line Stopped-Visit $q^{80}$ Telescoping & `H5-PZ` Second-Moment Renewal

Order visits of a qualifying attempt on fixed $F_*$ as $s = 1,\dots,\tau \le 80$, set $A_s =
\mathbf{1}\{G_s(Q_s; F_*) = 0\}$, and $T = \min\{s \le \tau : A_s = 1\}$ (or $\tau$ if all succeed).
For $q \in (0, 1)$, $0 < q^{80-\tau} \le 1$ gives pointwise on every sample path:
$$q^{80} + \sum_{s=1}^T q^{80-s}\bigl((1 - q) - A_s\bigr)
  = \mathbf{1}_{\{\text{ok}\}}\cdot q^{80-\tau} \le \mathbf{1}_{\{\text{ok}\}}.$$
Under $d\nu_{\mathrm{stop}}(\omega, s) \propto \mathbf{1}_{T(\omega)\ge s} q^{80-s} dP(\omega\mid
F_*)$, $\nu_{\mathrm{stop}}(A_s = 1) \le 1 - q \implies \Pr(\text{tree ok}\mid F_*) \ge q^{80}$. At
cushioned Mode-A `H5-PZ` $(m_0 = 0.5000, \tilde{c} = 0.0450, H_{\mathrm{shot}} = 1.2000,
\Lambda_{\min,24} = 300.29)$ on $Z = G(Q; F_*)/\Lambda_{\mathrm{an,ret}}(Q; F_*)$: `shot_ub` $=
0.007992275$, $\kappa_{\mathrm{ub}} = 0.052992275$, $p_{\mathrm{pz,ub}} = 0.050325417$,
$p_{\mathrm{slot,ub}} = 0.050327017$, $q_{\mathrm{lb}} = 0.949672983$, $a_{\min} = 0.016066$, and
over $K_{\mathrm{retry}} = 229$ renewals, $s_K \ge 0.97549771$, $s_{K,2} \ge 0.95099542 > 0.95$,
$\mathbb{E}[\mathrm{runs}] \le 60.718145$.

---

## 5. Discrete-$G$ $\deg\text{-(72, 24)}$ Calibration (`19` Slices, Zero `S/Lambda_S` Proxies)

All `19` bootstrapped `H5-PZ` slices (`pure_G_only_in_slices = true`, $H_{\mathrm{sub}} = 1.00$,
`B = 1,000`: `14` post-2-core thinned-$F_*$ slices + `5` paired unthinned-$F_1$ baseline slices)
measure **only** discrete full-norm $\deg\text{-(72, 24)}$ smooth relation counts (zero
`S/Lambda_S` proxies; 381b checks sit strictly in `scoped_381b_diagnostics`):

1. **120-tree 3-rung pure-`K=1` real-2-core-$F_*$ stopped-visit $G$ ladder
   (`deg72_2core_stopped_ladder`):** `120` trees (`40`/rung at $B_F \in \{524288, 2097152,
   8388608\}$, $S_{\mathrm{cap}} = 12$, `284` visits, `117` ok, `3` empty stops $G_s(F_*) = 0$,
   $q^{12}$ residual $0$, `rung_G = [539, 1093, 1364]`, `4` witnesses on $u \in \{4, -5, -185,
   229\}$) under real `705 -> 210` Stage-1/2 2-core $F_*$ (`120` missing ideals, `c_fstar =
   0.806345`, same-visit 4-level totals `4276 > 4037 > 3865 > 2996`), plus `24` unsaturated
   `58..60`b $g$-side visits (`g24_58b`: `pooled_24` `(0.5814, 0.03116)`, `g_ctrl_12` `(0.5836,
   0.03404)`, `g_d1_12` `(0.5792, 0.03736)`). Empirical $\tilde{c}$ on $G/\Lambda_{\mathrm{ret}}$
   contracts monotonically across all 4 rungs: `0.01058` (`Rung 0` all `40`) `> 0.00476` (`Rung 1`
   all `40`) `> 0.00112` (`Rung 2` all `40`) `> -0.00485` (`Cohort A` `48` trees at $B_F = 2^{24}$).
2. **Post-2-core Cohorts A--E (`511` visits, WLS `-0.0000523`) & scoped 381b checks:** Backed by
   `240` `d1+d2` (`562` visits, `2` fails), `240` `exp4` (`167` ok), `49` 4-seed orbits, live ball
   descent (`528` pts), and scoped 381b diagnostics (`max_proj_det_qbits = 19`, `64`-ball $B_0 =
   16,384$ Hurwitz `0.22418` ratio `1.5263`, `204` 1st-moment geom `0.96796, 0.93035`, `3,072` SPU
   `<= 0.45611`, `1,024` between `<= 0.000028`, `128` `c_loc < 0`).

| Pure-$G(Q; F_*)$ Dataset (`deg-(72, 24)`) | Regime | Live `H_sub = 1.00` Point & 2-Sided 95% CI (`B = 1,000`) |
|---|---|---|
| `deg72_2core_stopped_ladder` (pooled & rungs) | `120` 3-rung trees (`284` vis, `3` empty) | `pooled120`: `(0.6872, 0.00595)` CI `(0.6564, 0.04234)`; `R1`: CI `(0.6637, 0.04383)`; `R2`: CI `(0.6183, 0.02359)` |
| `deg72_2core_stopped_ladder` (reached $d \ge 1$) | `R0_f32` + post-root reached child visits | `R0_f32`: CI `(0.6350, -0.01048)`; `d1_trees`: CI `(0.6506, 0.01464)`; `d1_r12`: `(0.6991, 0.00922)` CI `(0.6567, 0.04064)` |
| `cohort_a_bfs48_highlam` | `48` BFS trees (`59` vis, $\Lambda \in [59.43, 77.288]$) | $q^{80}$ residual $0$; `(0.6538, -0.00485)`, 95% LCB/UCB `(0.6299, 0.00037)` |
| `cohort_b_hm400` | `400` orbits (`g` `(0.7460, 0.00919)`, `(0.7242, -0.00502)`) | `pooled`: `(0.7639, 0.00218)` CI `(0.7397, 0.01867)`; `d1` CI `(0.7259, 0.02127)` |
| `cohort_c_hm95`, `d_ext20`, `e_hm110` | `40` (`2,716` rels) + `20` top-OD + `12` ($\bar{\Lambda}=112.96$) | `C`: CI `(0.8152, 0.00739)`; `D`: CI `(0.7738, 0.00132)`; `E`: `(0.7195, 0.00201)` CI `(0.6787, 0.01196)` |

**Mode-A Scope:** Across all `19` pure-$G(Q; F_*)$ slices, worst point `(0.6538, 0.00922)` and worst
two-sided 95% CI `(0.6183, 0.04383)` sit strictly inside `(0.5000, 0.0450)`. Finite-scale $G$ CIs
and 381b checks do not prove 381b smoothness tails; extrapolating $(m_0 = 0.5000,
\tilde{c} = 0.0450)$ under $\nu_{\mathrm{stop}}$ to 381b ($L_X = 70.0$, $s \le 80$,
$\Lambda_{\min,24} = 300.29$) scale is an explicit, unresolved Mode-A hypothesis (`H5-PZ`).
