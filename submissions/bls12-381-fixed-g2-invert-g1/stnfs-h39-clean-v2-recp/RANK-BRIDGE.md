# Stage-3 Filtering, Direct-Fold Block Wiedemann, and Pre-Stage-4 Gate (`RANK-BRIDGE.md`)

This document specifies the deterministic Stage-3 sparse filtering pipeline, the Global 4-Column
Witt--Frobenius Schirokauer system, the 1-SpMV Direct-Fold Block Wiedemann linear solver over
$\mathbb{F}_r$ ($r = u_{\mathrm{BLS}}^4 - u_{\mathrm{BLS}}^2 + 1$, $255$ bits), the Native
Good--Thomas Prime-Factor Algorithm (PFA) sequence-generator transform, the 9-pool (`1,312,802`
isolated 64-bit owner shards) distributed RAM partition, and the explicit Pre-Stage-4 Deterministic
Validation Gate over $H_{39}$.

---

## 1. Deterministic Filtering Ladder (`U20..U33`, Mode `21`, Target `W24`)

Starting from Stage-1/2 relation collection at $(B_f, B_g) = (80.25, 79.75)$ bits with orbit base
$\log_2 U_p = 71.669597$ and nominal relation excess $\mathrm{exc} = 0.11$
($\log_2 N_{\mathrm{rels,nom}} = 68.485172$, ratio $r_{\mathrm{cr}} = 19.82$ above percolation
threshold $\mathrm{exc}_{\mathrm{crit}} = 0.005551$), Stage 3 executes a 100% deterministic
three-step filter (`filter_mode = 21`):

1. **Deterministic 2-core Hall purge:** Iteratively remove singleton and degree-deficient columns
   and incident rows until every active column has weight $\ge 2$ and every retained relation
   factors completely over the surviving factor base $F_*$.
2. **Canonical surplus trimming (`surplus = 6`):** Deterministically trim the 2-core to excess $+6$
   rows over active columns ($N + 6$ rows, $N$ sparse factor-base columns), preserving canonical
   lexicographic ordering without random coin draws.
3. **Strict-unit-pivot 6-bucket $\mathbb{Z}[\zeta_{12}]$ SGE (`W24`, `cmax_guard = 255`):** Perform
   structured Gaussian elimination restricted strictly to unit $\pm \zeta_{12}^j$ pivots while
   enforcing per-bucket magnitude $\le 255$ across all 6 cyclotomic coordinate buckets until target
   row-weight envelope `W24` is reached.

### 1.1 Coupled 14-Scale Ladder & Unrescaled Real-Algebraic Calibration

In `empirical_tables.b85` (`s3_ladder`), 14 coupled scales `U20` through `U33` at fixed excess
$\mathrm{exc} = 0.11$ satisfy strict monotone contraction of both active-column density
$c_{\mathrm{live}}/U_p$ and pre-fold row-entry density $N_{\mathrm{sw}}/U_p$, with zero lost
active columns (`all_cols_lost_zero = true`), exact $+6$ surplus (`all_surplus_6 = true`), zero
missing reconstructions (`all_missing_recon_zero = true`), and maximum 6-bucket coefficient
$\le 255$. At the top rung `U33` ($678.0$ mean active columns):

- Measured surviving 2-core fraction: $1 - h_{\mathrm{ret}}(\mathrm{U33}) \ge 0.027274$. The
  certified premise `H4` bills $1 - h_{\mathrm{ret}} \ge 0.020000$ (`U33` sits $+36.37\%$, or
  $1.3637\times$, above the certified floor).
- Certified `H3` active-column density cap: `nc_cap = 5.9015583e-07` ($7.476991\times$ above `U33`),
  giving exact integer ceiling
  $$N_{\mathrm{cap}} = \lceil 2^{71.669597} \cdot \mathrm{nc\_cap} \rceil = 2,216,486,936,049,764.$$
- Certified `H3` pre-fold SpMV row cap: `nsw_cap = 1.3233046e-06` ($7.214916\times$ above `U33`),
  with row-weight cap $W_{\mathrm{row}} \le 24.57$ and non-unit entry share $\mathrm{nonunit\_ub} =
  0.12$.
- **Unrescaled real-algebraic multidegree calibration (`h3_real_alg_multideg_cal`):** Across $24$
  real-algebraic multidegree factor-base relation matrices (including degree-$(4, 4)$ and high-$u$
  degree-$(3, 3)$ regimes), $0$ of $24$ matrices collapse (`n_collapsed = 0`) and normalized active
  density satisfies $\mathrm{poisson\_n\_max} < 1.50$, well inside the $7.476991\times$ `H3` cap.

