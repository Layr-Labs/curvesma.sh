# Stage-3 Filtering, Pre-Stage-4 Gate & Stage-4 Descent (`METHODS.md`)

This document specifies Stage-3 filtering, Global 4-Col Witt--Frobenius SM, unconditional
Dense-$X$ BW over $\mathbb{F}_r$ ($255\text{b}$), the $1/16$-bit `H4` Volterra Pre-Stage-4 gate,
Stage-4 `W5a-Easy` + Zero-BKZ `48D L_24` boot, eager $\mathcal{O}_{K_0}$-primitive complete-ball
sieving on $D_{\mathrm{Vor}}$ ($R \le 88$), and our `K = 5` fully charged zero-gate `H5-Block5`
calibration exhibits.

---

## 1. Stage-3 Filtering (`U20..U33`), Global 4-Col Witt SM & Unconditional Dense-$X$ BW

1. **Deterministic filtering (`filter_mode = 21`, target `W24`):** From $(B_f, B_g) = (80.25,
   79.75)\text{b}$ ($\log_2 U_p = 71.669597$, $\mathrm{exc} = 0.11$, $\log_2 N_{\mathrm{rels,nom}}
   = 68.485172$), Stage 3 runs (1) 2-core & Hall purge over $F_*$, (2) canonical `(nnz, lex)` trim
   to $+6$ surplus ($N + 6$ rows, $N$ cols), and (3) strict-unit $\mathbb{Z}[\zeta_{12}]$ SGE
   (`W24`, `cmax_guard = 255`). Across `U20..U33` (`s3_ladder`), $c_{\mathrm{live}}/U_p$ and
   $N_{\mathrm{sw}}/U_p$ contract monotonically with zero lost cols. At `U33`: $1 -
   h_{\mathrm{ret}} \ge 0.027274$ ($1.3637\times$ `H4` floor $0.020000$); `H3` caps `nc_cap =
   5.9015583e-07` ($7.476991\times$ `U33`, $N_{\mathrm{cap}} = 2,216,486,936,049,764$) and `nsw_cap
   = 1.3233046e-06` ($7.214916\times$ `U33`, $W_{\mathrm{row}} \le 24.57$, $\mathrm{nonunit\_ub} =
   0.12$); $0/24$ real-algebraic collapses; $\mathbb{Z}[\zeta_{12}]$ SGE dom (`537 < 540` nnz).
2. **Global 4-Col Witt--Frobenius SM (`H-SM-Class`, `H-SM-Unit`):** Over $K_0 =
   \mathbb{Q}[y]/(H_{39}(y))$ ($\Delta_{K_0} = 1,601,613$, $h_{K_0} = 1$, unit index $1$), $f(x) =
   x^9 - W_1 x^6 + W_1 x^3 - W_1$ ($\deg 72$) and $g(x) = x^3 - u_{\mathrm{BLS}} W_1$ ($\deg 24$)
   carry $C_{12}$ symmetry (`norm_disc_F = 1273`, $r$ unramified). Lifting $H_{39} \equiv
   h_{\mathrm{lin},2} h_{4,2} \pmod{r^2}$ gives 1-power Witt evaluation $z^{r^d} \equiv
   \Phi^{-1}(z^r) \pmod{r^2}$, projected via $P_\chi$ (`[6, 2]` ambient, unit ranks `[3, 1]`) and
   fresh $(C_f, C_g)$ to $4$ cols $S$ ($p_{\mathrm{sm}} < 2^{-253}$). Verified across `102`
   $\deg\text{-(72, 24)}$ pairs (`0/31` + `0/59` errors vs. `8/32` SM-drop, `16/16` wrong-$\chi^2$),
   oracle-free $H_{39}$ $(L_{24}, K_0)$ (`56` train, $N = 8$, `12/12` unseen), and two oracle-free
   4-SM prime fields ($N = 32, 28$; `10/10` unseen each).
