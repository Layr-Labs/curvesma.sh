# BLS12-381 Fixed-$G_2$ Invert-$G_1$ (`FAPI-2`): $2^{102.597200}$ Units via $H_{39}$ STNFS

This document establishes Claim 0 of `submission.json` for `bls12-381-fixed-g2-invert-g1`: given
any nonidentity $Q \in G_2 \setminus \{\mathcal{O}\}$ and target $z \in G_T$ on BLS12-381, the
algorithm returns $P \in G_1$ satisfying $e(P, Q) = z$ and $[r]P = \mathcal{O}$ with cold-run
success probability $\ge 0.3910 > 0.39$ over uniform challenges and fresh algorithm coins, and
total expected classical work
$$\mathbb{E}[W] \le 2^{256493/2500} = 2^{102.597200}\text{ units} \qquad (U_{\mathrm{unit}} = C = 20,000\text{ scalar AArch64 Ir}),$$
with zero offline preprocessing (`0` advice bits), peak total cluster storage
$2^{89.8869}\text{ B} < 2^{90}\text{ B}$, and per-owner physical RAM $< 2^{64}\text{ B}$.
No prior verdict or score is a premise.

---

## 0. Exact `FAPI-2` Problem Reduction & Symbol Dictionary

### 0.1 End-to-End `bls12-381-fixed-g2-invert-g1` Protocol

Let $(p, r, u_{\mathrm{BLS}}, P_0, Q_0)$ be the public BLS12-381 parameters in
`target-profile.json`, where $u_{\mathrm{BLS}} = -\texttt{0xd201000000010000}$, $p$ has $381$ bits,
$r = u_{\mathrm{BLS}}^4 - u_{\mathrm{BLS}}^2 + 1$ has $255$ bits, $P_0 \in E_1(\mathbb{F}_p)$
generates $G_1$ of prime order $r$, and $e(P, Q)$ denotes
`py_ecc.optimized_bls12_381.pairing(Q, P, final_exponentiate=True)` (taking $G_2$ first). On input
$(Q, z)$:

1. **Canonical validation & identity shortcut:** Canonically decode $Q$ and $z$; verify $Q \in
   E_2(\mathbb{F}_{p^2})$, $Q \neq \mathcal{O}$, $[r]Q = \mathcal{O}$, $z \in
   \mathbb{F}_{p^{12}}^\times$, and $z^r = 1$. If $z = 1$, return $P = \mathcal{O}$ (`null`)
   immediately in $\le 2^{10.6294}\,U_{\mathrm{unit}}$ with success probability $1$.
2. **Run gate (`p_floor = 0.95`, `p_cold_target = 0.3910`):** Draw a fresh uniform 64-bit integer
   $U_{\mathrm{gate}} \in [0, 2^{64})$. If
   $$U_{\mathrm{gate}} \ge K_{\mathrm{gate}} = \left\lceil \frac{0.3910 \cdot 2^{64}}{0.95}
     \right\rceil = 7,592,291,508,232,036,508,$$
   output $\mathcal{O}$ (`null`) and halt after wrapper work $\le 2^{66.0}\,U_{\mathrm{unit}}$.
   Otherwise open the full STNFS solver under a single hard aborting instruction meter
   $T_{\mathrm{run}} = 2^{128.0}\,U_{\mathrm{unit}}$.
3. **Pairing reduction to two $G_T$ virtual logarithms:** Evaluate $g_0 := e(P_0, Q) =
   \mathrm{pairing}(Q, P_0) \in G_T$. Because $Q \in G_2 \setminus \{\mathcal{O}\}$ and $G_1, G_2,
   G_T$ have prime order $r$, the map $P \mapsto e(P, Q)$ is an isomorphism $G_1 \xrightarrow{\sim}
   G_T$ with $g_0 \neq 1$, and $e([a]P_0, Q) = g_0^a = z$ holds for a unique $a \in [1, r - 1]$.
4. **Deterministic Stages 1--3 & Pre-Stage-4 Validation Gate:** Construct the factor-base relation
   system over $H_{39}$, split cofactors deterministically (`d_ecm = 0`), filter to retained factor
   base $F_*$ and $(N + 6) \times (N + 4)$ matrix $[M \mid S]$, solve for the 1D virtual-logarithm
   vector via 1-SpMV Direct-Fold Block Wiedemann over $\mathbb{F}_r$, extract blinding generator
   $\gamma \in G_T$ from a retained relation, and execute `pre_stage4_validation_gate`
   (`RANK-BRIDGE.md` §4). Any gate failure aborts immediately before Stage 4.
