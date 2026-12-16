# Stage-3 Filtering, Direct-Fold Block Wiedemann & Pre-Stage-4 Gate (`RANK-BRIDGE.md`)

This document specifies Stage-3 sparse filtering, the Global 4-Column Witt--Frobenius Schirokauer
system, oracle-free common-relation SGE+BW validation, unconditional Dense-$X$ Block Wiedemann
observability over $\mathbb{F}_r$ ($r = u_{\mathrm{BLS}}^4 - u_{\mathrm{BLS}}^2 + 1$, $255$ bits),
3D Native Good--Thomas PFA, the 9-pool (`262,258` owner shards) RAM partition, and the Pre-Stage-4
work-cap gate over $H_{39}$.

---

## 1. Deterministic Filtering Ladder (`U20..U33`, Mode `21`, Target `W24`)

From Stage-1/2 collection at $(B_f, B_g) = (80.25, 79.75)\text{b}$ ($\log_2 U_p = 71.669597$,
$\mathrm{exc} = 0.11$, $\log_2 N_{\mathrm{rels,nom}} = 68.485172$), Stage 3 runs a deterministic
3-step filter (`filter_mode = 21`): (1) 2-core & Hall purge over $F_*$; (2) canonical `(nnz, lex)`
trim to $+6$ surplus ($N + 6$ rows, $N$ active cols); and (3) strict-unit 6-bucket
$\mathbb{Z}[\zeta_{12}]$ SGE (`W24`, `cmax_guard = 255`) using only $\pm\zeta_{12}^j$ pivots.

Across `U20..U33` at $\mathrm{exc} = 0.11$ (`s3_ladder`), $c_{\mathrm{live}}/U_p$ and
$N_{\mathrm{sw}}/U_p$ contract monotonically with zero lost cols, $+6$ surplus, and zero missing
reconstructions. At `U33`:

- Surviving 2-core: $1 - h_{\mathrm{ret}}(\mathrm{U33}) \ge 0.027274$ ($+36.37\%$ / $1.3637\times$
  above `H4` floor $0.020000$).
- Certified `H3` caps: `nc_cap = 5.9015583e-07` ($7.476991\times$ `U33`), $N_{\mathrm{cap}} =
  2,216,486,936,049,764$, and `nsw_cap = 1.3233046e-06` ($7.214916\times$ `U33`, $W_{\mathrm{row}}
  \le 24.57$, $\mathrm{nonunit\_ub} = 0.12$).
- **Real-algebraic & $\mathbb{Z}[\zeta_{12}]$ SGE domination:** $0 / 24$ real-algebraic matrices
  collapse (`h3_real_alg_multideg_cal`, $\mathrm{poisson\_n\_max} < 1.50$); on a $114 \times 96$
  $\mathbb{Z}[\zeta_{12}]$ matrix, exact cancellation beats the union proxy (`537 < 540` nnz) with
  full 255b $\mathbb{F}_r$ rank.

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

- **Single-side $\deg\text{-(72, 24)}$ Witt & neg controls (`toy_e2e`, $p_0 = 727, r_0 = 241$):**
  Reconstructs `102` smooth norms (`40` $K_g$ + `62` $K_f$) and $C_{12}$ rows from raw $(a, b)$,
  matches 1-power Witt CRT against 24D/72D mod-$r_0^2$ maps, and checks `[6, 2]` dims, `[3, 1]` unit
  ranks, `0 / 31` + `0 / 59` errors vs. `8 / 32` SM-drop and `16 / 16` wrong-$\chi^2$ failures.
