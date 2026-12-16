# BLS12-381 Fixed-$G_2$ Invert-$G_1$ (`FAPI-2`): $2^{102.796400}$ Units via $H_{39}$ STNFS

This document establishes Claim 0 of `submission.json` for `bls12-381-fixed-g2-invert-g1`: given
nonidentity $Q \in G_2 \setminus \{\mathcal{O}\}$ and $z \in G_T$ on BLS12-381, conditioned on the
Mode-A premises in Part B (with **no probabilistic run gate**), the algorithm outputs $P \in G_1$
($e(P, Q) = z$, $[r]P = \mathcal{O}$) with cold-run success $\ge 0.422564 > 0.39$ and expected
classical work
$$\mathbb{E}[W] \le 2^{256991/2500} = 2^{102.796400}\text{ units} \qquad (U_{\mathrm{unit}} = C = 20,000\text{ scalar AArch64 Ir}),$$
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
2. **Direct execution (no run gate):** Run directly under hard meter $T_{\mathrm{run}} =
   2^{128.0}\,U_{\mathrm{unit}}$ (wrapper $\le 2^{66.0}\,U_{\mathrm{unit}}$).
3. **Reduction & Stages 1--4:** Compute $g_0 = \mathrm{pairing}(Q, P_0) \in G_T\setminus\{1\}$. Run
   deterministic Stages 1--3 (`d_ecm = 0`) over $H_{39}(y) = y^8 - 2y^6 - 3y^5 + 3y^4 + 3y^3 - 2y^2
   + 1$, solve $[M\mid S](v, u)^\top \equiv 0 \pmod r$ via Dense-$X$ BW, extract blinding $\gamma$,
   and pass `pre_stage4_validation_gate` (`METHODS.md` §2). Execute $K = 5$ fully charged
   independent fresh-blinding Stage-4 attempts (`METHODS.md` §3) for each of $L(g_0) \not\equiv 0$
   and $L(z) \pmod r$, set $a \equiv L(z)L(g_0)^{-1} \pmod r$ and $P = [a]P_0 \in G_1$, verify
   $[r]P = \mathcal{O}$ and $\mathrm{pairing}(Q, P) = z$, and output $P$.

---

## Part A — Layer I: Unconditional Algebra, Emulated Kernels & 14-Row Ledger

1. **Algebra & deterministic bounds (`METHODS.md` §§1--3):** Dedekind--Kummer at $3, 13$ proves
   $\mathcal{O}_{K_0} = \mathbb{Z}[y]$, $\Delta_{K_0} = 1,601,613$; Minkowski $7.9932 < 9$ proves
   $h_{K_0} = 1$; 80d Fincke--Pohst (`114` pts) + `15/15` cosets prove unit index $1$ ($R_{K_0} =
   1.1009585$). Polynomials $(f, g)$ ($\deg 72, 24$) have $C_{12}$ symmetry (`norm_disc_F = 1273`),
   1-power Witt SM mod $r^2$, unconditional Graded-UFD + Block-Vandermonde Dense-$X$ observability
   (`METHODS.md` §1.3), `W5a-Easy` bijection on $C_N\setminus\{1\}$, certified Bareiss LLL (`48D`:
   $48,627,882,330,707$, `16D`: $1,256,869,788$ / $11,581,029,192\text{ Ir}$), `120/120`
   $D_{\mathrm{Vor}}$ cuts (`m_u_exact = 1`), projective resultant quotient $\Delta_{vw} \le
   O(R^{16})$, and Band-1 RAM $9,004,224,041,667,735,112\text{ B} < 2^{63}\text{ B}$.
2. **All `33/33` ARMv8.7-A `+ls64` kernels (`verify_algebra_and_kernels.py`):** Live-emulated with
   cross-owner `LD64B`/`ST64B` traps: Stage-1/2 apply/scan $\le 1.26, 1.30\text{ Ir/hit}$, $\le
   0.1828\text{ Ir/B}$ (`u8` knapsack $253 \le 255$ at $780\text{b}$, $256$ at $788.8\text{b}$), 61b
   NTT $42.75 / 144.0\text{ Ir}$ (`>= 6.61b` CRT headroom), SpMV $\le 6.40 / 20.25\text{ Ir/nz}$,
   combine $228$, fold $456.0$, MAC9 $78.0$, Mont4/5 $157 / 262$, Bareiss $145\text{ Ir}$.
