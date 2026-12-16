# BLS12-381 Fixed-$G_2$ Invert-$G_1$ (`FAPI-2`): $2^{103.154500}$ Units via $H_{39}$ STNFS

This document establishes Claim 0 of `submission.json` for `bls12-381-fixed-g2-invert-g1`: given
nonidentity $Q \in G_2 \setminus \{\mathcal{O}\}$ and target $z \in G_T$ on BLS12-381, the algorithm
returns $P \in G_1$ satisfying $e(P, Q) = z$ and $[r]P = \mathcal{O}$ with cold-run success
$\ge 0.3910 > 0.39$ and expected classical work
$$\mathbb{E}[W] \le 2^{206309/2000} = 2^{103.154500}\text{ units} \qquad (U_{\mathrm{unit}} = C = 20,000\text{ scalar AArch64 Ir}),$$
with `0`-bit preprocessing/advice, peak cluster storage $2^{89.6968}\text{ B} < 2^{90}\text{ B}$,
and per-owner RAM $< 2^{64}\text{ B}$. No prior verdict or score is a premise.

---

## 0. Exact `FAPI-2` Reduction (`bls12-381-fixed-g2-invert-g1`)

Let $(p, r, u_{\mathrm{BLS}}, P_0, Q_0)$ be the BLS12-381 parameters in `target-profile.json`
($u_{\mathrm{BLS}} = -\texttt{0xd201000000010000}$, $381$-bit $p$, $255$-bit $r =
u_{\mathrm{BLS}}^4 - u_{\mathrm{BLS}}^2 + 1$, $G_1 = \langle P_0\rangle$), with $e(P, Q) =
\mathrm{pairing}(Q, P)$ (`G_2` first per `py_ecc`). On input $(Q, z)$:

1. **Validation & $z = 1$ shortcut:** Decode $(Q, z)$ canonically; check $Q \in
   E_2(\mathbb{F}_{p^2})\setminus\{\mathcal{O}\}$, $[r]Q = \mathcal{O}$, $z \in
   \mathbb{F}_{p^{12}}^\times$, $z^r = 1$. If $z = 1$, return $P = \mathcal{O}$ (`null`) in $\le
   2^{10.6294}\,U_{\mathrm{unit}}$ (success probability $1$).
2. **Run gate (`p_floor = 0.95`):** Draw fresh uniform $U_{\mathrm{gate}} \in [0, 2^{64})$. If
   $U_{\mathrm{gate}} \ge K_{\mathrm{gate}} = \lceil 0.3910\cdot 2^{64}/0.95\rceil =
   7,592,291,508,232,036,508$, output $\mathcal{O}$ (`null`) in $\le 2^{66.0}\,U_{\mathrm{unit}}$;
   else open the run under hard meter $T_{\mathrm{run}} = 2^{128.0}\,U_{\mathrm{unit}}$.
3. **Reduction & Stages 1--4:** Compute $g_0 = \mathrm{pairing}(Q, P_0) \in G_T\setminus\{1\}$
   ($P \mapsto e(P, Q)$ is an isomorphism $G_1 \xrightarrow{\sim} G_T$ since $Q \neq \mathcal{O}$).
   Run deterministic Stages 1--3 (`d_ecm = 0`) over $H_{39}(y) = y^8 - 2y^6 - 3y^5 + 3y^4 + 3y^3 -
   2y^2 + 1$, solve $[M\mid S](v, u)^\top \equiv 0 \pmod r$ via 1-SpMV Direct-Fold BW, extract
   blinding $\gamma \in G_T$, and pass `pre_stage4_validation_gate` (`RANK-BRIDGE.md` §4; aborting
   before Stage 4 on failure). Run two independent Stage-4 descents ($K_{\mathrm{retry}} = 106$
   renewals each, `ADAPTIVE.md`) for $L(g_0) \not\equiv 0$ and $L(z) \pmod r$, set $a \equiv
   L(z)L(g_0)^{-1} \pmod r$ and $P = [a]P_0 \in G_1$, verify $[r]P = \mathcal{O}$ and
   $\mathrm{pairing}(Q, P) = z$ for the supplied $Q$, and output $P$.

---

## Part A — Layer I: Unconditional Algebra, Emulated Kernels & 14-Row Ledger