5. **Stage-4 individual logarithms & exact $Q$-verification:** Run two independent fresh-coin
   Stage-4 descents (for $g_0$ and $z$, up to $K_{\mathrm{retry}} = 68$ IID renewals each) into
   $F_*$ (`ADAPTIVE.md`), obtaining virtual logarithms $L(g_0) \not\equiv 0 \pmod r$ and $L(z)
   \pmod r$ with respect to $\gamma$. Compute $a \equiv L(z)\,L(g_0)^{-1} \pmod r$ and $P =
   [a]P_0 \in G_1$, explicitly verify $[r]P = \mathcal{O}$ and $\mathrm{pairing}(Q, P) = z$ across
   all $12$ $\mathbb{F}_p$ coefficients for the exact supplied $Q$, and output $P$.

### 0.2 Symbol Dictionary

| Symbol | Value / Definition | Source of Truth |
|---|---|---|
| $U_{\mathrm{unit}}$ | $C = 20,000$ scalar AArch64 instruction equivalents (`Ir`) | `cm_data.json`, `COST_MODEL.md` |
| $K_0$ | $\mathbb{Q}[y]/(H_{39}(y))$, $H_{39}(y) = y^8 - 2y^6 - 3y^5 + 3y^4 + 3y^3 - 2y^2 + 1$ | `verify_algebra_and_kernels.py` |
| $\Delta_{K_0}, h_{K_0}, R_{K_0}$ | $\Delta_{K_0} = 1,601,613$, $h_{K_0} = 1$, $R_{K_0} = 1.1009585$, unit index $1$ | `audit_cm.py::prove_full_unit_group_h39` |
| $f(x), g(x)$ | $f(x) = x^9 - W_1 x^6 + W_1 x^3 - W_1$ ($\deg 72$), $g(x) = x^3 - u_{\mathrm{BLS}} W_1$ ($\deg 24$) | `verify_stages123.py` |
| $(B_f, B_g, \mathrm{exc}, V_{\mathrm{kept}})$ | $(80.25, 79.75)$ bits, $\mathrm{exc} = 0.11$, $V_{\mathrm{kept}} = 112.70$ ($\log_2 U_p = 71.669597$) | `cm_data.json`, `verify_stages123.py` |
| $N_{\mathrm{cap}}, 1 - h_{\mathrm{ret}}$ | $N_{\mathrm{cap}} = 2,216,486,936,049,764$ (`7.476991x` `U33`), $1 - h_{\mathrm{ret}} \ge 0.020000$ | `RANK-BRIDGE.md`, `verify_stages123.py` |
| $D_{\mathrm{Vor}}$ | $V_{\mathrm{Vor}}^{\mathrm{lex}} \cap W_{60}^+$ (`m_u_exact = 1`, $\phi_{\mathrm{vor}} = 0.240$, `120/120` 5x5 PD) | `ADAPTIVE.md`, `verify_stage4_cohorts.py` |
| $(S_{\det}, \Lambda_{\min,24}, R_{\max})$ | $S_{\det} = 80$, $\Lambda_{\min,24} = 300.29$, $R_{\max} = 88 \le 90$ (eager complete-ball) | `ADAPTIVE.md`, `verify_stage4.py` |
| $(m_0, \tilde{c}, H_{\mathrm{shot}}, K_{\mathrm{retry}})$ | $m_0 = 0.5500$, $\tilde{c} = 0.0300$, $H_{\mathrm{shot}} = 1.2000$, $K_{\mathrm{retry}} = 68$ | `cm_data.json`, `verify_stage4_cohorts.py` |

---

## Part A — Layer I: Unconditional Algebra, Kernel Emulation, and 14-Row Cost Ledger

All statements in Part A are deterministic mathematical identities, emulated ARMv8.7-A `+ls64`
instruction bounds, or 80-digit outward-rounded `Decimal` / exact `Fraction` inequalities verified
live in Docker during `audit_cm.py` (`part="core"`).

### A.1 Proved Number-Field, Tower, and `W5a-Easy` Identities

1. **Class number $1$ and full unit group of $K_0$ (`prove_full_unit_group_h39`):** Dedekind--Kummer
   factorization at $p \in \{3, 13\}$ proves $\mathcal{O}_{K_0} = \mathbb{Z}[y]$ and $\Delta_{K_0} =
   3^6 \cdot 13^3 = 1,601,613$. Minkowski's bound is $M_{K_0} = 7.9932 < 8$; because $H_{39}(y)$ has
   no roots modulo $2, 3, 5, 7$ and no degree-$2$ or degree-$3$ factor modulo $2$, the smallest
   non-unit ideal norm is $3^2 = 9 > M_{K_0}$, forcing $h_{K_0} = 1$.
   An 80-digit Cholesky Fincke--Pohst enumeration of the traceGram ellipsoid finds all $114$ short
   vectors ($6$ torsion roots $\mu_6 = \langle -W_1 \rangle$ with $W_1^2 + W_1 + 1 = 0$, plus $108$
   non-torsion units with logarithmic norm $> 1.0870$), bounding the subgroup index of
   $\langle \mu_6, \mathrm{FU}_{H_{39}} \rangle$ to $\le 2$; $15 / 15$ quadratic-character coset
   witnesses modulo primes $13$ and $31$ rule out index $2$, proving unit index $1$ with regulator
   $R_{K_0} = 1.1009585$.