3. **Direct-Fold Dense-$X$ BW & Unconditional Graded-UFD / Block-Vandermonde Lemma:** Partitioning
   $[M\mid S]$ into top $N$ rows $[A\mid S_{\mathrm{top}}]$ and $6$ surplus rows $[C\mid
   S_{\mathrm{bot}}]$, fresh 128-bit $P$ and $D = \operatorname{diag}(d_1,\dots,d_N)$ define $A_0 =
   A + PC$ and $B = DA_0$; under `H3-Rank` ($\operatorname{rank} M = N$), $\deg_P(\det A_0) \le 6$
   gives $p_{\mathrm{fold}} \le 6/(2^{128}-1)$. Stage 3 runs $(m, n) = (32, 32)$ (`nbnd = 32`) with
   **uniform dense** $X \in \{1,\dots,2^{128}-1\}^{32\times N}$ and $Z \in (\mathbb{F}_r^\times)^{N\times 32}$.
   **Proof of unconditional nonvanishing:** For any $A_0 \in \mathrm{GL}_N(\mathbb{F}_r)$ ($N \le
   N_{\mathrm{cap}} < r$) and symbolic $D$, $\chi(\lambda, d) = \det(\lambda I_N - DA_0) \in
   \mathbb{F}_r[\lambda, d]$ is monic in $\lambda$, homogeneous of degree $N$, with squarefree
   $\chi(0, d) = (-1)^N\det(A_0)\,d_1\cdots d_N \neq 0$. Any repeated factor $g^2 \mid \chi$
   ($\deg_\lambda g \ge 1$) would be homogeneous with $g(0, d)^2 \mid d_1\cdots d_N$, impossible;
   hence $\chi$ is separable over $K = \mathbb{F}_r(d)$ and $B = V\Lambda V^{-1}$ has $N$ distinct
   nonzero eigenvalues in $\overline{K}^\times$. Evaluating $XV$ and $V^{-1}(S_{\mathrm{pad}} + BZ)$
   at block indicators produces nonsingular block-Vandermonde matrices (since the eigenvalues are
   distinct and nonzero), proving $\det O_N(D, X) \not\equiv 0$ and $\det K_N(D, Z) \not\equiv 0$
   **unconditionally**, with Schwartz--Zippel $\log_2 p_{\mathrm{bw,joint}} \le -31.0456$. Post-SGE
   255b $\mathbb{F}_r$ rank holds (`s1014` `3 -> 0`, `40/40` `U25`/`U27`, `U27` $N = 36$; $N = 10$
   dense `10/10` vs. sparse `0/5`). With $N_{\mathrm{pfa}} = 2^{32}\cdot 19\cdot 10177 =
   830,487,761,256,448$ ($4L_{\mathrm{bm}}/N_{\mathrm{pfa}} = 0.6724$) and `262,258` shards (peak
   owner $13.01189\text{ EiB}$, cluster $2^{80.4503}\text{ B}$), `linear_algebra` $= 100.8264 \le
   100.8300$ and `matrix_generator` $= 70.1555 \le 70.1600$.

---

## 2. Encounter-Weighted $1/16$-Bit `H4` Volterra Gate & 6-Case Suite

Before Stage 4, `pre_stage4_validation_gate` deterministically checks on the known post-Stage-3
state: (1) $N_{\mathrm{rels,obs}} \ge N_{\mathrm{rels,nom}}$ (`H1`), (2) $c_{\mathrm{live}} \le
N_{\mathrm{cap}}$ (`H3`), (3a) $1 - h_{\mathrm{ret,obs}} \ge 0.020000$ (`H4` global), (3b) raw
$1/16$-bit cellwise retention across every cell $I_j = (2^{(j-1)/16}, 2^{j/16}]$ ($t_j = j/16 \in
(0, L_X]$) from raw integer arrays `(tot_f, ret_f, tot_g, ret_g)`, (4) pre-fold $Mv + Su \equiv 0
\pmod r$, and (5) $L(\gamma) \not\equiv 0 \pmod r$ (`H-R`), capping aborting runs at $\le
W_{\mathrm{S1..S3}}$.

