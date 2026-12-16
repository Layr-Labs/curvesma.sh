# Stage-3 Filtering, Direct-Fold Block Wiedemann & Pre-Stage-4 Gate (`RANK-BRIDGE.md`)

This document specifies Stage-3 filtering, Global 4-Col Witt--Frobenius SM, oracle-free SGE+BW,
unconditional Dense-$X$ BW observability over $\mathbb{F}_r$ ($r = u_{\mathrm{BLS}}^4 -
u_{\mathrm{BLS}}^2 + 1$, $255\text{b}$), 3D Good--Thomas PFA, `262,258` owner shards, and the
Pre-Stage-4 work-cap gate over $H_{39}$.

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

- **Surviving 2-core & $1/16$-bit Volterra count floor (`H4`):** Global survival satisfies $1 -
  h_{\mathrm{ret}}(\mathrm{U33}) \ge 0.027274$ ($+36.37\%$ / $1.3637\times$ above `H4` global floor
  $0.020000$), and multiplicative sub-band retention across every $1/16$-bit Volterra cell $I_j =
  (2^{(j-1)/16}, 2^{j/16}]$, $t_j = j/16 \in (1, 70.0]$ satisfies $N_{\mathrm{ret,side}}(I_j) \ge
  \theta_{\mathrm{lo,side}}(t_j) N_{\mathrm{tot,side}}(I_j)$ with $\theta_{\mathrm{lo,side}}(t) = 1
  - (1 + v_{\mathrm{side}}(t))e^{-v_{\mathrm{side}}(t)}$ (`theta_f_LX = 0.31835`, `theta_g_LX =
  0.47268`; vacuous $0 \ge 0$ on empty bands, matching `_build_rho_th_pair` and verified on `705 ->
  210` real $\deg\text{-(72, 24)}$ $H_{39}$ 2-core relations: `108 / 156` $f$, `84 / 156` $g$ at
  $\le 512$).
- **Certified `H3` caps:** `nc_cap = 5.9015583e-07` ($7.476991\times$ `U33`), $N_{\mathrm{cap}} =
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

1. **Hensel CRT & 1-power identity:** Lift $H_{39}(y) \equiv h_{\mathrm{lin},2}(y)\,h_{4,2}(y)
   \pmod{r^2}$ (degrees `[3, 9]` on $h_{\mathrm{lin},2}$; `[1, 1, 1]` and `9` on $h_{4,2}$). On any
   unramified $(\mathbb{Z}/r^2)$-factor $S$ with $\Phi(z) \equiv z^r \pmod{rS}$ and $\Phi^d =
   \mathrm{id}$, $z^{r^d} \equiv \Phi^{-1}(z^r) \pmod{r^2}$, so $\lambda_S(z) = [(\Phi^{-1}(z^r) -
   z)/r]\,z^{-1} \bmod r$ uses **one** $r$-th power (`verify_production_rbls_global_sm`).
2. **$P_\chi$ projection & bridge (`H-SM-Class`, `H-SM-Unit`):** $P_\chi =
   \frac{1}{12}\sum_{m=0}^{11}\chi^{-m}\rho^m$ has dims `[6, 2]` and unit ranks `[3, 1]`, mapped by
   fresh $C_f \in \mathbb{F}_r^{3\times 6}, C_g \in \mathbb{F}_r^{1\times 2}$ to $4$ cols $S$
   ($p_{\mathrm{sm}} \le 2/r + 1/r^2 + 1/r^3 < 2^{-253}$). Under `H-SM-Class` and `H-SM-Unit`,
   $w^\top M \equiv 0$ and $w^\top S \equiv 0 \pmod r$ force trivial $G_T$ evaluation.
3. **Live Witt & oracle-free common-relation checks:** Verified across `102` $\deg\text{-(72, 24)}$
   pairs (`40` $K_g$ + `62` $K_f$, `0/31` + `0/59` errors vs. `8/32` SM-drop and `16/16`
   wrong-$\chi^2$), on $H_{39}$ $(L_{24}, K_0)$ (`70` pairs, `56` train, `15` peeled, `3` SGE cols
   to $N = 8$, `64` SpMVs, `12/12` unseen $\mathbb{F}_{19^4}^\times$ targets with zero BSGS), and on
   two oracle-free two-sided 4-SM fields $(1997, 499)$ ($N = 32$, `232` SpMVs, `10/10` unseen) and
   $(907, 151)$ ($N = 28$, `204` SpMVs, `10/10` unseen).

---