---

## 2. Global 4-Column Witt--Frobenius Schirokauer System

Over $K_0 = \mathbb{Q}[y]/(H_{39}(y))$ ($\Delta_{K_0} = 1,601,613$, $h_{K_0} = 1$, torsion order
$6$, unit index $1$), the tower polynomials $g(x) = x^3 - u_{\mathrm{BLS}} W_1$ ($\deg K_g = 24$)
and $f(x) = x^9 - W_1 x^6 + W_1 x^3 - W_1$ ($\deg K_f = 72$) carry the $C_{12} = \langle \sigma,
\tau \rangle$ action ($\tau(x) = W_1 x$) commuting with $\mathrm{ev}_p : \mathcal{O}_{K_0}[x] \to
\mathbb{F}_{p^{12}}$, where $\rho = \sigma\tau^2$ induces $p$-power Frobenius ($\chi \equiv p \pmod
r$, $\chi^{12} \equiv 1 \pmod r$). Live integer arithmetic in `verify_stages123.py` verifies
$N_{E/\mathbb{Q}}(\operatorname{disc} F) = 1273 = 19 \cdot 67$ and
$\gcd(r, \operatorname{disc}(K_f)\operatorname{disc}(K_g)) = 1$, so $r$ is unramified in both $K_f$
and $K_g$.

### 2.1 Explicit Evaluable Construction (`verify_global_sm.py`)

For every retained coprime pair $(a, b) \in \mathcal{O}_{K_0}^2$ with $\gcd(N(a - b x), r) = 1$,
the $\chi$-equivariant Schirokauer rows are evaluated in five deterministic steps modulo $r^2$:

1. **Hensel CRT splitting of $H_{39}$ mod $r^2$:** Lift the two primitive cube roots of unity
   $w_{\mathrm{lin},2}, w_{4,2} \in \mathbb{Z}/r^2\mathbb{Z}$ ($w^2 + w + 1 \equiv 0 \pmod{r^2}$)
   and factor $H_{39}(y) \equiv h_{\mathrm{lin},2}(y)\,h_{4,2}(y) \pmod{r^2}$ via
   `_find_h_crt_r2`. Here $h_{\mathrm{lin},2}$ splits into four lifted roots $s_t = \sigma^t(s_0)
   \in \mathbb{Z}/r^2\mathbb{Z}$ ($t = 0,1,2,3$), while $h_{4,2}$ is an irreducible quartic lift on
   which $\Phi_y(y) = \sigma(y)$ matches $r$-Frobenius ($y^r \equiv \sigma(y) \pmod{h_4, r}$, order
   $4$, inverse $\Phi_y^{-1}(y) = \sigma^3(y)$).
2. **Splitting of $g$ and $f$ across both CRT factors:** On $h_{\mathrm{lin},2}$, $W_1 \equiv
   w_{\mathrm{lin},2} \pmod{r^2}$ gives $g_{\mathrm{lin},2}(x) = x^3 - u_{\mathrm{BLS}}
   w_{\mathrm{lin},2}$ (inert degree $3$, since $(u_{\mathrm{BLS}} w_{\mathrm{lin}})^{(r-1)/3}
   \not\equiv 1 \pmod r$) and $f_{\mathrm{lin},2}(x) = x^9 - w_{\mathrm{lin},2} x^6 +
   w_{\mathrm{lin},2} x^3 - w_{\mathrm{lin},2}$ (degree $9$). On $h_{4,2}$, $W_1 \equiv w_{4,2}
   \pmod{r^2}$ gives $(u_{\mathrm{BLS}} w_4)^{(r-1)/3} \equiv 1 \pmod r$, so $g_{4,2}$ splits into
   three lifted roots $r_1, r_2, r_3 \in \mathbb{Z}/r^2\mathbb{Z}$ (`h4_g_degs = [1,1,1]`,
   $\varepsilon_g = r^{12} - 1$), while $f_{4,2}(x) = x^9 - w_{4,2} x^6 + w_{4,2} x^3 - w_{4,2}$ has
   residue degree $9$ over $\mathbb{F}_{r^4}$ (`eps_f_deg = 36`, $\varepsilon_f = r^{36} - 1$).