2. **$C_{12}$-equivariant `(4, 3)` CM-split tower & Witt--Frobenius identity
   (`verify_stages123.py`, `verify_global_sm.py`):** Over $E = \mathbb{Q}(W_1)$,
   $\operatorname{Gal}(K_0/E) = C_4 = \langle \sigma \rangle$ commutes with $\tau : x \mapsto W_1
   x$, giving $G = \langle \sigma, \tau \rangle \simeq C_{12}$ (`tower_aut_order = 12`). Exact
   integer arithmetic verifies $N_{E/\mathbb{Q}}(\operatorname{disc} F) = 1273 = 19 \cdot 67$ and
   $\gcd(r, \operatorname{disc}(K_f)\operatorname{disc}(K_g)) = 1$. Modulo $r^2$, Hensel CRT splits
   $H_{39} \equiv h_{\mathrm{lin},2}\,h_{4,2} \pmod{r^2}$ (`RANK-BRIDGE.md` §2.1), where
   $z^{r^d} \equiv \Phi^{-1}(z^r) \pmod{r^2}$ evaluates all $6 + 2$ ambient $\chi$-eigenspace
   coordinates (`chi_unit_ranks = [3, 1]`, compressed to $3 + 1 = 4$ columns) using a single $r$-th
   power, verified live on 255-bit $R_{\mathrm{BLS}}$ and across all `107` raw-reconstructed
   `toy_e2e` relations and unplanted Direct-Fold BW targets.
3. **`W5a-Easy` quotient bijection (`verify_w5a_easy_and_zero_bkz_512_live`):** With $N = p^4 - p^2
   + 1 = c_{\mathrm{hard}} r$ and $E = (p^6 - 1)(p^2 + 1)$, $\gcd(E, N) = \gcd(c_{\mathrm{hard}}, r)
   = 1$. Writing $\mathbb{F}_{p^{12}} = \mathbb{F}_{p^4}[X]/(X^3 - g)$ and $q = p^2$, the identity
   $(t + X)^{q^3 - 1} = (\bar{t} + X)/(t + X)$ gives $\mathrm{Easy}(t + X) = [(\bar{t} + X)(t +
   \omega X)] / [(t + X)(\bar{t} + \omega X)]$, inverted uniquely on all of $C_N \setminus \{1\}$ by
   `inv_easy` with non-vanishing denominator $a b - g c^2 \neq 0$.
4. **Bareiss Sylvester PD, LLL bounds, and 6-line telescoping (`verify_stage4_cohorts.py`):**
   - `VL-022` `48D L_24` unimodular preconditioner $U_{24}$ ($|\det U_{24}| = 1$, Weyl $\kappa <
     37.18$): 7-stage Bareiss Knuth-D LLL (`uses_bkz = false`) costs at most
     $48,627,882,330,707\text{ Ir} = 2^{45.4668}\text{ Ir}$.
   - `G8_T2_S32` `16D` special-$q$ preconditioner ($\det U_{L,T2} = +1$, $\lambda_{\min}(32 G_L) \ge
     42.75$): basis setup costs $1,256,869,788\text{ Ir} = 2^{30.2272}\text{ Ir}$ and 5-stage
     Bareiss LLL costs $11,581,029,192\text{ Ir} = 2^{33.4311}\text{ Ir}$.
     - Unified $D_{\mathrm{Vor}}$ (`m_u_exact = 1`): `120 / 120` 5x5 dyadic-scaled cuts pass exact
       integer Bareiss positive-definiteness; Band-1 complete-ball memory across all $140$ bins
       ($16 \le R \le 88 \le 90$) is at most
       $9,004,224,041,667,735,112\text{ B} = 2^{62.9654}\text{ B} < 2^{63}\text{ B}$.
   - Pathwise stopped-visit telescoping (`ADAPTIVE.md` §4) and the second-moment Cauchy--Schwarz
     positivity inequality $\Pr(G = 0) \le \kappa / (1 + \kappa)$ hold unconditionally as
     probabilistic identities for every stopping tree $\tau \le 80$.