**Exact $1/N\mathfrak{p}$-weighted cellwise floor:** Because Stage-4 smoothness encounters a prime
$\mathfrak{p} \in I_j$ with weight $1/N\mathfrak{p}$ varying by at most $C_{16} = 2^{1/16}$ across
$I_j$, any non-empty cell ($N_{\mathrm{tot}}(I_j) > 0$) with unweighted retention $\hat{\theta}_j =
N_{\mathrm{ret}}(I_j) / N_{\mathrm{tot}}(I_j)$ has worst-case $1/N\mathfrak{p}$-weighted
retention $\ge \hat{\theta}_j / (\hat{\theta}_j + C_{16}(1 - \hat{\theta}_j))$. Enforcing
$$\hat{\theta}_j \ge \theta_{\mathrm{req}}(j) := \frac{C_{16}\theta_{\mathrm{lo}}(t_j)}{1 + (C_{16} - 1)\theta_{\mathrm{lo}}(t_j)}$$
(with $\theta_{\mathrm{lo,side}}(t) = 1 - (1 + v_{\mathrm{side}}(t))e^{-v_{\mathrm{side}}(t)}$
from `_th_lo_cells`, `theta_f_LX = 0.31835`, `theta_g_LX = 0.47268`) guarantees cellwise
$1/N\mathfrak{p}$-weighted retention $\ge \theta_{\mathrm{lo}}(t_j)$ on every occupied cell, and by
Volterra monotonicity (`_volterra_r_lo`) certifies $r_{\mathrm{obs}}(m) \ge r_{\mathrm{lo}}(m)$.
Empirical attainment and gate implementation are strictly separated:

1. **Multi-scale `coupled_2d_np` 2-core ladder (`h4_coupled_ladder_25`, `25` independent runs):**
   Across `U20, U22, U24, U26` plus blind holdout `U28` (`5` seeds each) on the exact production
   `[63.8, 70.0]`b `1/16`-bit mesh (`93` occupied $f$-cells, `100` occupied $g$-cells): sparse `U20`
   (`min_den = 1`) passes `2/5` whole runs (`3/5` have `1` sparse-cell violation, `min_r_rat =
   1.0000` on `5/5`), while `U22`, `U24`, `U26`, and blind holdout `U28` (`min_den = [100, 19]`,
   `p10_den = [182, 142]`) pass **`20/20`** (`5/5` each, `0` violations, `min_r_rat = 1.0000`).
   Docker runs `pre_stage4_validation_gate` live on the genuine `U28` seed-1 `193`-occupied-cell
   profile (`f = [1120, 93, 1027, 41, 50, 0.0]`, `g = [1120, 100, 1020, 32, 44, 0.0]`).
2. **Arithmetic cross-check & synthetic gate unit tests:** Genuine $H_{39}$ `142`-cell 2-core
   (`1,266 -> 342` rels: `f = [142, 6, 136, 0, 6, +0.32652]`, `g = [142, 8, 134, 0, 8, +0.52020]`)
   plus negative controls (`j = 137` single-cell deficit, `j >= 96` upper-band Volterra deficit,
   invalid-input guards) and a **synthetic gate implementation unit test (no attainment evidence)**
   on `1,120` cells (`f`: `66` partial, `g`: `58` partial, `-1` boundary negative).

---

## 3. Stage-4 `W5a-Easy`, Zero-BKZ `48D L_24` & Eager $D_{\mathrm{Vor}}$ Complete-Ball Descent