3. **1-power Witt--Frobenius identity:** On any unramified $(\mathbb{Z}/r^2)$-component $S$ of
   exponent $r^d - 1$ equipped with a ring automorphism $\Phi : S \to S$ satisfying $\Phi(z) \equiv
   z^r \pmod{r S}$ and $\Phi^d = \mathrm{id}$, writing $\Phi(u) = u^r + r\delta(u)$ gives
   $\Phi(u)^r \equiv u^{r^2} \pmod{r^2}$, hence by induction $\Phi^{d-1}(z)^r \equiv z^{r^d}
   \pmod{r^2}$. Because $\Phi^{d-1} = \Phi^{-1}$ is a ring automorphism,
   $$z^{r^d} \equiv \bigl(\Phi^{-1}(z)\bigr)^r = \Phi^{-1}(z^r) \pmod{r^2}, \qquad
     \lambda_S(z) := \frac{\Phi^{-1}(z^r) - z}{r} \cdot z^{-1} \bmod r = \frac{z^{r^d - 1} - 1}{r} \bmod r.$$
   Thus every local logarithmic derivative requires only **one** $r$-th power ($z \mapsto z^r \bmod
   r^2$) plus composition with precomputed $\Phi^{-1}$ (`eta_glin_inv`, `eta_flin_inv`, `sig3`, and
   tensor lift $\sigma^3 \otimes \eta_{f,4}^{-1}$ on $S_{4,f}$), verified live on 255-bit $R_{\mathrm{BLS}}$
   (`verify_production_rbls_global_sm`) and cross-checked bit-for-bit against global 24D/72D
   exponentiations $z^{r_0^{12}-1}, z^{r_0^{36}-1} \pmod{r_0^2}$ (`_witt_crt_kg`, `_witt_crt_kf`).
4. **Ambient $\chi$-eigenspace projection (`[6, 2]` coordinates):** Applying the $C_{12}$
   idempotent $P_\chi = \frac{1}{12} \sum_{m=0}^{11} \chi^{-m} \rho^m$ ($\rho^4 = \tau^2 : x^k
   \mapsto W_1^{2k} x^k$) selects the unique $x$-monomials satisfying $W_1^{2k} \equiv \chi^4 \pmod
   r$: $k \in \{2, 5, 8\}$ on $h_{\mathrm{lin}}$ (via $\frac{1}{4}\sum_{t=0}^3 (\chi
   w_{\mathrm{lin}}^2)^{-t} L_k(s_t)$) and $k \in \{1, 4, 7\}$ on $h_4$ (via the unique rank-1
   $\chi$-eigencovector $\ell_4^\top$ of $P_{h_4}$). This yields exact ambient dimensions
   $\dim_{\mathbb{F}_r} P_\chi(\mathcal{O}_{K_f}/r) = 3 + 3 = 6$ and
   $\dim_{\mathbb{F}_r} P_\chi(\mathcal{O}_{K_g}/r) = 1 + 1 = 2$.
5. **Unit-rank compression to $3 + 1 = 4$ columns (`p_sm`):** By Dirichlet's unit theorem and the
   $C_{12}$-module decomposition of $\mathcal{O}_{K_f}^\times$ and $\mathcal{O}_{K_g}^\times$, the
   $\chi$-projected unit subspaces satisfy $\dim_{\mathbb{F}_r} P_\chi(\overline{U}_{K_f}) = 3$ and
   $\dim_{\mathbb{F}_r} P_\chi(\overline{U}_{K_g}) = 1$. Multiplying the 6-coordinate $K_f$ map by a
   fresh uniform $C_f \in \mathbb{F}_r^{3 \times 6}$ and the 2-coordinate $K_g$ map by a fresh
   uniform $C_g \in \mathbb{F}_r^{1 \times 2}$ appends $s_{\mathrm{sm}} = 4$ dense columns $S$ to
   $M$, preserving injectivity on $P_\chi(\overline{U}_{K_f}) \oplus P_\chi(\overline{U}_{K_g})$
   except with failure probability
   $$p_{\mathrm{sm}} \le (1 - (1 - r^{-3})(1 - r^{-2})(1 - r^{-1})) + r^{-1}
     \le \frac{2}{r} + \frac{1}{r^2} + \frac{1}{r^3} < 2^{-253}.$$

### 2.2 Number-Field-to-$G_T$ Virtual-Logarithm Bridge & Unplanted `toy_e2e` Verification

Why does $[M \mid S](v, u)^\top \equiv 0 \pmod r$ guarantee valid $G_T$ virtual logarithms? Let $w$
be any $\mathbb{Z}$-linear relation combination whose $\chi$-folded factor-base valuation row and 4
Schirokauer entries vanish modulo $r$:

1. Vanishing of $w^\top M \equiv 0 \pmod r$ implies the algebraic product $\alpha = \prod_i (a_i -
   b_i x_K)^{w_i}$ has trivial ideal divisor in the $\chi$-component of the ideal group; under
   `H-SM-Class` ($r \nmid h_{K_f} h_{K_g}$), the $\chi$-projected element is $\eta \cdot \beta^r$
   for a unit $\eta \in \mathcal{O}_K^\times$ and $\beta \in K^\times$ prime to $r$.
