# Stage-3 Filtering, Direct-Fold Block Wiedemann & Pre-Stage-4 Gate (`RANK-BRIDGE.md`)

This document specifies Stage-3 sparse filtering, the Global 4-Column Witt--Frobenius Schirokauer
system, oracle-free common-relation SGE+BW validation, post-SGE rank/observability transfer over
$\mathbb{F}_r$ ($r = u_{\mathrm{BLS}}^4 - u_{\mathrm{BLS}}^2 + 1$, $255$ bits), Native Good--Thomas
PFA, the 9-pool (`1,312,802` owner shards) RAM partition, and the Pre-Stage-4 Gate over $H_{39}$.

---

## 1. Deterministic Filtering Ladder (`U20..U33`, Mode `21`, Target `W24`)

From Stage-1/2 collection at $(B_f, B_g) = (80.25, 79.75)$ bits ($\log_2 U_p = 71.669597$,
$\mathrm{exc} = 0.11$, $\log_2 N_{\mathrm{rels,nom}} = 68.485172$), Stage 3 runs a deterministic
3-step filter (`filter_mode = 21`): (1) 2-core & Hall twin/2-cycle purge over retained $F_*$; (2)
canonical `(nnz, lex)` trim to $+6$ surplus ($N + 6$ rows, $N$ active columns); and (3)
strict-unit-pivot 6-bucket $\mathbb{Z}[\zeta_{12}]$ SGE (`W24`, `cmax_guard = 255`) using only
$\pm\zeta_{12}^j$ pivots.

Across 14 coupled scales `U20..U33` at $\mathrm{exc} = 0.11$ (`s3_ladder`), $c_{\mathrm{live}}/U_p$
and $N_{\mathrm{sw}}/U_p$ contract monotonically with zero lost columns, $+6$ surplus, and zero
missing reconstructions. At top rung `U33`:

- Surviving 2-core: $1 - h_{\mathrm{ret}}(\mathrm{U33}) \ge 0.027274$ ($+36.37\%$ / $1.3637\times$
  above certified `H4` floor $0.020000$).
- Certified `H3` caps: `nc_cap = 5.9015583e-07` ($7.476991\times$ `U33`), giving
  $N_{\mathrm{cap}} = \lceil 2^{71.669597}\cdot\mathrm{nc\_cap}\rceil = 2,216,486,936,049,764$, and
  `nsw_cap = 1.3233046e-06` ($7.214916\times$ `U33`, $W_{\mathrm{row}} \le 24.57$,
  $\mathrm{nonunit\_ub} = 0.12$).
- **Real-algebraic & $\mathbb{Z}[\zeta_{12}]$ SGE domination:** Across $24$ real-algebraic
  multidegree matrices (`h3_real_alg_multideg_cal`), $0 / 24$ collapse ($\mathrm{poisson\_n\_max} <
  1.50$). On the same $114 \times 96$ $\mathbb{Z}[\zeta_{12}]$ matrix, exact cyclotomic cancellation
  dominates the union proxy (`537 < 540` nonzeros) with full 255-bit $\mathbb{F}_r$ rank.

---

## 2. Global 4-Col Witt--Frobenius SM & Oracle-Free Common-Relation Pipelines

Over $K_0 = \mathbb{Q}[y]/(H_{39}(y))$ ($\Delta_{K_0} = 1,601,613$, $h_{K_0} = 1$, unit index $1$),
$g(x) = x^3 - u_{\mathrm{BLS}} W_1$ ($\deg 24$) and $f(x) = x^9 - W_1 x^6 + W_1 x^3 - W_1$ ($\deg
72$) carry $C_{12} = \langle\sigma,\tau\rangle$ ($\rho = \sigma\tau^2 \mapsto \chi \equiv p \pmod
r$, $N_{E/\mathbb{Q}}(\operatorname{disc} F) = 1273 = 19\cdot 67$, $r$ unramified).

### 2.1 1-Power Witt--Frobenius Evaluation & Number-Field-to-$G_T$ Bridge

1. **Hensel CRT mod $r^2$:** Lift $H_{39}(y) \equiv h_{\mathrm{lin},2}(y)\,h_{4,2}(y) \pmod{r^2}$.
   On $h_{\mathrm{lin},2}$, $(g, f)$ have degrees `[3, 9]`; on $h_{4,2}$ ($y^r \equiv \sigma(y)
   \pmod{h_4, r}$), $g_{4,2}$ splits as `[1, 1, 1]` ($\varepsilon_g = r^{12}-1$) and $f_{4,2}$ has
   degree $9$ over $\mathbb{F}_{r^4}$ ($\varepsilon_f = r^{36}-1$).