3. **14-Row Zero-Gate Ledger (`evaluate_ledger_and_layer3_80d`, $U_{\mathrm{unit}} = 20,000$):**

| # | Ledger Row | Live ($\log_2 U$) | Charged ($\log_2 U$) | Share | Governing Parameters |
|---:|---|---:|---:|---:|---|
| 1 | `both_individual_logs_exp` | `101.782285` | **`101.7828`** | `49.531%` | $K = 5$ fully charged attempts/log, $C_{\mathrm{boot},1} = 2^{97.197283}$, $D_{\mathrm{root},1} = 2^{97.682777}$ |
| 2 | `linear_algebra` | `100.8264` | **`100.8300`** | `25.589%` | Dense-$X$ BW $(32, 32)$, $N_{\mathrm{cap}} = 2,216,486,936,049,764$, $W_{\mathrm{row}} \le 24.57$ |
| 3 | `relation_collection` | `100.7756` | **`100.7806`** | `24.728%` | $(80.25, 79.75)$, $\mathrm{exc} = 0.11$, $V_{\mathrm{kept}} = 112.70$, $C_3 = 1.018769115$, $\mathrm{ipc} = 5.1200$ |
| 4 | `replay_a_tables` | `93.4047` | **`93.4247`** | `0.151%` | Polar Band-1 $[38.0, 55.5)$ ($\log_2 N_{b,\mathrm{kpsd}} = 57.7463$, $1.2603\text{ EiB}$) |
| 5 | `ecm_split_expected` | `85.4900` | **`85.5100`** | `0.001%` | Deterministic Stage-2 Arch-A (`d_ecm = 0`) |
| 6 | `schirokauer_4col_crt` | `<= 84.2908` | **`84.2908`** | `<0.001%` | 4-column Witt--Frobenius maps mod $r^2$ |
| 7 | `pg_pf_product_trees` | `<= 77.5500` | **`77.5500`** | `<0.001%` | `leaf_11` 48b 2D-NTT3 product trees |
| 8 | `factor_base_roots_ideals` | `<= 72.6608` | **`72.6608`** | `<0.001%` | Degree-1 ideal orbits ($\log_2 U_p = 71.669597$) |
| 9 | `band_split` | `<= 71.3483` | **`71.3483`** | `<0.001%` | Cofactor triage & owner routing |
| 10 | `matrix_generator` | `70.1555` | **`70.1600`** | `<0.001%` | PM-Basis over 3D PFA $N_{\mathrm{pfa}} = 2^{32}\cdot 19\cdot 10177 = 830,487,761,256,448$ |
| 11 | `filtering_and_misc` | `<= 69.9332` | **`69.9332`** | `<0.001%` | Hall 2-core purge, $+6$ trim, `W24` SGE |
| 12 | `canonical_a_and_sort` | `<= 68.9146` | **`68.9146`** | `<0.001%` | $D_{\mathrm{Vor}}$ normalization & sort |
| 13 | `numerical_certificate` | `<= 32.9873` | **`32.9873`** | `<0.001%` | Volterra/Dickman & Pre-Stage-4 Gate |
| 14 | `verification` | `<= 10.6294` | **`10.6294`** | `<0.001%` | $[a]P_0 \in G_1$, $[r]P = \mathcal{O}$, `pairing(Q, P) == z` |

80-digit summation (including $2^{66.0}\,U_{\mathrm{unit}}$ wrapper, zero run gate) gives:
$$\mathbb{E}[W] \le \sum_{i=1}^{14} W_i + 2^{66.0} = 2^{102.796392\dots}\,U_{\mathrm{unit}} \le 2^{256991/2500} = 2^{102.796400}\,U_{\mathrm{unit}}.$$
**Memory & preprocessing:** `0` advice bits; peak cluster RAM $2^{89.6968}\text{ B} < 2^{90}\text{
B}$ (Stage 3 across `262,258` shards: $2^{80.4503}\text{ B}$); per-owner RAM $< 2^{64}\text{ B}$:
Stage 1 $6.4834\text{ EiB}$, Stage 3 $13.01189\text{ EiB}$, Stage 4 $\le 2^{62.9654}\text{ B}$.

