# BLS12-381 Fixed-$G_2$ Invert-$G_1$ (`FAPI-2`): $2^{104.220600}$ Units via $H_{39}$ STNFS

This document establishes Claim 0 of `submission.json` for `bls12-381-fixed-g2-invert-g1`: given
nonidentity $Q \in G_2 \setminus \{\mathcal{O}\}$ and target $z \in G_T$ on BLS12-381, the algorithm
returns $P \in G_1$ satisfying $e(P, Q) = z$ and $[r]P = \mathcal{O}$ with cold-run success
$\ge 0.3910 > 0.39$ and expected classical work
$$\mathbb{E}[W] \le 2^{521103/5000} = 2^{104.220600}\text{ units} \qquad (U_{\mathrm{unit}} = C = 20,000\text{ scalar AArch64 Ir}),$$
with `0`-bit preprocessing/advice, peak cluster storage $2^{89.6968}\text{ B} < 2^{90}\text{ B}$,
and per-owner RAM $< 2^{64}\text{ B}$. No prior verdict or score is a premise.

---

## 0. Exact `FAPI-2` Reduction (`bls12-381-fixed-g2-invert-g1`)

Let $(p, r, u_{\mathrm{BLS}}, P_0, Q_0)$ be the BLS12-381 parameters in `target-profile.json`
($u_{\mathrm{BLS}} = -\texttt{0xd201000000010000}$, $381$-bit $p$, $255$-bit $r =
u_{\mathrm{BLS}}^4 - u_{\mathrm{BLS}}^2 + 1$, $G_1 = \langle P_0\rangle$), with $e(P, Q) =
\mathrm{pairing}(Q, P)$ (`G_2` first per `py_ecc`). On input $(Q, z)$:

1. **Validation & $z = 1$ shortcut:** Check $Q \in E_2(\mathbb{F}_{p^2})\setminus\{\mathcal{O}\}$,
   $[r]Q = \mathcal{O}$, $z \in \mathbb{F}_{p^{12}}^\times$, $z^r = 1$. If $z = 1$, return $P =
   \mathcal{O}$ (`null`) in $\le 2^{10.6294}\,U_{\mathrm{unit}}$ (prob $1$).
2. **Run gate (`p_floor = 0.95`):** Draw uniform $U_{\mathrm{gate}} \in [0, 2^{64})$. If
   $U_{\mathrm{gate}} \ge K_{\mathrm{gate}} = \lceil 0.3910\cdot 2^{64}/0.95\rceil =
   7,592,291,508,232,036,508$, output $\mathcal{O}$ in $\le 2^{66.0}\,U_{\mathrm{unit}}$; else open
   under meter $T_{\mathrm{run}} = 2^{128.0}\,U_{\mathrm{unit}}$.
3. **Reduction & Stages 1--4:** Compute $g_0 = \mathrm{pairing}(Q, P_0) \in G_T\setminus\{1\}$. Run
   deterministic Stages 1--3 (`d_ecm = 0`) over $H_{39}(y) = y^8 - 2y^6 - 3y^5 + 3y^4 + 3y^3 - 2y^2
   + 1$, solve $[M\mid S](v, u)^\top \equiv 0 \pmod r$ via Dense-$X$ BW, extract blinding $\gamma$,
   and pass `pre_stage4_validation_gate` (`RANK-BRIDGE.md` §4). Run two Stage-4 descents
   ($K_{\mathrm{retry}} = 229$ each, `ADAPTIVE.md`) for $L(g_0) \not\equiv 0$ and $L(z) \pmod r$,
   set $a \equiv L(z)L(g_0)^{-1} \pmod r$ and $P = [a]P_0 \in G_1$, verify $[r]P = \mathcal{O}$ and
   $\mathrm{pairing}(Q, P) = z$, and output $P$.

---

## Part A — Layer I: Unconditional Algebra, Emulated Kernels & 14-Row Ledger