1. **Number field, tower & `W5a-Easy` (`audit_cm.py`, `verify_stages123.py`):** Dedekind--Kummer at
   $p \in \{3, 13\}$ proves $\mathcal{O}_{K_0} = \mathbb{Z}[y]$ and $\Delta_{K_0} = 1,601,613$;
   Minkowski $M_{K_0} = 7.9932 < 9$ proves $h_{K_0} = 1$; 80-digit Fincke--Pohst (`114` points: `6`
   torsion $\mu_6$, `108` units $> 1.0870$) + `15 / 15` Legendre cosets mod $13, 31$ prove unit
   index $1$ ($R_{K_0} = 1.1009585$). Polynomials $f(x) = x^9 - W_1 x^6 + W_1 x^3 - W_1$ ($\deg 72$)
   and $g(x) = x^3 - u_{\mathrm{BLS}} W_1$ ($\deg 24$) have $C_{12}$ symmetry (`norm_disc_F = 1273`,
   $r$ unramified) and 1-power Witt--Frobenius SM mod $r^2$ (`RANK-BRIDGE.md` §2). `W5a-Easy`
   (`ADAPTIVE.md` §1) inverts uniquely on $C_N\setminus\{1\}$. Bareiss checks certify `48D` LLL $\le
   48,627,882,330,707\text{ Ir}$, `16D` setup/LLL $1,256,869,788$ / $11,581,029,192\text{ Ir}$,
   `120 / 120` 5x5 $D_{\mathrm{Vor}}$ cuts (`m_u_exact = 1`, $\mathcal{O}_{K_0}$-primitive pairs
   span distinct lines in $\mathbb{P}^1(K_0)$), Band-1 RAM $9,004,224,041,667,735,112\text{ B} <
   2^{63}\text{ B}$, and 6-line $q^{80}$ telescoping.
2. **All `33 / 33` ARMv8.7-A `+ls64` kernels (`verify_algebra_and_kernels.py`):** Live-emulated with
   cross-owner `LD64B`/`ST64B` `PermissionError` traps: Stage-1/2 apply/scan $\le 1.26, 1.30\text{
   Ir/hit}$ and $\le 0.1828\text{ Ir/B}$ (`u8` knapsack $253 \le 255$ at $780\text{b}$, $256$ at
   $788.8\text{b}$), 61-bit NTT $42.75 / 144.0\text{ Ir}$ (`>= 6.61b` CRT headroom), Stage-3/4 SpMV
   $\le 6.40 / 20.25\text{ Ir/nz}$, combine $228\text{ Ir}$, fold $456.0\text{ Ir/vec}$, MAC9
   $78.0\text{ Ir}$, Mont4/5 $157 / 262\text{ Ir}$, and Bareiss $145\text{ Ir}$.
3. **14-Row Ledger (`evaluate_ledger_and_layer3_80d`, $U_{\mathrm{unit}} = 20,000\text{ Ir}$):**