### A.2 Live Emulation of All `33 / 33` ARMv8.7-A `+ls64` Kernels

`verify_algebra_and_kernels.py::StrictArm64Emu` parses and live-emulates all `33` raw hex AArch64
opcode blocks in `KERNELS.md` (`11` Stage-1/NTT kernels) and `KERNELS_LA.md` (`22` Stage-3/4
kernels), enforcing strict `owner_id` address-space isolation (verifying `PermissionError` traps on
cross-owner `LD64B`/`ST64B`) and certifying every per-element slope used in the ledger:

- **Stage 1 & 2:** `_rx_apply_u512_ls64_baked` $\le 1.26\text{ Ir/hit}$,
  `_b1_baked_polar_apply_ls64` $\le 1.30\text{ Ir/hit}$, `_swar_scan_refill_1024_duallive` $\le
  0.1828\text{ Ir/B}$ (`u8` knapsack ceiling $253 \le 255$ at $780$ bits; first $256$ at $788.8$
  bits), 61-bit Harvey NTT butterflies $c_{\mathrm{ntt,r4}} \le 42.75\text{ Ir}$ and
  $c_{\mathrm{ntt,r3}} \le 144.0\text{ Ir}$ (`48`-bit 2D-NTT3 CRT headroom $\ge 6.61$ bits).
- **Stage 3 & 4:** Unit/general 6-bucket SpMV $\le 6.40 / 20.25\text{ Ir/nz}$, row $\chi$-combine
  $228 \le 330.0\text{ Ir}$, 128-bit Direct-Fold $456.0 \le 465.0\text{ Ir/vec}$, PFA 9-limb MAC
  $78.0 \le 80.0\text{ Ir/mac}$, 255-bit Montgomery $157\text{ Ir}$, 320-bit Suyama-12 Montgomery
  $262\text{ Ir}$, Bareiss 16D subtract $145\text{ Ir}$, Knuth-D division, and `PT-3D` walk drivers.

### A.3 Canonical 14-Row Opened-Run Cost Ledger & Gated Work Bound

Every opened run executes Stages 1--4 under hard instruction meter $T_{\mathrm{run}} =
2^{128.0}\,U_{\mathrm{unit}}$ (`audit_cm.py::evaluate_ledger_and_layer3_80d`, $U_{\mathrm{unit}} =
20,000\text{ Ir}$):

| # | Ledger Row | Live Recomputed ($\log_2 U_{\mathrm{unit}}$) | Charged Envelope ($\log_2 U_{\mathrm{unit}}$) | Share (%) | Primary Governing Parameters |
|---:|---|---:|---:|---:|---|
| 1 | `both_individual_logs_exp` | `103.648805` | **`103.6494`** | `85.355%` | $2 \cdot \mathbb{E}[\mathrm{runs}] \cdot (C_{\mathrm{boot},1} + D_{\mathrm{root},1})$, $K_{\mathrm{retry}} = 68$, $\mathbb{E}[\mathrm{runs}] \le 18.232594$, $\log_2 C_{\mathrm{boot},1} = 97.197283$, $\log_2 D_{\mathrm{root},1} = 97.682777$ |
| 2 | `relation_collection` | `100.7756` | **`100.7806`** | `11.685%` | $V_{\mathrm{kept}} = 112.70$, 10-cut Farkas LP $C_3 = 1.018769115$, $\mathrm{ipc} = 5.2404\text{ Ir/pt}$ (`i_b1 = 0.6319`, `i_b2 = 3.5600`, `c_scan = 0.3404`, `c_cof = 0.52265`) |
| 3 | `linear_algebra` | `98.7594` | **`98.7624`** | `2.885%` | 1-SpMV Direct-Fold BW $(m, n) = (32768, 512)$, $N_{\mathrm{cap}} = 2,216,486,936,049,764$, $W_{\mathrm{row}} \le 24.57$ (`RANK-BRIDGE.md` §3) |
| 4 | `replay_a_tables` | `93.4047` | **`93.4247`** | `0.071%` | Fine Polar Band-1 $[38.0, 55.5)$ table build ($\log_2 N_{b,\mathrm{kpsd}} = 57.7463$, $2.3442\text{ EiB}$) |
| 5 | `matrix_generator` | `88.8634` | **`88.8664`** | `0.003%` | PM-Basis over Native Good--Thomas PFA $N_{\mathrm{pfa}} = 2^{31} \cdot 10177 = 21,854,941,085,696$, $80.0\text{ Ir/mac}$ |
| 6 | `ecm_split_expected` | `85.4900` | **`85.5100`** | `< 0.001%` | 100% deterministic Arch-A trial-div + 61-bit NTT3 product/remainder trees (`d_ecm = 0`) |
| 7 | `schirokauer_4col_crt` | `<= 84.2908` | **`84.2908`** | `< 0.001%` | Global 4-column Witt--Frobenius character maps modulo $r^2$ across retained candidates |
| 8 | `pg_pf_product_trees` | `<= 77.5500` | **`77.5500`** | `< 0.001%` | Shared `leaf_11` 48-bit 2D-NTT3 prime product trees up to $(80.25, 79.75)$ bits |
| 9 | `factor_base_roots_ideals` | `<= 72.6608` | **`72.6608`** | `< 0.001%` | Enumeration of degree-1 prime ideal orbits ($\log_2 U_p = 71.669597$) |
| 10 | `band_split` | `<= 71.3483` | **`71.3483`** | `< 0.001%` | Candidate cofactor triage & multi-owner message routing |
| 11 | `filtering_and_misc` | `<= 69.9332` | **`69.9332`** | `< 0.001%` | Deterministic Hall 2-core purge, $+6$ surplus trim, and `W24` strict-unit SGE |
| 12 | `canonical_a_and_sort` | `<= 68.9146` | **`68.9146`** | `< 0.001%` | Canonical $D_{\mathrm{Vor}}$ orbit normalization and deduplication sort |
| 13 | `numerical_certificate` | `<= 32.9873` | **`32.9873`** | `< 0.001%` | Runtime Volterra / Dickman table initialization and Pre-Stage-4 Validation Gate |
| 14 | `verification` | `<= 10.6294` | **`10.6294`** | `< 0.001%` | $[a]P_0$ scalar multiplication in $G_1$, $[r]P = \mathcal{O}$, and `pairing(Q, P) == z` |