## 3. Direct-Fold BW, Unconditional Dense-$X$ Observability & Distributed RAM

Partitioning $[M\mid S]$ into top $N$ rows $[A\mid S_{\mathrm{top}}]$ and $6$ surplus rows $[C\mid
S_{\mathrm{bot}}]$, fresh 128-bit $P$ and $D = \operatorname{diag}(d_1,\dots,d_N)$ define $A_0 = A +
PC$ and $B = DA_0$; under `H3-Rank` ($\operatorname{rank} M = N$), $\deg_P(\det A_0) \le 6$ gives
$p_{\mathrm{fold}} \le 6/(2^{128}-1)$. Stage 3 runs $(m, n) = (32, 32)$ (`nbnd = 32`) with **uniform
dense** $X \in \{1,\dots,2^{128}-1\}^{32\times N}$ and $Z \in (\mathbb{F}_r^\times)^{N\times 32}$:

1. **Unconditional Graded-UFD & Block-Vandermonde Theorem:** For any $A_0 \in
   \mathrm{GL}_N(\mathbb{F}_r)$ ($N \le N_{\mathrm{cap}} < r$) and symbolic $D$, $\chi(\lambda, d) =
   \det(\lambda I_N - DA_0) \in \mathbb{F}_r[\lambda, d]$ is monic in $\lambda$, homogeneous of
   degree $N$, with squarefree $\chi(0, d) = (-1)^N\det(A_0)\,d_1\cdots d_N \neq 0$. Any repeated
   factor $g^2 \mid \chi$ ($\deg_\lambda g \ge 1$) would be homogeneous with $g(0, d)^2 \mid
   d_1\cdots d_N$, impossible; thus $\chi$ is separable over $K = \mathbb{F}_r(d)$ and $B = V\Lambda
   V^{-1}$ has $N$ distinct nonzero eigenvalues in $\overline{K}^\times$. Setting $XV$ and
   $V^{-1}(S_{\mathrm{pad}} + BZ)$ to block indicators gives nonsingular Vandermonde blocks, proving
   $\det O_N(D, X) \not\equiv 0$ and $\det K_N(D, Z) \not\equiv 0$ **unconditionally**, with
   Schwartz--Zippel $\log_2 p_{\mathrm{bw,joint}} \le -31.0456$.
2. **Post-SGE rank (`H3-Rank`) & PFA/RAM:** Unimodular $\pm\zeta_{12}^j$ SGE preserves
   $\mathbb{F}_r$ corank (`s1014` `3 -> 0`, `40/40` `U25`/`U27` + `U27` $N = 36$ full 255b
   $\mathbb{F}_r$ rank; $N = 10$ dense `10/10` vs. sparse `0/5`). With $N_{\mathrm{pfa}} =
   2^{32}\cdot 19\cdot 10177 = 830,487,761,256,448 \mid (r - 1)$ ($4L_{\mathrm{bm}}/N_{\mathrm{pfa}}
   = 0.6724$) and 4-limb dense $X$ ($1.9686\text{ EiB}$ across `16` owners, `_fr_mat_mac9_bls12` at
   $78.0 \le 80.0\text{ Ir}$), `linear_algebra` $= 100.8264 \le 100.8300$ and `matrix_generator` $=
   70.1555 \le 70.1600$; across `262,258` shards, peak owner is $13.01189\text{ EiB} < 16.0\text{
   EiB}$ (cluster $2^{80.4503}\text{ B}$).

---

## 4. Explicit Pre-Stage-4 Deterministic Work-Cap Gate

Before Stage 4, `pre_stage4_validation_gate` deterministically checks on the known post-Stage-3
state: (1) $N_{\mathrm{rels,obs}} \ge N_{\mathrm{rels,nom}}$ (`H1`), (2) $c_{\mathrm{live}} \le
N_{\mathrm{cap}}$ (`H3`), (3a) $1 - h_{\mathrm{ret,obs}} \ge 0.020000$ (`H4` global), (3b)
$N_{\mathrm{ret,side}}(I_j) \ge \theta_{\mathrm{lo,side}}(t_j) N_{\mathrm{tot,side}}(I_j)$ across
all $1/16$-bit cells $t_j = j/16 \in (1, 70.0]$ (`H4` Volterra floor `band_ret_ok`), (4) pre-fold
$Mv + Su \equiv 0 \pmod r$ on all $N + 6$ rows, and (5) $L(\gamma) \not\equiv 0 \pmod r$ (`H-R`),
capping aborting head-stage runs at $\le W_{\mathrm{S1..S3}}$.