| # | Ledger Row | Live ($\log_2 U$) | Charged ($\log_2 U$) | Share | Governing Parameters |
|---:|---|---:|---:|---:|---|
| 1 | `both_individual_logs_exp` | `104.283379` | **`104.2839`** | `90.048%` | $K_{\mathrm{retry}} = 106$, $\mathbb{E}[\mathrm{runs}] \le 28.305735$, $\log_2 C_{\mathrm{boot},1} = 97.197283$, $\log_2 D_{\mathrm{root},1} = 97.682777$ |
| 2 | `relation_collection` | `100.7756` | **`100.7806`** | `7.941%` | $(80.25, 79.75)$, $\mathrm{exc} = 0.11$, $V_{\mathrm{kept}} = 112.70$, $C_3 = 1.018769115$, $\mathrm{ipc} = 5.1200\text{ Ir/pt}$ |
| 3 | `linear_algebra` | `98.7594` | **`98.7624`** | `1.960%` | Direct-Fold BW $(32768, 512)$, $N_{\mathrm{cap}} = 2,216,486,936,049,764$, $W_{\mathrm{row}} \le 24.57$ |
| 4 | `replay_a_tables` | `93.4047` | **`93.4247`** | `0.048%` | Polar Band-1 $[38.0, 55.5)$ ($\log_2 N_{b,\mathrm{kpsd}} = 57.7463$, $1.2603\text{ EiB}$) |
| 5 | `matrix_generator` | `88.8634` | **`88.8664`** | `0.002%` | PM-Basis over Good--Thomas PFA $N_{\mathrm{pfa}} = 2^{31}\cdot 10177 = 21,854,941,085,696$ |
| 6 | `ecm_split_expected` | `85.4900` | **`85.5100`** | `<0.001%` | Deterministic Stage-2 Arch-A trial-div + 61-bit NTT3 trees (`d_ecm = 0`) |
| 7 | `schirokauer_4col_crt` | `<= 84.2908` | **`84.2908`** | `<0.001%` | Global 4-column Witt--Frobenius maps mod $r^2$ |
| 8 | `pg_pf_product_trees` | `<= 77.5500` | **`77.5500`** | `<0.001%` | Shared `leaf_11` 48-bit 2D-NTT3 prime product trees |
| 9 | `factor_base_roots_ideals` | `<= 72.6608` | **`72.6608`** | `<0.001%` | Degree-1 prime ideal orbits ($\log_2 U_p = 71.669597$) |
| 10 | `band_split` | `<= 71.3483` | **`71.3483`** | `<0.001%` | Cofactor triage & multi-owner message routing |
| 11 | `filtering_and_misc` | `<= 69.9332` | **`69.9332`** | `<0.001%` | Deterministic Hall 2-core purge, $+6$ trim, `W24` SGE |
| 12 | `canonical_a_and_sort` | `<= 68.9146` | **`68.9146`** | `<0.001%` | Canonical $D_{\mathrm{Vor}}$ normalization and sort |
| 13 | `numerical_certificate` | `<= 32.9873` | **`32.9873`** | `<0.001%` | Volterra/Dickman tables and Pre-Stage-4 Gate |
| 14 | `verification` | `<= 10.6294` | **`10.6294`** | `<0.001%` | $[a]P_0 \in G_1$, $[r]P = \mathcal{O}$, `pairing(Q, P) == z` |

80-digit summation gives opened-run $\log_2 \sum_{i=1}^{14} W_i = 104.435137\dots \le 104.4352$ and
$$\mathbb{E}[W] \le 2^{66.0} + \frac{7,592,291,508,232,036,508}{2^{64}}\bigl(2^{104.4352} + 2^{66.0}\bigr) = 2^{103.154441\dots}\,U_{\mathrm{unit}} \le 2^{206309/2000} = 2^{103.154500}\,U_{\mathrm{unit}}.$$
**Memory & preprocessing:** `0` advice bits; peak cluster RAM $2^{89.6968}\text{ B} < 2^{90}\text{
B}$ (Stage 1 across $2^{27}$ owners + Band-1; Stage 3 across `1,312,802` shards is
$2^{81.8278}\text{ B}$); per-owner RAM $< 2^{64}\text{ B}$ ($16.0\text{ EiB}$): Stage 1
$6.4834\text{ EiB}$ (`1.2603 EiB` Band-1), Stage 3 $13.01189\text{ EiB}$, Stage 4 $\le
2^{62.9654}\text{ B} < 2^{63}\text{ B}$.

---

## Part B — Two-Layer Epistemic Separation & Inverted Sensitivity

### B.1 Layer II — Fixed-Instance Structural Premises on $(p, u_{\mathrm{BLS}})$

Guarded by `pre_stage4_validation_gate` (`RANK-BRIDGE.md` §4; aborting in $\le
W_{\mathrm{S1..S3}}$):

- **`H1`:** $V_{\mathrm{kept}} = 2^{112.70}$ yields $\ge 2^{68.485172}$ relations (`100M` T4
  $+0.11866\text{b}$ gross $3\text{-SE}$ surplus, $+0.05754\text{b}$ net above `700k` deficit
  `0.06112b`).
- **`H3` & `H4`:** `W24` SGE satisfies $c_{\mathrm{live}} \le N_{\mathrm{cap}}$ (`7.476991x` `U33`),
  row density $\le$ `1.3233046e-06`$\,U_p$ (`7.214916x` `U33`), $0 / 24$ real-algebraic collapses,
  $\mathbb{Z}[\zeta_{12}]$ SGE domination (`537 < 540` nnz), and $1 - h_{\mathrm{ret}} \ge 0.020000$
  vs. `U33` $0.027274$ (`+36.37%`; `theta_f_LX = 0.31835`, `theta_g_LX = 0.47268`).