- **Oracle-free $H_{39}$ $(L_{24}, K_0)$ SGE+BW (`h39_l24_oracle_free_70`, $u_0 = 2, p_0 = 19,
  r_0 = 181, \chi = 19$):** Reconstructs `70` raw $(a, b)$ (`56` train) with **zero BSGS in matrix
  build or solve**: 2-core purge peels `15` cols, trim leaves $+6$ surplus, $\mathbb{Z}[i]$ SGE
  eliminates `3` cols to $N = 8$ ($\operatorname{rank} M_{\mathrm{sge}} = 8$, $\operatorname{rank}
  [M\mid S] = 11$, $\operatorname{rank}(O_8, K_8) = 8$), unplanted BW (`64` SpMVs) + back-sub gives
  `0` residuals on `56` train rels, and post-solve checks verify `12 / 12` unseen
  $\mathbb{F}_{19^4}^\times$ targets.
- **Oracle-free two-sided 4-SM SGE+BW across 2 fields:** Sieves coprime $(a, b)$ with zero BSGS,
  runs 2-core $\to +6$ trim $\to 12$ SGE steps $\to \operatorname{rank}(O_N, K_N) = N \to$ unplanted
  4-SM BW $\to$ back-sub (`0` residuals) $\to$ `10 / 10` unseen targets on $(1997, 499)$ (`84` rels,
  $N = 32$, $\operatorname{rank}[M\mid S] = 35$, `232` SpMVs) and $(907, 151)$ (`75` rels, $N = 28$,
  $\operatorname{rank}[M\mid S] = 31$, `204` SpMVs).

---

## 3. Direct-Fold BW, Unconditional Dense-$X$ Observability & Distributed RAM

Partitioning $[M\mid S]$ into top $N$ rows $[A\mid S_{\mathrm{top}}]$ and $6$ surplus rows $[C\mid
S_{\mathrm{bot}}]$, fresh 128-bit $P \in \{1,\dots,2^{128}-1\}^{N\times 6}$ and $D =
\operatorname{diag}(d_1,\dots,d_N) \in \{1,\dots,2^{128}-1\}^N$ define $A_0 = A + PC$, $B = DA_0$,
and $S_{\mathrm{fold}} = D(S_{\mathrm{top}} + PS_{\mathrm{bot}})$. In a right-basis of
$\mathbb{F}_r^N$ adapted to $\ker(C)$, $PC$ affects at most $\operatorname{rank}(C) \le 6$ columns
linearly, so under `H3-Rank` ($\operatorname{rank} M = N$), $\deg_P(\det A_0) \le 6$ and
$p_{\mathrm{fold}} \le 6/(2^{128}-1)$.

To eliminate sparse disjoint-block observability premises completely, Stage 3 runs symmetric
$(m, n) = (32, 32)$ (`nbnd = 32`) with **uniform dense** $X \in \{1,\dots,2^{128}-1\}^{32\times N}$
and $Z \in (\mathbb{F}_r^\times)^{N\times 32}$:

1. **Unconditional Graded-UFD & Block-Vandermonde Observability Theorem:** Fix any $A_0 \in
   \mathrm{GL}_N(\mathbb{F}_r)$ ($N \le N_{\mathrm{cap}} < r$) and symbolic $D =
   \operatorname{diag}(d_1,\dots,d_N)$. Then $\chi(\lambda, d) = \det(\lambda I_N - DA_0) \in
   \mathbb{F}_r[\lambda, d]$ is monic in $\lambda$, homogeneous of total degree $N$ in $(\lambda,
   d)$, and satisfies $\chi(0, d) = (-1)^N\det(A_0)\,d_1\cdots d_N \neq 0$. If $\chi = g^2 h$ in
   $\mathbb{F}_r[d][\lambda]$ with $\deg_\lambda g = k \ge 1$, homogeneity makes $g$ homogeneous of
   degree $k$, and $\lambda \nmid \chi \implies g(0, d) \neq 0$ with $g(0, d)^2 \mid d_1\cdots d_N$,
   impossible since $d_1\cdots d_N$ is squarefree; since $\deg_\lambda\chi = N < r$, $\chi$ is
   separable over $K = \mathbb{F}_r(d)$, so $B = V\Lambda V^{-1}$ has $N$ distinct nonzero
   eigenvalues $\lambda_1,\dots,\lambda_N \in \overline{K}^\times$. Partitioning $\{1,\dots,N\}$
   into $m$ (resp. $n$) blocks and setting $XV$ (resp. $V^{-1}(S_{\mathrm{pad}} + BZ)$ via
   $B^{-1} \in \mathrm{GL}_N(\overline{K})$) to the block-indicator matrix yields $m$ (resp. $n$)
   nonsingular Vandermonde blocks $[\lambda_j^t]$, proving $\det O_N(D, X) \not\equiv 0$ and
   $\det K_N(D, Z) \not\equiv 0$ **unconditionally**. With $\deg_{D,X}(\det O_N) = N +
   m\binom{q_O}{2} + r_O q_O$ and $\deg_{D,Z}(\det K_N) \le 2N + n\binom{q_K}{2} + r_K q_K$,
   Schwartz--Zippel gives $\log_2 p_{\mathrm{bw,joint}} \le -31.0456$ ($p_{\mathrm{bw,joint}} <
   5\times 10^{-10}$).