1. **Field, tower & `W5a-Easy` (`audit_cm.py`, `verify_stages123.py`):** Dedekind--Kummer at $3, 13$
   proves $\mathcal{O}_{K_0} = \mathbb{Z}[y]$, $\Delta_{K_0} = 1,601,613$; Minkowski $7.9932 < 9$
   proves $h_{K_0} = 1$; 80d Fincke--Pohst (`114` pts: `6` $\mu_6$, `108` $> 1.0870$) + `15 / 15`
   cosets mod $13, 31$ prove unit index $1$ ($R_{K_0} = 1.1009585$). Polynomials $f(x) = x^9 - W_1
   x^6 + W_1 x^3 - W_1$ ($\deg 72$) and $g(x) = x^3 - u_{\mathrm{BLS}} W_1$ ($\deg 24$) have
   $C_{12}$ symmetry (`norm_disc_F = 1273`, $r$ unramified) and 1-power Witt SM mod $r^2$
   (`RANK-BRIDGE.md` §2). Graded-UFD + Block-Vandermonde (`RANK-BRIDGE.md` §3) proves $\det O_N(D,
   X) \not\equiv 0$ and $\det K_N(D, Z) \not\equiv 0$ unconditionally for dense $X$. `W5a-Easy`
   (`ADAPTIVE.md` §1) inverts on $C_N\setminus\{1\}$; Bareiss certifies `48D` LLL
   $48,627,882,330,707\text{ Ir}$, `16D` $1,256,869,788$ / $11,581,029,192\text{ Ir}$, `120 / 120`
   $D_{\mathrm{Vor}}$ cuts (`m_u_exact = 1`), Band-1 RAM $9,004,224,041,667,735,112\text{ B} <
   2^{63}\text{ B}$, and $q^{80}$ telescoping.
2. **All `33 / 33` ARMv8.7-A `+ls64` kernels (`verify_algebra_and_kernels.py`):** Live-emulated with
   cross-owner `LD64B`/`ST64B` traps: Stage-1/2 apply/scan $\le 1.26, 1.30\text{ Ir/hit}$, $\le
   0.1828\text{ Ir/B}$ (`u8` knapsack $253 \le 255$ at $780\text{b}$, $256$ at $788.8\text{b}$),
   61b NTT $42.75 / 144.0\text{ Ir}$ (`>= 6.61b` CRT headroom), SpMV $\le 6.40 / 20.25\text{
   Ir/nz}$, combine $228$, fold $456.0$, MAC9 $78.0$, Mont4/5 $157 / 262$, Bareiss $145\text{ Ir}$.
3. **14-Row Ledger (`evaluate_ledger_and_layer3_80d`, $U_{\mathrm{unit}} = 20,000\text{ Ir}$):**