1. **`W5a-Easy` & Zero-BKZ `48D L_24` (`uses_bkz = false`):** With $N = p^4 - p^2 + 1 =
   c_{\mathrm{hard}} r$, $E = (p^6 - 1)(p^2 + 1)$, $\mathrm{Easy}(A) = A^E$ maps $\mathbb{F}_{p^{12}}^\times
   \to C_N$, and $(t + X)^{q^3 - 1} = (\bar{t} + X)/(t + X)$ ($q = p^2$) inverts uniquely on
   $C_N\setminus\{1\}$ ($\Delta(h) = ab - gc^2 \neq 0$). Lifting $t$ in $\mathcal{O}_{L_{24}} +
   \mathcal{O}_{L_{24}}X$ ($U_{24}$, $|\det U_{24}| = 1$, Weyl $\kappa < 37.18$) with 7-stage
   Bareiss LLL costs $48,627,882,330,707\text{ Ir}$; `2048/2048` $G_T$ and `512/512` `W5a-Easy`
   targets hit $[2269, 2369]\text{b}$ (`CP95 = 0.994166`, KS $p = 0.85418$). `H-EB1` (`BA = 4.0`,
   $S_{\det} = 80$, 5-gate ECM $L_X = 70.0$, $n_1 = 210.0$, `CF = 0.89898`, `det_b = 0.99831`) is
   backed by `260` 381b norms ($\alpha(2^{16}) = -2.4486 \pm 0.7772\text{b} < 0$) and `14,596`
   post-LLL norms (`289 / 353.42 = 0.8177`, min `0.4608 > 0.2500`), giving $\log_2
   C_{\mathrm{boot},1} = 97.197283$.
2. **Eager $\mathcal{O}_{K_0}$-Primitive Complete-Ball Sieving ($R \le 88$):** Quotienting
   $\mathcal{O}_{K_0}^\times$ uniquely (`m_u_exact = 1`, `120/120` 5x5 Bareiss PD cuts, `0` FN over
   `5,394,304` vecs, $\phi_{\mathrm{vor}} = 0.240$, `tile_test = 0.15 Ir`, $\sum w_{24,\mathrm{vor}}
   \ge 0.0582$) and enforcing $\gcd_{\mathcal{O}_{K_0}}(a, b) = (1)$ (`CF = 0.898980`,
   `base_primitive = 0.959803`) forces every shared prime ideal $\mathfrak{P} \in F_*\setminus\{Q\}$
   of distinct primitive pairs $v, w \in L_Q \cap D_{\mathrm{Vor}}$ to divide $\Delta_{vw} =
   |N_{K_0/\mathbb{Q}}(a_1 b_2 - a_2 b_1)|/q \le O(R^{16})$. Across 140 bins ($[70, 245]\text{b}$),
   `G8_T2_S32` 16D Bareiss LLL (`1,256,869,788` / `11,581,029,192 Ir`) and eager complete-ball scan
   (`16 <= R <= 88 <= 90`, `PT-3D` `0.846 < 0.85`, $\Lambda_{\min,24} = 300.29$,
   `min_mu_ray_strict6 = 179.56`, Band-1 RAM $9,004,224,041,667,735,112\text{ B} < 2^{63}\text{ B}$,
   ECM miss $\le 0.0000016$, `K = 1`) give $\log_2 D_{\mathrm{root},1} = 97.682777$.
3. **`K = 5` Fully Charged Independent Attempts & `H5-Block5` Union Bound (Zero Run Gate):** For
   each of the two logs ($g_0$ and $z$), Stage 4 executes $K = 5$ independent fresh-blinding
   `W5a-Easy` attempts (`10` attempts total, **100% charged up front** with no probabilistic run
   gate and no early-stop work credit):
   $$\log_2\bigl(2\cdot 5\cdot(C_{\mathrm{boot},1} + D_{\mathrm{root},1})\bigr) = 101.782285 \le 101.7828\text{ }\log_2 U.$$
   Because all `5` attempts use independent fresh uniform `(s, R)` blinding coins on fixed $F_*$,
   under premise **`H5-Block5`** ($p_{\mathrm{attempt}}(F_*) \le 0.78$, i.e., $5$-attempt block
   failure $p_{\mathrm{block},5}(F_*) = p_{\mathrm{attempt}}(F_*)^5 \le 0.28871744$), a 1-line union
   bound over the two logs (requiring zero independence between $g_0$ and $z$) gives Stage-4 joint
   success $s_{K,2} \ge 1 - 2\cdot 0.28871744 = 0.42256512 > 0.39$. Expected work `102.796400` does
   not depend on `H5-Block5`.

