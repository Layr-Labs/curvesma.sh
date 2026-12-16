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
\tau \rangle$ action commuting with $\mathrm{ev}_p : \mathcal{O}_{K_0}[x] \to \mathbb{F}_{p^{12}}$.
Live integer arithmetic in `verify_stages123.py` verifies $N_{E/\mathbb{Q}}(\operatorname{disc} F)
= 1273 = 19 \cdot 67$ and $\gcd(r, \operatorname{disc}(K_f)\operatorname{disc}(K_g)) = 1$, so $r$
is unramified in both number fields.

Hensel lifting modulo $r^2$ splits $H_{39}(y) \equiv h_{\mathrm{lin}}(y)\,h_4(y) \pmod{r^2}$ into
four linear factors and one irreducible quartic factor on which $\sigma^3$ matches Frobenius $z
\mapsto z^r \pmod{r^2}$. Projecting onto the Frobenius $\chi$-eigenspace ($\chi(\rho) \equiv p
\pmod r$ for $\rho = \sigma\tau^2$) yields equivariant unit dimensions
$\dim_{\mathbb{F}_r} e_\chi \overline{U}_{K_f} = 3$ and
$\dim_{\mathbb{F}_r} e_\chi \overline{U}_{K_g} = 1$. Appending $s_{\mathrm{sm}} = 4$ dense
Witt--Frobenius Schirokauer columns via fresh random $\mathbb{F}_r$-projections $(C_f, C_g)$
produces the $(N + 6) \times (N + 4)$ augmented matrix $[M \mid S]$ with compression failure
$$p_{\mathrm{sm}} \le \frac{2}{r} + \frac{1}{r^2} + \frac{1}{r^3} < 2^{-253}$$
conditioned on `H-SM-Class` and `H-SM-Unit`.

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