| # | Ledger Row | Live ($\log_2 U$) | Charged ($\log_2 U$) | Share | Governing Parameters |
|---:|---|---:|---:|---:|---|
| 1 | `both_individual_logs_exp` | `105.384413` | **`105.3850`** | `92.259%` | $K_{\mathrm{retry}} = 229$, $\mathbb{E}[\mathrm{runs}] \le 60.718145$, $C_{\mathrm{boot},1} = 2^{97.197283}$, $D_{\mathrm{root},1} = 2^{97.682777}$ |
| 2 | `linear_algebra` | `100.8264` | **`100.8300`** | `3.925%` | Dense-$X$ BW $(32, 32)$, $N_{\mathrm{cap}} = 2,216,486,936,049,764$, $W_{\mathrm{row}} \le 24.57$ |
| 3 | `relation_collection` | `100.7756` | **`100.7806`** | `3.793%` | $(80.25, 79.75)$, $\mathrm{exc} = 0.11$, $V_{\mathrm{kept}} = 112.70$, $C_3 = 1.018769115$, $\mathrm{ipc} = 5.1200$ |
| 4 | `replay_a_tables` | `93.4047` | **`93.4247`** | `0.023%` | Polar Band-1 $[38.0, 55.5)$ ($\log_2 N_{b,\mathrm{kpsd}} = 57.7463$, $1.2603\text{ EiB}$) |
| 5 | `ecm_split_expected` | `85.4900` | **`85.5100`** | `<0.001%` | Deterministic Stage-2 Arch-A (`d_ecm = 0`) |
| 6 | `schirokauer_4col_crt` | `<= 84.2908` | **`84.2908`** | `<0.001%` | 4-column Witt--Frobenius maps mod $r^2$ |
| 7 | `pg_pf_product_trees` | `<= 77.5500` | **`77.5500`** | `<0.001%` | `leaf_11` 48b 2D-NTT3 product trees |
| 8 | `factor_base_roots_ideals` | `<= 72.6608` | **`72.6608`** | `<0.001%` | Degree-1 ideal orbits ($\log_2 U_p = 71.669597$) |
| 9 | `band_split` | `<= 71.3483` | **`71.3483`** | `<0.001%` | Cofactor triage & owner routing |
| 10 | `matrix_generator` | `70.1555` | **`70.1600`** | `<0.001%` | PM-Basis over 3D PFA $N_{\mathrm{pfa}} = 2^{32}\cdot 19\cdot 10177 = 830,487,761,256,448$ |
| 11 | `filtering_and_misc` | `<= 69.9332` | **`69.9332`** | `<0.001%` | Hall 2-core purge, $+6$ trim, `W24` SGE |
| 12 | `canonical_a_and_sort` | `<= 68.9146` | **`68.9146`** | `<0.001%` | $D_{\mathrm{Vor}}$ normalization & sort |
| 13 | `numerical_certificate` | `<= 32.9873` | **`32.9873`** | `<0.001%` | Volterra/Dickman & Pre-Stage-4 Gate |
| 14 | `verification` | `<= 10.6294` | **`10.6294`** | `<0.001%` | $[a]P_0 \in G_1$, $[r]P = \mathcal{O}$, `pairing(Q, P) == z` |

80-digit summation gives opened-run $\log_2 \sum_{i=1}^{14} W_i = 105.501235\dots \le 105.5013$ and
$$\mathbb{E}[W] \le 2^{66.0} + \frac{7,592,291,508,232,036,508}{2^{64}}\bigl(2^{105.5013} + 2^{66.0}\bigr) = 2^{104.220541\dots}\,U_{\mathrm{unit}} \le 2^{521103/5000} = 2^{104.220600}\,U_{\mathrm{unit}}.$$
**Memory & preprocessing:** `0` advice bits; peak cluster RAM $2^{89.6968}\text{ B} < 2^{90}\text{
B}$ (Stage 1 across $2^{27}$ owners + Band-1; Stage 3 across `262,258` shards is
$2^{80.4503}\text{ B}$); per-owner RAM $< 2^{64}\text{ B}$ ($16.0\text{ EiB}$): Stage 1
$6.4834\text{ EiB}$ (`1.2603 EiB` Band-1), Stage 3 $13.01189\text{ EiB}$, Stage 4 $\le
2^{62.9654}\text{ B} < 2^{63}\text{ B}$.

---

## Part B — Two-Layer Epistemic Separation & Inverted Sensitivity

### B.1 Layer II — Fixed-Instance Structural Premises on $(p, u_{\mathrm{BLS}})$

`pre_stage4_validation_gate` (`RANK-BRIDGE.md` §4) caps non-qualifying work at $\le
W_{\mathrm{S1..S3}}$, while cold success $\ge 0.39$ conditions on:

- **`H1`:** $V_{\mathrm{kept}} = 2^{112.70}$ yields $\ge 2^{68.485172}$ relations (`100M` T4
  $+0.11866\text{b}$ gross $3\text{-SE}$, $+0.05754\text{b}$ net above `700k` deficit `0.06112b`).