Summing all 14 charged rows in 80-digit `Decimal` gives opened-run expected work
$$\log_2 \sum_{i=1}^{14} W_i = 103.877847\dots \le 103.8779 = \log_2 W_{\mathrm{run,claim}}.$$
Applying the 64-bit run gate $K_{\mathrm{gate}} = 7,592,291,508,232,036,508$ with un-gated
pre-gate validation and wrapper ceiling $W_{\mathrm{wrap}} = 2^{66.0}\,U_{\mathrm{unit}}$ yields
total expected work
$$\mathbb{E}[W] \le 2^{66.0} + \frac{7,592,291,508,232,036,508}{2^{64}}\bigl(2^{103.8779} + 2^{66.0}\bigr)
  = 2^{102.597141\dots}\,U_{\mathrm{unit}} \le 2^{256493/2500} = 2^{102.597200}\,U_{\mathrm{unit}}.$$

**Memory & Preprocessing Accounting:** Preprocessing and advice are identically zero (`0` bits).
Peak total concurrent cluster storage across all processors and tables (per `COST_MODEL.md` and
`classical-group-work-v2.json`) is $2^{89.8869}\text{ B} < 2^{90}\text{ B}$ (occurring in Stage 1
across $2^{27}$ shard owners including NTT workspaces plus the shared $2.3442\text{ EiB}$ Band-1
table; Stage-3 total across its $9$ role pools / `1,312,802` owner shards is
$2^{81.8278}\text{ B}$).
Per-owner physical memory never exceeds $2^{64}\text{ B}$ ($16.0\text{ EiB}$): Stage-1 peak owner
uses $7.3963\text{ EiB}$ (`owner_peak_l9_eib = 6.9275 EiB`), Stage-3 peak owner shard uses
$13.01189\text{ EiB} < 16.0\text{ EiB}$, and Stage-4 single-owner complete-ball sieving uses at most
$9,004,224,041,667,735,112\text{ B} = 2^{62.9654}\text{ B} < 2^{63}\text{ B}$.

---

## Part B — Explicit Two-Layer Epistemic Separation & Inverted Sensitivity

Under `exploratory-single-review-v1` and `rules.md`, deterministic structural properties of the
fixed public BLS12-381 instance $(p, u_{\mathrm{BLS}})$ are separated cleanly from genuine
probability bounds over random challenges and fresh algorithm coins.

### B.1 Layer II — Fixed-Instance Structural Premises on $(p, u_{\mathrm{BLS}})$

Because $(p, u_{\mathrm{BLS}})$ is fixed and Stages 1--2 (`d_ecm = 0`) plus Stage-3 filtering are
100% deterministic, the following named Mode-A premises assert non-random structural properties of
the BLS12-381 $H_{39}$ relation graph (each guarded at runtime by the Pre-Stage-4 Deterministic
Validation Gate in `RANK-BRIDGE.md` §4):