---

## Part B — Mode-A Premises, Epistemic Separation & Sensitivity

Both Claim-0 bounds condition on §§B.1--B.2 (`pre_stage4_validation_gate` caps aborting head-stage
states at $\le W_{\mathrm{S1..S3}}$ before Stage 4 opens; $T_{\mathrm{run}} = 2^{128.0}\,U$).
Because all $K = 5$ attempts per log are fully charged up front, **expected work `102.796400` does
not depend on `H5-Block5`**.

### B.1 Layer II — Fixed-Instance Structural Premises on $(p, u_{\mathrm{BLS}})$

- **`H1`:** $V_{\mathrm{kept}} = 2^{112.70}$ yields $\ge 2^{68.485172}$ relations (`100M` T4
  $+0.11866\text{b}$ gross $3\text{-SE}$, $+0.05754\text{b}$ net above `700k` deficit `0.06112b`).
- **`H3` & `H4` ($1/16$-Bit Encounter-Weighted Volterra Gate, `METHODS.md` §§1--2):** `W24` SGE has
  $c_{\mathrm{live}} \le N_{\mathrm{cap}}$ (`7.476991x` `U33`), row density $\le$ `1.3233046e-06`$\,U_p$
  (`7.214916x` `U33`), $0/24$ collapses, and $\mathbb{Z}[\zeta_{12}]$ dom (`537 < 540`). Premise
  `H4` states global 2-core survival $1 - h_{\mathrm{ret}} \ge 0.020000$ (`U33` $0.027274$) and
  $1/N\mathfrak{p}$-weighted $1/16$-bit Volterra cellwise retention $\hat{\theta}_j \ge
  \theta_{\mathrm{req}}(j) = C_{16}\theta_{\mathrm{lo}}(t_j)/(1 + (C_{16}-1)\theta_{\mathrm{lo}}(t_j))$
  ($C_{16} = 2^{1/16}$) on every occupied cell $I_j = (2^{(j-1)/16}, 2^{j/16}]$, backed by `25`
  independent `coupled_2d_np` 2-core runs across `U20..U28` (`20/20` pass on `U22..U28`, including
  `5/5` blind holdout `U28` on `93` $f$-cells + `100` $g$-cells with `min_den = [100, 19]`, verified
  live in `pre_stage4_validation_gate`, plus `142`-cell $H_{39}$ cross-check and synthetic gate
  unit tests).
- **`H3-Rank`, `H-R`, `H-SM-Class`, `H-SM-Unit` (`METHODS.md` §1):** $r \nmid h_{K_f} h_{K_g}$,
  $P_\chi\circ\lambda$ injective on $\overline{U}_{K_f}\oplus\overline{U}_{K_g}$, $\operatorname{rank}(M)
  = N$, $\operatorname{rank}[M\mid S] = N + 3$, $L(\gamma) \not\equiv 0 \pmod r$ (Dense-$X$
  observability is unconditional in Layer I, proved in `METHODS.md` §1.3).

### B.2 Layer III — Fresh-Coin Algorithmic Premises & Cold-Run Success

- **`H-EB1`, `H-Node-Work`, `H-ECM4` (`METHODS.md` §3):** `48D L_24` gate (`BA = 4.0`, `CF =
  0.89898`) gives $\log_2 C_{\mathrm{boot},1} = 97.197283$; 140-bin complete-ball DP ($R \le 88$,
  $\Lambda_{\min,24} = 300.29$) gives $\log_2 D_{\mathrm{root},1} = 97.682777$ and $\epsilon_{\mathrm{ecm}}
  \le 0.0000016$.