- **`H3` & `H4`:** `W24` SGE has $c_{\mathrm{live}} \le N_{\mathrm{cap}}$ (`7.476991x` `U33`), row
  density $\le$ `1.3233046e-06`$\,U_p$ (`7.214916x` `U33`), $0 / 24$ collapses,
  $\mathbb{Z}[\zeta_{12}]$ SGE dom (`537 < 540`), and $1 - h_{\mathrm{ret}} \ge 0.020000$ vs. `U33`
  $0.027274$ (`+36.37%`; `theta_f_LX = 0.31835`, `theta_g_LX = 0.47268`).
- **`H3-Rank`, `H-R`, `H-SM-Class`, `H-SM-Unit` (`RANK-BRIDGE.md` §§2--3):** $r \nmid h_{K_f}
  h_{K_g}$; $P_\chi\circ\lambda$ injective on $\overline{U}_{K_f}\oplus\overline{U}_{K_g}$;
  $\operatorname{rank}(M) = N$; and $\operatorname{rank}[M\mid S] = N + 3$ with $L(\gamma)
  \not\equiv 0 \pmod r$ (Dense-$X$ observability is unconditional in Layer I). Backed by oracle-free
  SGE+BW on $H_{39}$ $(L_{24}, K_0)$ (`56` train, $N = 8$, `12 / 12` unseen) and 2 two-sided 4-SM
  fields ($N = 32, 28$; `10 / 10` unseen each), plus 255b $\mathbb{F}_r$ checks (`40 / 40`
  `U25`/`U27`, `s1014` `3 -> 0`, `U27` $N = 36$, $N = 10$ dense-`10/10` vs. sparse-`0/5`).

### B.2 Layer III — Fresh-Coin Algorithmic Premises & Cold-Run Success

- **`H-EB1`, `H-Node-Work`, `H-ECM4` (`ADAPTIVE.md` §§2--3):** `48D L_24` gate (`BA = 4.0`,
  `2048/2048` + `512/512` in $[2269, 2369]\text{b}$, `260` 381b norms $\alpha = -2.4486\text{b}$,
  `14,596` norms `0.8177 > 0.2500`, `CF = 0.89898`) gives $\log_2 C_{\mathrm{boot},1} = 97.197283$;
  140-bin complete-ball DP ($R \le 88 \le 90$) gives $\log_2 D_{\mathrm{root},1} = 97.682777$ and
  $\epsilon_{\mathrm{ecm}} \le 0.0000016$.
- **`H5-PZ` (`ADAPTIVE.md` §§4--5):** Stopped-visit $Z = G(Q; F_*)/\Lambda_{\mathrm{an}}(Q)$ ($s \le
  80$, $\Lambda_{\min,24} = 300.29$) has $\mathbb{E}_w[Z] \ge 0.5000$ and
  $\operatorname{Var}_w(Z)/\mathbb{E}_w[Z]^2 \le 0.0450 + 1.2000/(0.5000\cdot 300.29)$, giving
  $q_{\mathrm{lb}} = 0.949672983$, $a_{\min} = 0.016066$, $s_K \ge 0.97549771$ ($K_{\mathrm{retry}}
  = 229$), and $s_{K,2} \ge 0.95099542$. Calibrated uniformly with the same ratio estimator across
  exact $\deg\text{-(72, 24)}$ $H_{39}$ data: `64` 381b balls (`32` ctrl + `32` `d1`, `37,461` vecs
  vs. unramified deg-1 Hurwitz baseline `p_an_both = 0.22418`), `150` 3-rung ($s = 1..12$) stopped
  trees (`292` visits, `127` empty, $q^{12}$ residual $0$, `6` witnesses on $u \in \{4, -5, -185,
  229\}$, monotonic 3-rung $Z = S/\Lambda_S$ contraction `0.03497 -> 0.03082 -> 0.02712`),
  unsaturated post-2-core Cohorts A--E (`511`-visit WLS `-0.0000522`), `240` `d1 + d2` + `240`
  `exp4`, `49` 4-seed orbits, and live ball descent (`528` pts). Extrapolating `H5-PZ` to 381b
  ($L_X = 70.0$, $s \le 80$) scale is an explicit, unresolved Mode-A hypothesis.