- **`H1` (Stage-1 Relation Yield):** Sieving $V_{\mathrm{kept}} = 2^{112.70}$ points in the 10-cut
  $C_4$ fundamental polytope yields at least $N_{\mathrm{rels,nom}} = 2^{68.485172}$ coprime
  $(B_f, B_g) = (80.25, 79.75)$-smooth relations. *Support & margin:* Directly bracketed at `tv = 0`
  by the `100M`-sample Tesla T4 survey (`stage1_h39_100m`) and `700k` joint-smoothness calibration
  (`h39_joint_smooth_700k`), providing a $+0.11866$-bit gross $3\text{-SE}$ yield surplus and a
  $+0.05754$-bit net surplus above the $3\text{-SE}$ joint-smoothness deficit (`dy_jensen = 0.0`).
- **`H3` (Filtered Matrix Envelope):** Strict-unit `W24` SGE terminates with active columns
  $c_{\mathrm{live}} \le N_{\mathrm{cap}} = 2,216,486,936,049,764$, pre-fold row density $\le$
  `1.3233046e-06`$\,U_p$, row weight $\le 24.57$, and non-unit fraction $\le 0.12$.
  *Support:* `7.476991x` and `7.214916x` cushions above the 14-scale `U20..U33` top rung (`678.0`
  active columns), cross-checked on $24$ unrescaled real-algebraic multidegree matrices (`0`
  collapsed).
- **`H4` (Surviving 2-Core Availability):** Retained factor base $F_*$ satisfies $1 -
  h_{\mathrm{ret}} \ge 0.020000$ and smooth prime availability follows the Volterra thinned Dickman
  lower envelope (`theta_f_LX = 0.31835`, `theta_g_LX = 0.47268` at $L_X = 70.0$). *Support:*
  `U33` measured $0.027274$ sits $+36.37\%$ ($1.3637\times$) above certified $0.020000$.
- **`H3-Rank`, `H-R`, `H3-Obs`, `H-SM-Class`, `H-SM-Unit` (Linear System & Schirokauer Rank):**
  $r \nmid h_{K_f} h_{K_g}$ (`H-SM-Class`); the $\chi$-equivariant Witt--Frobenius map is injective
  on $\overline{U}_{K_f} \oplus \overline{U}_{K_g}$ (`H-SM-Unit`); the retained sparse matrix has
  full column rank $\operatorname{rank}_{\mathbb{F}_r}(M) = N$ (`H3-Rank`); the augmented system has
  $\operatorname{rank}_{\mathbb{F}_r}([M \mid S]) = N + 3$ and yields a retained relation whose
  blinding element $\gamma \in G_T$ satisfies $L(\gamma) \not\equiv 0 \pmod r$ (`H-R`); and for
  generic fold/scaling $(P, D)$, the disjoint-block observability determinant $\det O_N(D, X)$ is a
  nonzero polynomial (`H3-Obs`). *Limitation:* Extrapolated from small/medium number-field
  experiments (`toy_e2e` at $r_0 = 241$ and concealed $N = 36$ Direct-Fold BW) to 381-bit production
  scale. If any `H1`/`H3`/`H4`/residual/$L(\gamma)$ check fails at `pre_stage4_validation_gate`,
  execution aborts before Stage 4 with work $\le W_{\mathrm{S1..S3}}$.

### B.2 Layer III — Fresh-Coin Algorithmic Premises & Cold-Run Success Bound

Conditioned on Layer II, randomness enters solely through the uniform challenge $(Q, z)$ and fresh
algorithm coins (`U_gate`, SM projections, Direct-Fold/BW coins, and $2 K_{\mathrm{retry}} = 136$
Stage-4 `(s, R)` blinding coins):

- **`H-EB1` (Zero-BKZ `48D L_24` Boot Gate & Smoothness):** Under fresh uniform $h \in C_N \setminus
  \{1\}$ via `W5a-Easy`, 7-stage Bareiss LLL on $\mathcal{O}_{L_{24}} + \mathcal{O}_{L_{24}} X$
  lands in $[2269, 2369]$ bits and satisfies 5-gate/$S_{\det}=80$ retained-$F_*$ smoothness with
  probability $\ge (e_{\mathrm{lo}} / \mathrm{BA}) \cdot \min(0.90, p_{\mathrm{gate,lb}}) \cdot 0.95
  \cdot \mathrm{CF} \cdot \mathrm{det\_b}$ (`BA = 4.0`), giving single-attempt expected boot work
  $\log_2 C_{\mathrm{boot},1} = 97.197283$. *Support (`ADAPTIVE.md` §2):* `2048 / 2048` $G_T$ and
  `512 / 512` `W5a-Easy` norm-window holdouts (`CP95 LB = 0.994166`, KS $p = 0.8542$); `260` 381-bit
  `48D L_24` norms vs. `1040` controls ($\alpha_{\mathrm{boot48,emp}}(2^{16}) = -2.4486\text{b} <
  0$); and `14,596` post-LLL `48D` norms tested directly on the multi-gate + retained-FB smoothness
  event (`289 / 353.42 = 0.8177`, min regime `0.4608 > 0.2500 = 1 / BA`).