2. **Post-SGE rank transfer (`H3-Rank`) & dense-vs-sparse ablation:** Unimodular $\pm\zeta_{12}^j$
   SGE preserves exact $\mathbb{F}_r$ corank (`all_cols_lost_zero = true` across `U20..U33`), and
   Hall pruning removes degree-2 nullity (`s1014` `3 -> 0`, $\ge 64$ reserve surplus; `40 / 40`
   `U25`/`U27` seeds and `U27` $c_{\mathrm{live}} = 36$ achieve full 255b $\mathbb{F}_r$ rank). On
   the $N = 10, m = 3$ weighted-transposition matrix ($q = 1,000,033$), sparse disjoint-block $X$
   fails `0 / 5`, whereas dense $X$ achieves `10 / 10` full rank on $(O_{10}, K_{10})$.

Since $N_{\mathrm{pfa}} = 2^{32}\cdot 19\cdot 10177 = 830,487,761,256,448 \mid (r - 1)$
($4L_{\mathrm{bm}} / N_{\mathrm{pfa}} = 0.6724$), 3D Good--Thomas PFA runs natively over
$\mathbb{F}_r$. Storing $X$ zero-extended to 4-limb 32B words ($1.9686\text{ EiB}$ across `16`
projection owners) matches `_fr_mat_mac9_bls12` ($78.0 \le 80.0\text{ Ir/MAC}$, headroom $<
2^{430} \ll 2^{576}$), billed alongside `_df_csr_stream_pure_tx` ($1.03125\text{ Ir}/64\text{B}$)
and `_mont4_rbls_opt` ($157 \le 165.0\text{ Ir}$) to give `linear_algebra` $= 100.8264 \le
100.8300$ and `matrix_generator` $= 70.1555 \le 70.1600$. Across `262,258` 64-bit owner shards,
peak shard is $13.01189\text{ EiB} < 16.0\text{ EiB}$ and Stage-3 cluster RAM is
$2^{80.4503}\text{ B}$.

---

## 4. Explicit Pre-Stage-4 Deterministic Work-Cap Gate

Before Stage 4, `pre_stage4_validation_gate` checks: (1) $N_{\mathrm{rels,obs}} \ge
N_{\mathrm{rels,nom}}$ (`H1`), (2) $c_{\mathrm{live}} \le N_{\mathrm{cap}}$ (`H3`), (3) $1 -
h_{\mathrm{ret,obs}} \ge 0.020000$ (`H4`), (4) pre-fold $Mv + Su \equiv 0 \pmod r$ on all $N + 6$
rows, and (5) $L(\gamma) \not\equiv 0 \pmod r$ (`H-R`). This gate strictly caps non-qualifying work
at $\le W_{\mathrm{S1..S3}}$ before Stage 4; cold-run success $\ge 0.39$ remains conditioned on
Layer-II Mode-A premises (`H1, H3, H4, H3-Rank, H-R, H-SM-Class, H-SM-Unit`).