2. Because $\lambda_S(\beta^r) \equiv 0 \pmod r$, vanishing of $w^\top S \equiv 0 \pmod r$ forces
   $C_K P_\chi(\lambda(\eta)) \equiv 0 \pmod r$. Under injective random projection ($1 -
   p_{\mathrm{sm}}$) and `H-SM-Unit` ($P_\chi \circ \lambda$ injective on $\overline{U}_K$),
   $P_\chi(\eta)$ is an $r$-th power of a unit, so $\mathrm{ev}_p(\alpha)^{(p^{12}-1)/r} = 1 \in
   G_T$ because $\mathrm{ev}_p \circ \rho = \mathrm{Frob}_p \circ \mathrm{ev}_p$ acts as
   multiplication by $\chi \equiv p \pmod r$ on $\log_{G_T}$.

In `verify_global_sm.py::verify_toy_global_sm_and_unplanted_bw_live`, Docker reconstructs all `107`
relations and unseen targets of `toy_e2e` ($u_0 = 4, p_0 = 727, r_0 = 241, \chi = 4$) **from raw
$(a, b)$ pairs alone**: factoring every $\deg\text{-}24$ / $\deg\text{-}72$ algebraic norm to
`cofactor == 1`, rebuilding all $8 + 6 = 14$ $C_{12}$-orbit valuation columns, computing all `107`
true $\mathbb{F}_{727^{12}}^\times$ $G_T$ discrete logarithms via live BSGS, verifying ambient
dimensions `[6, 2]`, $\chi$-unit ranks `[3, 1]`, $0 / 31$ ($K_g$) and $0 / 59$ ($K_f$) dependency
errors (vs. $8 / 32$ failures when dropping SM and $40 / 40$ failures under $\chi^2$), and solving
the **unplanted** combined 102-relation ($K_g + K_f$) 4-SM system via
`run_direct_fold_4sm_bw_pm_basis` (`planted_kernel = false`, `0 / 102` residual errors) to recover
`5 / 5` unseen $G_T$ target discrete logarithms.

---

## 3. 1-SpMV Direct-Fold Block Wiedemann & Native Good--Thomas PFA

### 3.1 Schur Direct Fold & Shifted-Hankel Schwartz--Zippel Certificate

Partition $[M \mid S]$ into its top $N$ rows $[A \mid S_{\mathrm{top}}]$ and bottom $6$ surplus rows
$[C \mid S_{\mathrm{bot}}]$. Draw fresh uniform 128-bit fold weights
$P \in [0, 2^{128})^{N \times 6}$ and diagonal preconditioner
$D = \operatorname{diag}(d_1, \dots, d_N)$ over $\mathbb{F}_r^\times$, defining the folded
$N \times N$ operator
$$B = D(A + P C), \qquad S_{\mathrm{fold}} = D(S_{\mathrm{top}} + P S_{\mathrm{bot}}).$$
Under `H3-Rank` ($\operatorname{rank} M = N$) and `H-R` ($\operatorname{rank}[M \mid S] = N + 3$),
the fold preserves nonsingularity of $B$ except with probability
$p_{\mathrm{fold}} \le 6 / 2^{128}$.

Block Wiedemann runs at $(m, n) = (32768, 512)$ (`nbnd = 32`), using a disjoint-support row-block
projection $X \in \mathbb{F}_r^{m \times N}$ and right block $Y = [S_{\mathrm{fold}} + B Z_{1..4},\;
B Z_{5..n}]$. Because non-derogatory weighted-transposition operators can fail disjoint-block
observability identically (verified by the explicit $N = 10, m = 3$ counterexample in
`verify_stages123.py::verify_direct_fold_4sm_bw_live`), observability is stated explicitly as
Layer-II premise `H3-Obs` ($\det O_N(D, X) \not\equiv 0$ as a formal polynomial). Conditioned on
`H3-Rank` and `H3-Obs`, 80-digit `Decimal` evaluation over the 128-bit coin space plus 64-try
rejection sampling certifies joint BW failure probability
$$\log_2 p_{\mathrm{bw,joint}} \le -35.0232.$$
The live concealed solver in `verify_stages123.py` executes full PM-Basis polynomial-matrix
reduction, recovers the 4-column kernel candidate space $V \in \mathbb{F}_r^{N \times 4}$, imposes
the $6 \times 4$ surplus constraint $C V u + S_{\mathrm{bot}} u = 0 \pmod r$, and verifies that the
unique 1D virtual-logarithm vector satisfies $[M \mid S](v, u)^\top \equiv 0 \pmod r$.