2. **1-power identity:** On any unramified $(\mathbb{Z}/r^2)$-factor $S$ with $\Phi(z) \equiv z^r
   \pmod{rS}$ and $\Phi^d = \mathrm{id}$, $z^{r^d} \equiv \Phi^{-1}(z^r) \pmod{r^2}$, so
   $\lambda_S(z) = [(\Phi^{-1}(z^r) - z)/r]\,z^{-1} \bmod r$ uses **one** $r$-th power
   (`verify_production_rbls_global_sm`).
3. **$P_\chi$ projection & compression (`p_sm`):** $P_\chi = \frac{1}{12}\sum_{m=0}^{11}\chi^{-m}
   \rho^m$ selects $k \in \{2,5,8\}$ on $h_{\mathrm{lin}}$ and $k \in \{1,4,7\}$ on $h_4$, giving
   ambient dims `[6, 2]` and $\chi$-unit ranks `[3, 1]`. Fresh maps $C_f \in \mathbb{F}_r^{3\times
   6}, C_g \in \mathbb{F}_r^{1\times 2}$ compress to $4$ columns $S$ with $p_{\mathrm{sm}} \le 2/r +
   1/r^2 + 1/r^3 < 2^{-253}$.
4. **Algebraic bridge (`H-SM-Class`, `H-SM-Unit`):** If $w^\top M \equiv 0$ and $w^\top S \equiv 0
   \pmod r$, $\prod_i (a_i - b_i x_K)^{w_i}$ has trivial $\chi$-ideal divisor, hence equals
   $\eta\beta^r$ ($\eta \in \mathcal{O}_K^\times$) under `H-SM-Class`; injectivity of $C_K P_\chi
   \lambda$ on $\overline{U}_K$ (`H-SM-Unit`) forces $P_\chi(\eta) \in (\mathcal{O}_K^\times)^r$, so
   its $G_T$ evaluation vanishes.

### 2.2 Single-Side Witt Checks & Oracle-Free Common-Relation Pipelines

- **Scoped single-side $\deg\text{-(72, 24)}$ Witt & negative controls (`toy_e2e`, $p_0 = 727, r_0 =
  241$):** Reconstructs `102` smooth norms (`40` $K_g$ + `62` $K_f$) and $C_{12}$-orbit rows from
  raw $(a, b)$ pairs, matches 1-power Witt--Frobenius CRT bit-for-bit against 24D/72D mod-$r_0^2$
  maps, and checks `[6, 2]` dims, `[3, 1]` unit ranks, `0 / 31` ($K_g$) and `0 / 59` ($K_f$) errors
  vs. `8 / 32` SM-drop and `16 / 16` wrong-$\chi^2$ failures.
- **Oracle-free $H_{39}$ $(L_{24}, K_0)$ common-relation SGE+BW (`h39_l24_oracle_free_70`, $u_0 = 2,
  p_0 = 19, r_0 = 181, \chi = 19$):** Reconstructs `70` raw $(a, b)$ pairs (`56` train) with **zero
  BSGS in matrix build or solve**: 2-core + Hall purge peels `15` cols, `(nnz, idx)` trim leaves
  $+6$ surplus, strict-unit $\mathbb{Z}[i]$ SGE eliminates `3` cols to $N = 8$ ($\operatorname{rank}
  M_{\mathrm{sge}} = 8$, $\operatorname{rank}[M_{\mathrm{sge}}\mid S_{\mathrm{sge}}] = 11$,
  $\operatorname{rank}(O_8, K_8) = 8$), unplanted Direct-Fold BW (`64` SpMVs) + peel-DAG back-sub
  gives `0` residuals across all `56` train rels, and post-solve $\mathbb{F}_{19^4}^\times$ checks
  verify `12 / 12` unseen targets + scale-free ratio recovery.
- **Oracle-free two-sided $1 + 3 = 4$-SM SGE+BW across 2 fields:** Sieves coprime $(a, b)$ with zero
  BSGS, runs 2-core purge $\to +6$ trim $\to 12$ strict-unit SGE eliminations $\to
  \operatorname{rank}(O_N, K_N) = N \to$ unplanted 4-SM BW $\to$ SGE back-sub (`0` 2-core residuals)
  $\to$ `10 / 10` unseen targets on $(1997, 499)$ (`84` rels, $N = 32$, $\operatorname{rank}[M\mid
  S] = 35$, `232` SpMVs) and $(907, 151)$ (`75` rels, $N = 28$, $\operatorname{rank}[M\mid S] = 31$,
  `204` SpMVs).