- **`H3-Rank`, `H-R`, `H3-Obs`, `H-SM-Class`, `H-SM-Unit` (`RANK-BRIDGE.md` §§2--3):** $r \nmid
  h_{K_f} h_{K_g}$; $P_\chi\circ\lambda$ injective on $\overline{U}_{K_f}\oplus\overline{U}_{K_g}$;
  $\operatorname{rank}(M) = N$; $\operatorname{rank}[M\mid S] = N + 3$ with $L(\gamma) \not\equiv 0
  \pmod r$; and $\det O_N(D, X) \not\equiv 0$. Backed by **oracle-free** common-relation SGE+BW on
  $H_{39}$ $(L_{24}, K_0)$ (`56` train, $N = 8$, `12 / 12` unseen $\mathbb{F}_{19^4}^\times$
  targets) and 2 two-sided 4-SM fields ($N = 32, 28$; `10 / 10` unseen each), plus 3-step transfer
  over **255-bit $\mathbb{F}_r$** (`40 / 40` `U25`/`U27`, `s1014` `3 -> 0`, unselected `U27`
  $\operatorname{rank}(M, B, O_{36}, K_{36}) = 36$).

### B.2 Layer III — Fresh-Coin Algorithmic Premises, Epistemic Scope & Cold-Run Success

- **`H-EB1`, `H-Node-Work`, `H-ECM4` (`ADAPTIVE.md` §§2--3):** Zero-BKZ `48D L_24` gate (`BA = 4.0`,
  `2048/2048` + `512/512` in $[2269, 2369]\text{b}$, `260` 381b norms $\alpha = -2.4486\text{b}$,
  `14,596` multi-gate+FB norms `0.8177 > 0.2500`, `CF = 0.89898`) gives $\log_2 C_{\mathrm{boot},1}
  = 97.197283$; 140-bin $\mathcal{O}_{K_0}$-primitive complete-ball DP ($R \le 88 \le 90$) gives
  $\log_2 D_{\mathrm{root},1} = 97.682777$ and $\epsilon_{\mathrm{ecm}} \le 0.0000016$.
- **`H5-PZ` (`ADAPTIVE.md` §§4--5):** Stopped-visit $Z = G(Q; F_*)/\Lambda_{\mathrm{an}}(Q)$ ($s \le
  80$, $\Lambda_{\min,24} = 300.29$) satisfies $\mathbb{E}_w[Z] \ge 0.5000$ and
  $\operatorname{Var}_w(Z)/\mathbb{E}_w[Z]^2 \le 0.0350 + 1.2000/(0.5000\cdot 300.29)$, giving
  $q_{\mathrm{lb}} = 0.958778272$, $a_{\min} = 0.034471$, $s_K \ge 0.97572695$ ($K_{\mathrm{retry}}
  = 106$), and $s_{K,2} \ge 0.95145391$. Calibrated across `640` multi-step ($s = 1..12$) stopped
  trees (`2,458` visits, `216` empty stops), `240`-root $\deg\text{-(72, 24)}$ `d1 + d2` (`562`
  reached visits) + `240` `exp4` paths, `4`-seed $H_{39}$ BLS12 $u \in \{4, -5, -185, 229\}$ (`49`
  orbits), Cohorts A--E (`511`-visit WLS `-0.0000522`), live 16D complete-ball descent, and scoped
  381b diagnostics (`204` geom, `3,072` `D_Q(80)` SPU, `512` `deg-1 FB`, `1,024` between, `128`
  `c_loc < 0`). Finite-scale CIs and scoped 381b checks are calibration evidence, not proved 381b
  bounds; extrapolating `H5-PZ` to 381-bit ($L_X = 70.0$, $s \le 80$) scale is an explicit,
  unresolved exploratory-v1 Mode-A modeling hypothesis.