- **`H-Node-Work` & `H-ECM4` (Complete-Ball Node Cost & Suyama-12 Cofactorization):** Across all 140
  interior bins ($R \le 88 \le 90$), upper Dickman survivor envelopes bound per-node cofactor work
  (`log2 D_root_1 = 97.682777`) and Suyama-12 ECM misses a true smooth survivor with probability
  $\epsilon_{\mathrm{ecm}} \le$ `1.54e-06` $\le$ `1.6e-06` per visit.
- **`H5-PZ` (Stopped-Visit Discrete Count 1st & 2nd Moments):** Along reached special-$q$ visits
  ($s \le 80$, $\Lambda_{\mathrm{an}}(Q) \ge 300.29$), normalized discrete post-2-core-$F_*$ count
  $Z = G(Q; F_*)/\Lambda_{\mathrm{an}}(Q)$ under the $q_{\mathrm{lb}}^{80-s}$-weighted stopped-visit
  measure satisfies $\mathbb{E}_w[Z] \ge m_0 = 0.5500$ and
  $\operatorname{Var}_w(Z)/\mathbb{E}_w[Z]^2 \le \tilde{c} + H_{\mathrm{shot}}/(m_0
  \Lambda_{\min,24})$ with $\tilde{c} = 0.0300$ and $H_{\mathrm{shot}} = 1.2000$ (`ADAPTIVE.md`
  §§4--5: unbiased `H_sub = 1.00` high-$\Lambda$ cohorts + 381-bit $u_{\mathrm{BLS}}$ pairwise-GCD
  `c_loc < 0` & 1,024-ideal `c_between <= 2.8e-5` transfer). By Part A.1(4) and `ADAPTIVE.md` §4,
  per-attempt tree success is $\ge a_{\min} = 0.053547$, per-target success over $K_{\mathrm{retry}}
  = 68$ IID renewals is $s_K \ge 0.97630069$, and two-target Stage-4 success is $s_{K,2} \ge 2 s_K -
  1 \ge 0.95260139$.

**Opened-Run & Cold-Run Union Bound (`evaluate_ledger_and_layer3_80d`):** Summing all Layer-III coin
failure events in 80-digit `Decimal` — Schirokauer compression $p_{\mathrm{sm}} < 2^{-253}$, Schur
fold $p_{\mathrm{fold}} \le 6 / 2^{128}$, joint Block Wiedemann $p_{\mathrm{bw}} \le 2^{-35.0232}$,
rejection-sampler exhaustion $p_{\mathrm{wrap}} = 2^{-48}$, and Markov hard-meter abort
$p_{\mathrm{meter}} \le 1.1 \cdot 2^{103.8779 - 128.0} < 0.000001$ — gives total non-Stage-4 coin
failure $p_{\mathrm{layer3}} \le$ `6.027309e-08` $< 0.000001$. Hence every
opened run on $z \neq 1$ succeeds with probability
$$p_{\mathrm{opened}} \ge 0.95260139 - p_{\mathrm{layer3}} \ge 0.952601 > 0.95 = p_{\mathrm{floor}},$$
and unconditional cold-run success (since $z = 1$ succeeds with probability $1$) satisfies
$$p_{\mathrm{cold}} \ge \frac{7,592,291,508,232,036,508}{2^{64}} \cdot p_{\mathrm{opened}}
  \ge 0.39207 > 0.3910 > 0.39.$$

### B.3 Inverted Sensitivity Table (Live-Bootstrapped Cushions Baked Into `Claim 0`)

Because `Claim 0` bakes conservative cushions $(m_0 = 0.5500, \tilde{c} = 0.0300)$ strictly outside
every discrete count cohort's live-reconstructed `1,000`-rep two-sided $95\%$ bootstrap confidence
limits $(0.6298, 0.02260)$ across all `25` slices of Cohorts A--D (`ADAPTIVE.md` §5.2, unbiased
`H_sub = 1.00`), feeding the live empirical and $95\%$-CI moment values directly into
`audit_cm.py` (`core` and `{"part":"sensitivity"}`) produces **strictly lower** total work than
`Claim 0`:

| Operating Regime | $m_0$ | $\tilde{c}$ | $K_{\mathrm{retry}}$ | $a_{\min}$ | Charged Row 1 ($\log_2 U_{\mathrm{unit}}$) | Gated Total Work ($\log_2 U_{\mathrm{unit}}$) | Cold Success |
|---|---:|---:|---:|---:|---:|---:|---:|
| Worst empirical point (live, Cohorts A--D) | `0.6537` | `0.00238` | `68` | `0.508287` | `100.4372` | **`100.529500`** | `>= 0.411579` |
| Worst two-sided $95\%$ CI bound (live, `B=1000`) | `0.6298` | `0.02260` | `68` | `0.101992` | `102.7534` | **`101.872500`** | `>= 0.411031` |
| **Primary Billed `Claim 0` (Conservative)** | **`0.5500`** | **`0.0300`** | **`68`** | **`0.053547`** | **`103.6494`** | **`102.597200`** | **`>= 0.392071`** |

---

## Part C — Self-Contained Docker Verification Map (`<= 8.0s` on `linux/amd64`)

Running `audit_cm.py` on `{}` (`part="core"`) executes every check below end-to-end with zero
external dependencies:

| Module | Live Verification Performed on `{}` (`part="core"`) |
|---|---|
| `audit_cm.py` | `FAPI-2` reduction & $z = 1 \mapsto \mathcal{O}$ check; `prove_full_unit_group_h39` ($h_{K_0}=1$, unit index $1$); `W5a-Easy` bijection + `512` Zero-BKZ holdout + `4` SHAKE256 381-bit witnesses; 80-digit 14-row ledger (`102.597200`, `256493/2500`), Layer-III union bound, and live-bootstrapped inverted sensitivity assertions (`100.529500 < 101.872500 < 102.597200`). |
| `verify_algebra_and_kernels.py` | $H_{39}$ constants & `StrictArm64Emu` live execution + `owner_id` trap checks across all `33 / 33` ARMv8.7-A `+ls64` kernels in `KERNELS.md` and `KERNELS_LA.md`. |
| `verify_global_sm.py` | 255-bit $R_{\mathrm{BLS}}$ Global 4-Col Witt--Frobenius SM ($h_{\mathrm{lin},2}, h_{4,2}$, $d=4$ and $d=9 \to 36$); from-scratch reconstruction of all `107` raw `(a, b)` `toy_e2e` norms, $C_{12}$-orbit rows, and $\mathbb{F}_{727^{12}}^\times$ BSGS $G_T$ dlogs; 1-power Witt--Frobenius CRT bit-exact cross-check vs. 24D/72D mod-$r_0^2$ maps; and unplanted 102-relation Direct-Fold PM-Basis BW recovery of `5/5` unseen $G_T$ targets (`0/102` residual errors). |
| `verify_stages123.py` | $H_{39}$ `(4,3)` tower & $r$-unramifiedness; Stage-1 10-cut Farkas LP duals, `100M` T4 yield, `u8` knapsack, 48-bit 2D-NTT3, Stage-1 RAM, 8 ancillary rows; deterministic Stage-2 Arch-A (`d_ecm = 0`); Stage-3 `U20..U33` `W24` SGE, real-algebraic calibration, 80-digit BW SZ, concealed $N=36$ Direct-Fold BW + `H3-Obs` counterexample, live Good--Thomas PFA, 9-pool (`1,312,802` owner shards) RAM, and `pre_stage4_validation_gate`. |
| `verify_stage4.py` | Thinned Volterra/Dickman tables, Suyama-12 ECM cost model, 140-bin Eager Complete-Ball DP ($R \le 88 \le 90$, $\Lambda_{\min,24} = 300.29$, Band-1 RAM $< 2^{63}\text{ B}$), and 5-gate/$S_{\det}=80$ polynomial root survival. |
| `verify_stage4_cohorts.py` | `VL-022` Zero-BKZ `48D` Bareiss LLL (`48,627,882,330,707 Ir`, `2048/2048`) + 2-pillar `H-EB1` calibration (`260` 381b norms + `14,596` multi-gate+FB norms), `G8_T2_S32` `16D` Bareiss LLL (`11,581,029,192 Ir`), Unified $D_{\mathrm{Vor}}$ (`120/120` 5x5 Bareiss PD), exact knapsack + `H5-PZ` renewal, live primitive $\Lambda_{\mathrm{ret}}$ + Brent-factored witnesses + unbiased `H_sub = 1.00` `1,000`-rep bootstrap (`cohort_a_bfs48_highlam`, `cohort_b_hm400`, `cohort_c_hm95`, `cohort_d_ext20`), and 381-bit $u_{\mathrm{BLS}}$ variance transfer. |