---

## 3. Direct-Fold BW, Post-SGE Rank/Obs Transfer & Distributed RAM

Partitioning $[M\mid S]$ into top $N$ rows $[A\mid S_{\mathrm{top}}]$ and $6$ surplus rows $[C\mid
S_{\mathrm{bot}}]$, fresh 128-bit $P \in [0, 2^{128})^{N\times 6}$ and $D =
\operatorname{diag}(d_1,\dots,d_N) \in (\mathbb{F}_r^\times)^N$ define $B = D(A + PC)$ and
$S_{\mathrm{fold}} = D(S_{\mathrm{top}} + P S_{\mathrm{bot}})$. At $(m, n) = (32768, 512)$ (`nbnd =
32`) with disjoint-block $X$, `H3-Rank`, `H-R`, and `H3-Obs` certify $p_{\mathrm{fold}} \le
6/2^{128}$ and $\log_2 p_{\mathrm{bw,joint}} \le -35.0232$. Transfer to post-SGE matrices rests on
three structural mechanisms verified live over **255-bit $\mathbb{F}_r$**
(`verify_unselected_post_sge_rank_obs_live`, zero planted kernels):

1. **Unimodular SGE corank invariance:** Singleton peeling and strict-unit $\pm\zeta_{12}^j$ SGE are
   unimodular over $\mathbb{Z}[\zeta_{12}]$ (`cmax <= 255 << r`), preserving exact $\mathbb{F}_r$
   corank (`all_cols_lost_zero = true` across `U20..U33`).
2. **Hall elimination of sparse nullity:** Sparse rank defects arise from degree-2 twin/2-cycle
   components removed by Hall pruning (`s1014` nullity `3 -> 0` with $\ge 64$ reserve surplus;
   `40 / 40` unselected `U25`/`U27` seeds achieve full column rank over 255-bit $\mathbb{F}_r$).
3. **Hub destruction of `H3-Obs` block imprimitivity:** Disjoint-block observability fails only on
   isolated weighted-transposition cycles ($N = 10, m = 3$ counterexample at $q = 1,000,033$). Heavy
   small-prime hubs couple all support blocks after SGE+fold: on unselected `U27` (`n_piv = 14`,
   $c_{\mathrm{live}} = 36$, $+6$ surplus) over **255-bit $\mathbb{F}_r$**, live RREF certifies
   $\operatorname{rank}(M) = \operatorname{rank}(B) = \operatorname{rank}(O_{36}) =
   \operatorname{rank}(K_{36}) = 36$.

Because $N_{\mathrm{pfa}} = 2^{31}\cdot 10177 = 21,854,941,085,696 \mid (r - 1)$, PM-Basis runs
natively over $\mathbb{F}_r$ (`KERNELS_LA.md`: SpMV $\le 6.40 / 20.25\text{ Ir/nz}$, combine
$228 \le 330.0\text{ Ir}$, fold $456.0 \le 465.0\text{ Ir/vec}$, MAC9 $78.0 \le 80.0\text{ Ir}$,
Mont4 $157 \le 165.0\text{ Ir}$). Stage 3 spans 9 role pools (`1,312,802` 64-bit owner shards; `DMB`
`_df_csr_stream_pure_tx`), with peak shard $13.01189\text{ EiB} < 16.0\text{ EiB}$ ($2^{64}\text{
B}$) and Stage-3 cluster total $2^{81.8278}\text{ B}$.

---

## 4. Explicit Pre-Stage-4 Deterministic Validation Gate

Before Stage 4, `pre_stage4_validation_gate` checks: (1) $N_{\mathrm{rels,obs}} \ge
N_{\mathrm{rels,nom}}$ (`H1`), (2) $c_{\mathrm{live}} \le N_{\mathrm{cap}}$ (`H3`), (3) $1 -
h_{\mathrm{ret,obs}} \ge 0.020000$ (`H4`), (4) pre-fold residual $Mv + Su \equiv 0 \pmod r$ on all
$N + 6$ rows, and (5) $L(\gamma) \not\equiv 0 \pmod r$ (`H-R`), aborting immediately in $\le
W_{\mathrm{S1..S3}}$ on any failure.