### 3.2 Native Good--Thomas PFA Generator & Emulated Kernel Costs

Because $N_{\mathrm{pfa}} = 2^{31} \cdot 10177 = 21,854,941,085,696$ divides $r - 1$ with
$\gcd(2^{31}, 10177) = 1$ (and Rader prime $10177$ embeds into power-of-two cyclic convolution of
length $32768$), all PM-Basis polynomial matrix multiplications execute natively over $\mathbb{F}_r$
with zero floating-point or multi-prime CRT error. Every hot inner loop is backed by live
`StrictArm64Emu` instruction counts in `KERNELS_LA.md`:

| Kernel Symbol | Live Emulated Cost | Charged Envelope | Role |
|---|---:|---:|---|
| `_tg_csr_z12_unit_4vec_dirptr_{pos,neg}_ls64` | $\le 6.40\text{ Ir/nz}$ | $6.40\text{ Ir/nz}$ | Unit $\pm\zeta_{12}^j$ 4-vec SpMV |
| `_tg_csr_z12_gen_4vec_dirptr_{pos,neg}_ls64` | $\le 20.25\text{ Ir/nz}$ | $20.25\text{ Ir/nz}$ | Non-unit 6-bucket 4-vec SpMV |
| `_tg_csr_z12_combine_opt_bls12` | $228\text{ Ir}$ | $330.0\text{ Ir/row}$ | $\chi$-horner + Barrett row combine |
| `_df_fold_p6_128_and_drow_4vec_bls12` | $456.0\text{ Ir/vec}$ ($1824/4$) | $465.0\text{ Ir/vec}$ | 128-bit $P$ fold + $D$ scale |
| `_fr_mat_mac9_bls12` | $78.0\text{ Ir/mac}$ | $80.0\text{ Ir/mac}$ | 9-limb unreduced $\mathbb{F}_r$ MAC |
| `_mont4_rbls_opt` | $157\text{ Ir}$ | $165.0\text{ Ir}$ | 255-bit CIOS Montgomery mul |

### 3.3 Distributed 9-Pool (`1,312,802` Isolated 64-Bit Owner Shards) RAM Partition

Stage 3 partitions state across 9 role pools (`dense` $\times 1$, `mat` $\times 16$, `proj` $\times
16$, `seq` $\times 2048$, `pm` $\times 2^{20}$, `gv` $\times 1$, `purge` $\times 2^{17}$, `merge`
$\times 2^{16}$, `recon` $\times 2^{16}$, totaling `1,312,802` isolated 64-bit address-space owner
shards). All cross-owner transfers use explicit message-copy `_df_csr_stream_pure_tx` with `DMB`
synchronization (live-verified `PermissionError` traps forbid cross-owner `LD64B`/`ST64B`). Peak
per-owner physical memory across every shard is $13.01189\text{ EiB} < 16.0\text{ EiB}$
($2^{64}\text{ B}$), and total cluster memory across all `1,312,802` Stage-3 owner shards is
$2^{81.8278}\text{ B}$.

---

## 4. Explicit Pre-Stage-4 Deterministic Validation Gate

Because $(p, u_{\mathrm{BLS}})$ is a single fixed public curve parameter set and Stages 1--2
(`d_ecm = 0`) and Stage-3 filtering are completely deterministic, structural invariants `H1`, `H3`,
`H4`, `H3-Rank`, and `H-R` are fixed-instance properties rather than random coin events. Before
invoking Stage 4, the algorithm executes `pre_stage4_validation_gate` (`verify_stages123.py`):

1. Verify collected relation count $N_{\mathrm{rels,obs}} \ge N_{\mathrm{rels,nom}}$ (`H1`).
2. Verify post-SGE active column count $c_{\mathrm{live}} \le N_{\mathrm{cap}} =
   2,216,486,936,049,764$ (`H3`).
3. Verify surviving 2-core fraction $1 - h_{\mathrm{ret,obs}} \ge 0.020000$ (`H4`).
4. Verify full pre-fold linear-system residual $M v + S u \equiv 0 \pmod r$ across all $N + 6$
   retained rows.
5. Extract the deterministic blinding generator $\gamma = \beta^{(p^{12}-1)/r} \in G_T$ from a
   retained relation and verify nonzero virtual logarithm $L(\gamma) \not\equiv 0 \pmod r$ (`H-R`).

If any check fails, the run aborts immediately before Stage 4, ensuring that total work on any
non-qualifying state is deterministically bounded by Stages 1--3.