Non-Stage-4 coin failures ($p_{\mathrm{sm}} < 2^{-253}$, $p_{\mathrm{fold}} \le 6/(2^{128}-1)$,
$p_{\mathrm{bw}} \le 2^{-31.0456}$, $p_{\mathrm{wrap}} = 2^{-48}$, meter $1.1\cdot
2^{105.5013-128.0}$) total $p_{\mathrm{layer3}} \le$ `1.8606449e-07`, giving $p_{\mathrm{opened}}
\ge 0.950995 > 0.95$ and $p_{\mathrm{cold}} \ge 0.391409 > 0.3910 > 0.39$.

### B.3 Inverted Sensitivity Table (`20` Live $\deg\text{-(72, 24)}$ Slices)

| Regime | $m_0$ | $\tilde{c}$ | $K_{\mathrm{retry}}$ | $a_{\min}$ | Row 1 ($\log_2 U$) | Gated ($\log_2 U$) | Cold Succ |
|---|---:|---:|---:|---:|---:|---:|---:|
| Worst empirical point (`20` slices) | `0.6538` | `0.03497` | `229` | `0.039915` | `104.1077` | **`103.094100`** | `>= 0.411505` |
| Worst two-sided $95\%$ CI (`B = 1,000`) | `0.6299` | `0.04454` | `229` | `0.018860` | `105.1709` | **`104.024200`** | `>= 0.401062` |
| **Primary Billed `Claim 0`** | **`0.5000`** | **`0.0450`** | **`229`** | **`0.016066`** | **`105.3850`** | **`104.220600`** | **`>= 0.391409`** |

---

## Part C — Self-Contained Docker Verification Map (`<= 8.0s` on `linux/amd64`)

| Module | Live Verification on `{}` (`part="core"`) |
|---|---|
| `audit_cm.py` | `FAPI-2` ($z = 1 \mapsto \mathcal{O}$); $h_{K_0} = 1$, unit idx $1$; `W5a-Easy` + `512` Zero-BKZ; $H_{39}$ $(L_{24}, K_0)$ SGE+BW; live $\deg\text{-(72, 24)}$ ball descent; 80d ledger (`104.220600`, `521103/5000`). |
| `verify_algebra_and_kernels.py` | $H_{39}$ algebra, `FAPI-2` reduction, & `StrictArm64Emu` live execution + `owner_id` traps across `33 / 33` kernels (`KERNELS*.md`). |
| `verify_global_sm.py` | 255b $R_{\mathrm{BLS}}$ 4-Col Witt SM; `102`-pair Witt & neg controls; oracle-free two-sided 4-SM SGE+BW ($N=32, 28$; `10/10` unseen each). |
| `verify_stages123.py` | Stage-1 LP, `100M` T4, `u8` knapsack, NTT3, Stage-2 (`d_ecm = 0`); Stage-3 `U20..U33`, 255b $\mathbb{F}_r$ `U27` + dense/sparse ablation, 3D PFA, `pre_stage4_validation_gate`. |
| `verify_stage4.py` | Thinned Volterra/Dickman, Suyama-12 ECM, 140-bin Complete-Ball DP ($R \le 88$, $\Lambda_{\min,24} = 300.29$, Band-1 $< 2^{63}\text{ B}$), $S_{\det}=80$ root survival. |
| `verify_stage4_cohorts.py` | `VL-022` `48D` LLL + `H-EB1`, `16D` LLL, $D_{\mathrm{Vor}}$ `120/120` PD, $\mathcal{O}_{K_0}$-primitivity, `H5-PZ`, `64`-ball 381b Hurwitz + `150`-tree 3-rung ladder + `20`-slice bootstrap. |