---

## 4. Direct Whole-Tree & 5-Attempt Block Failure Calibration (`H5-Block5`)

Rather than extrapolating a brittle second-moment `q^80` amplification, we directly calibrate
whole-tree and `5`-attempt block failure against the forgiving `H5-Block5` ceiling
($p_{\mathrm{attempt}} \le 0.78$, $p_{\mathrm{block},5} \le 0.28871744$) across all live-recomputed
discrete $\deg\text{-(72, 24)}$ cohorts (`verify_stage4_v7.py`, zero assigned transfer constants):

1. **Direct 5-Attempt Disjoint Block & Whole-Tree Failure (`h5_block5_empirical`):** Partitioning
   our three stopped-tree cohorts into disjoint `5`-attempt blocks gives **`0 / 49`** block failures
   overall (`Boot80_qual`: `0 / 16` blocks; `L_2core_120`: `0 / 24` blocks across 3 rungs $B_F \in
   \{2^{19}, 2^{21}, 2^{23}\}$; `A_bfs48`: `0 / 9` blocks), with exact one-sided 95% Clopper--Pearson
   block UCB $U(0, 49) = 1 - 0.05^{1/49} = \mathbf{0.059306} \ll 0.28871744$. Single-tree exact
   95% Clopper--Pearson UCBs are `0 / 80 -> 0.036754` (`Boot80_qual`), `0 / 48 -> 0.060503`
   (`A_bfs48`), and `3 / 120 -> 0.063344` (`L_2core_120`) — all `> 12x` below `0.78`.
2. **Selection-Distribution Transfer (`boot48_selection_transfer`):** On the exact `B_F = 2^21`
   2-core $F_*$ (`P_b = 524413`), `80` independent qualifying `W5a-Easy -> 48D L_24 -> K=1 D_Vor ->
   F_*` trees (`79` multi-root, `176` visits, `0` fails, `wit_e2e` bit-exact) yield normalized yield
   `(0.6914, 0.00034)` (95% CI `(0.6587, 0.02152)`) vs. `48` matched non-qualifying extracted trees
   (`100` visits, `0` fails) at `(0.6703, -0.00559)` — qualification ratio **`1.0316`**.
3. **381-Bit Arithmetic Feasibility & Weighted Dependence Diagnostics:** `12` genuine 381b `W5a-Easy
   -> 48D` ECM roots (`q_bits in [71, 90]`, *extracted, not qualifying; arithmetic feasibility only*,
   `wit1` `4/12` $B_0 = 16,384$ survival) and `56` live 381b primitive distinct-ray pairs
   (`zero_det_pairs = 0`, `max_proj_det_qbits = 19`, `F_gt4093 = 0.002886`, `F_unresolved = 0.0`,
   `C_large_weighted = 3.68e-07`, *weighted dependence diagnostic only*).

**Mode-A Scope:** Finite-scale stopped-tree and `5`-attempt block campaigns ($B_F \le 2^{24}$,
$s \le 12$) and 381b diagnostics do not prove 381b smoothness tails; extrapolating
$p_{\mathrm{attempt}}(F_*) \le 0.78$ ($p_{\mathrm{block},5} \le 0.28871744$) to 381b ($L_X = 70.0$,
$s \le 80$, $\Lambda_{\min,24} = 300.29$) remains an explicit, unresolved Mode-A hypothesis
(`H5-Block5`).