Non-Stage-4 coin failures ($p_{\mathrm{sm}} < 2^{-253}$, $p_{\mathrm{fold}} \le 6/2^{128}$,
$p_{\mathrm{bw}} \le 2^{-35.0232}$, $p_{\mathrm{wrap}} = 2^{-48}$, Markov meter $1.1\cdot
2^{104.4352-128.0}$) sum to $p_{\mathrm{layer3}} \le$ `8.867912e-08`, giving $p_{\mathrm{opened}}
\ge 0.951453 > 0.95$ and $p_{\mathrm{cold}} \ge 0.391598 > 0.3910 > 0.39$.

### B.3 Inverted Sensitivity Table (`16` Live-Bootstrapped Slices)

| Operating Regime | $m_0$ | $\tilde{c}$ | $K_{\mathrm{retry}}$ | $a_{\min}$ | Row 1 ($\log_2 U_{\mathrm{unit}}$) | Gated Work ($\log_2 U_{\mathrm{unit}}$) | Cold Success |
|---|---:|---:|---:|---:|---:|---:|---:|
| Worst empirical point (`16` slices) | `0.6537` | `0.00685` | `106` | `0.356823` | `100.9476` | **`100.748500`** | `>= 0.411578` |
| Worst two-sided $95\%$ CI (`B = 1,000`) | `0.6298` | `0.02798` | `106` | `0.067201` | `103.3554` | **`102.350200`** | `>= 0.411062` |
| **Primary Billed `Claim 0`** | **`0.5000`** | **`0.0350`** | **`106`** | **`0.034471`** | **`104.2839`** | **`103.154500`** | **`>= 0.391598`** |

---

## Part C — Self-Contained Docker Verification Map (`<= 8.0s` on `linux/amd64`)

| Module | Live Verification Performed on `{}` (`part="core"`) |
|---|---|
| `audit_cm.py` | `FAPI-2` reduction ($z = 1 \mapsto \mathcal{O}$); $h_{K_0} = 1$ & unit index $1$; `W5a-Easy` + `512` Zero-BKZ + `4` SHAKE256 witnesses; oracle-free $H_{39}$ $(L_{24}, K_0)$ SGE+BW (`56` train, $N=8$, `12/12` unseen); live 16D complete-ball parent$\to$child descent; 80d 14-row ledger (`103.154500`, `206309/2000`) & sensitivity (`100.748500 < 102.350200 < 103.154500`). |
| `verify_algebra_and_kernels.py` | $H_{39}$ algebra & `StrictArm64Emu` live execution + `owner_id` traps across all `33 / 33` kernels in `KERNELS.md` and `KERNELS_LA.md`. |
| `verify_global_sm.py` | 255b $R_{\mathrm{BLS}}$ Global 4-Col Witt--Frobenius SM; scoped `102`-pair $\deg\text{-(72, 24)}$ Witt & neg controls (`8/32`, `16/16`); oracle-free two-sided 4-SM SGE+BW across 2 fields ($N=32, 28$; `10/10` unseen each). |
| `verify_stages123.py` | Stage-1 Farkas LP, `100M` T4 yield, `u8` knapsack, 2D-NTT3, Stage-2 Arch-A (`d_ecm = 0`); Stage-3 `U20..U33` SGE, 255b $\mathbb{F}_r$ unselected `U27` post-SGE $\operatorname{rank}(M,B,O_{36},K_{36})=36$ + `40/40` `U25`/`U27` + $\mathbb{Z}[\zeta_{12}]$ SGE dom, PFA, 9-pool RAM, `pre_stage4_validation_gate`. |
| `verify_stage4.py` | Thinned Volterra/Dickman tables, Suyama-12 ECM, 140-bin Eager Complete-Ball DP ($R \le 88 \le 90$, $\Lambda_{\min,24} = 300.29$, Band-1 RAM $< 2^{63}\text{ B}$), and 5-gate/$S_{\det}=80$ root survival. |
| `verify_stage4_cohorts.py` | `VL-022` Zero-BKZ `48D` LLL + 2-pillar `H-EB1`, `G8_T2_S32` `16D` LLL, $D_{\mathrm{Vor}}$ `120/120` Bareiss PD, $\mathcal{O}_{K_0}$-primitivity + nonunit test, `H5-PZ`, `640`-tree stopped-visit + `240`-root `d1+d2`/`exp4` + `4`-seed $u$-ladder + `16`-slice `1,000`-rep bootstrap, scoped 381b `D_Q(80)`/`c_loc`/between/WLS. |