- **`H5-Block5` (`METHODS.md` §4):** Each fresh-blinding Stage-4 attempt against $F_*$ fails with
  probability $p_{\mathrm{attempt}}(F_*) \le 0.78$, so `K = 5` independent attempts per log fail
  with probability $p_{\mathrm{block},5}(F_*) \le 0.28871744$, giving 2-log union-bound Stage-4
  success $s_{K,2} \ge 0.42256512$. Calibrated directly across `49` disjoint `5`-attempt blocks
  (`0 / 49` block failures: `0/16` `Boot80_qual`, `0/24` `L_2core_120`, `0/9` `A_bfs48`; exact 95%
  CP $U(0, 49) = 0.059306 \ll 0.28871744$; single-tree CP `0/80 -> 0.036754`, `0/48 -> 0.060503`,
  `3/120 -> 0.063344`), plus `Boot80`/`Ext48` (`qual/ext = 1.0316`) and 381b diagnostics (`12`
  extracted feasibility roots, `56` weighted pairs `C_large_weighted = 3.68e-07`). Extrapolating
  `H5-Block5` to 381b ($L_X = 70.0$, $s \le 80$) remains an explicit, unresolved Mode-A hypothesis.

Non-Stage-4 coin failures total $p_{\mathrm{layer3}} \le$ `2.90e-08`, giving cold-run success
$p_{\mathrm{cold}} \ge 0.422564 > 0.39$.

### B.3 Work-Invariance & Success Sensitivity (`part="sensitivity"`)

| Regime | $K$ | $p_{\mathrm{attempt}}$ | $p_{\mathrm{block},K}$ | Row 1 ($\log_2 U$) | Cold Work ($\log_2 U$) | Cold Succ |
|---|---:|---:|---:|---:|---:|---:|
| Empirical (`L_2core_120` `3/120`) | `5` | `0.0250` | `0.00000001` | `101.7828` | **`102.796400`** | `>= 0.999999` |
| Worst tree 95% CP (`3/120`) | `5` | `0.0634` | `0.00000103` | `101.7828` | **`102.796400`** | `>= 0.999997` |
| Mid cushion (`p = 0.50`) | `5` | `0.5000` | `0.03125000` | `101.7828` | **`102.796400`** | `>= 0.937499` |
| **Primary Billed `Claim 0`** | **`5`** | **`0.7800`** | **`0.28871744`** | **`101.7828`** | **`102.796400`** | **`>= 0.422564`** |

---

## Part C — Docker Audit Map (`linux/amd64`)

| Module | Live Checks on `{}` (`part="core"`) |
|---|---|
| `audit_cm.py` | `FAPI-2`; $h_{K_0}=1$, unit idx $1$; `W5a-Easy` + `512` LLL; $(L_{24}, K_0)$ SGE+BW; ball descent; 80d ledger (`102.796400`). |
| `verify_algebra_and_kernels.py` | $H_{39}$ algebra, `FAPI-2` reduction, `StrictArm64Emu` (`allow_ls64=False` default) on `33/33` kernels (`KERNELS*.md`). |
| `verify_global_sm.py` | 255b $R_{\mathrm{BLS}}$ Witt SM; `102`-pair Witt & neg controls; 2-field 4-SM SGE+BW ($N=32, 28$; `10/10` unseen). |
| `verify_stages123.py` | Stage-1/2 (`100M` T4, `d_ecm=0`); Stage-3 `U20..U33`, `25`-run `H4` `U20..U28` ladder + live `U28` gate, 255b `U27`, PFA. |
| `verify_stage4.py` | Volterra/Dickman (`_th_lo_cells`, `_volterra_r_lo`), ECM, 140-bin Complete-Ball DP ($R \le 88$), `K = 5` `H5-Block5`. |
| `verify_stage4_cohorts.py` | `48D`/`16D` LLL + `H-EB1`, $D_{\mathrm{Vor}}$ `120/120` PD, `120`-tree 2-core ladder + cohorts + 381b checks. |
| `verify_stage4_v7.py` | `48D L_24` norm + `Boot80`/`Ext48`, `0/49` disjoint 5-attempt block CP95, `12` 381b roots, `56` weighted pairs. |
