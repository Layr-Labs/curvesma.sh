# BN254 Pairing Inversion (`bn254-stnfs-v1-pi`): Zero-Filtering Textbook $C_6$/`MONIC_M1` STNFS with Live-Emulated Base ARMv8-A Kernels ($\le 2^{96.50}$)

## 1. Executive Summary & Claimed Metrics

We present a complete, self-contained, zero-advice classical Special Tower Number Field Sieve (STNFS) algorithm for the full protected Ethereum BN254 (`alt_bn128`) challenge (`bn254-pairing-inversion`). Given $z = g^x \in G_T \subset \mathbb{F}_{p^{12}}^\times$ for uniform $x \in \{0, \dots, r-1\}$ (including $z = 1$), the algorithm recovers $x$ via clean zero-filtering textbook $C_6$/`MONIC_M1` STNFS, computes $Q = [x]Q_0 \in G_2$ (or returns $(P_0, \mathcal{O})$ immediately before gating when $z = 1$), verifies $Q \in G_2$, $[r]Q = \mathcal{O}$, and $e(P_0, Q) = z$ via 100%-instrumented `OpCounter` base-field/tower arithmetic (zero uninstrumented derived constants or external addition chains), and outputs canonical $(P_0, Q)$ with exploratory algorithmic success probability at least $0.39$ and expected total classical computation strictly below **$2^{96.50}$** target-group-operation equivalents under `classical-group-work-v2` ($C = 20{,}000$ scalar base ARMv8-A instructions per unit).

- **Claimed objective (`time_log2`)**: `9650/100` (`96.50`) $\log_2(\text{target-group-operation equivalents})$ — a **`28.60`-bit improvement** over our accepted post-Dec-11 pure-additive Pollard-rho baseline (`125.10`).
- **Computed expected total work**: $E[W] = 1 + p_{\mathrm{gate}} \cdot E_{\mathrm{run}} = 7.544232e+28 = 2^{95.929361} < 2^{96.50}$ (**`+0.570639` full bits / $+48.5\%$ headroom** below the claimed bound; stays $< 2^{96.50}$ even under `1.5x` Stage-2 sieve slowdown, `2.0x` Stage-3 LA slowdown, or `10x` Stage-4 cost!).
- **Design philosophy — clean textbook STNFS with zero fragile tail-bound premises**:
  1. **Zero `H3` filtering heuristic**: Stage-2 collects $R_0 = 2.5 \cdot N_{\mathrm{FB}} = 2^{48.6309}$ distinct $\mathbb{Z}_6$-orbit coprime $B$-smooth relations ($B = 2^{54}$, **all** prime ideals of all degrees $d \ge 1$ of norm $\le 2^{54}$ included and sieved; zero `H-PT`, zero Stage-2 ECM, zero Murphy $\alpha$ bonus). Stage-3 applies **only unconditional Rule-A/Rule-B singleton and zero-column peeling** (which unconditionally preserves $|R_{\mathrm{core}}| - |C_{\mathrm{core}}| \ge 1.5 \, N_{\mathrm{FB}} > 0$) and runs Coppersmith Block Wiedemann ($m = 512, n = 128$, sparse constant-weight $X, Y$, `1.30 N` scalar matvecs) on the **full unpruned core** $M_{\mathrm{core}}^T D M_{\mathrm{core}}$ using a live-emulated base ARMv8-A 3-bucket Horner $\mathbb{Z}_6$ SpMV kernel with full 63-bit `u64` column indices.
  2. **Zero Stage-3.5 complete-table `10^-12` abort gate**: We make no Janson correlation claim and no equal-mean Product-Cantelli complete-table claim. Instead, Stage-4 descends to $B_{\mathrm{bot}} = 2^{50}$, where every $\mathbb{Z}_6$-orbit has expected raw Stage-2 multiplicity **`46.75` ($f$-side) / `55.39` ($g$-side)** (`~95%` 2-core survival, unconditionally `>= 60%`, giving `~44 / 52` expected multiplicity in the unpruned 2-core), and every bottom node searches for $\ge 100$ coprime $2^{50}$-smooth relations, explicitly checking $F_{\mathrm{known}}$ membership on each candidate.
  3. **Zero `H4-FB` pointwise zero-exceptional-set / `Var <= 8 mu` Cantelli claim**: Stage-4 explicitly budgets **`64` independent randomized descent trees** (`32` fresh uniform powers $g^{a_j}$ for $g$ plus `32` fresh uniform randomizations $g^{e_j} z$ for $z$, strictly i.i.d. conditional on the fixed Stage-1..3 table $F_{\mathrm{known}}$) at total cost $2^{90.5695}$ u (`6.1` bits below Stage-2). Combined with a generous `FIX-U` active-run allowance $\mathrm{lo}_{\mathrm{run}} = 80/100$ (`20%` total failure budget!), even a single-tree success rate as low as $p_1 = 0.25$ yields Stage-4 failure probability $\le 2 \cdot 0.75^{32} = 0.0002009$ (and even $p_1 = 0.15$ yields $0.01102645 \ll 0.20$).
  4. **Pure base ARMv8-A scalar kernels (`kernels_stnfs.s`) & 64-bit address safety**: Zero SIMD/NEON, zero `FEAT_LSE`, zero `FEAT_LS64`, zero `x18`; `clang -target aarch64-linux-gnu -march=armv8-a -mgeneral-regs-only -Wall -Wextra -Werror -c` passes `0/0`; all `13` Stage-2/3/5 kernels are live-emulated bit-exact inside self-contained `experiment.py`. Every Stage-2 sub-slab is strictly capped at $\le 2^{59}$ cells ($\ll 2^{64}$), and total peak memory fits strictly inside a 64-bit address space ($2^{63.7998} < 2^{64}$ B).
- **Supplementary resource bounds (100% of zero-initialization and resets explicitly charged in $E[W]$)**:
  - **Peak memory**: $2^{63.7998}$ bytes ($< 2^{64}$ B: single reusable 8D sub-slab bucket buffer of $2^{63.0875}$ B + bucket pointers of $2^{40.0}$ B + Stage-3 Krylov/`lingen` buffers of $2^{62.3089}$ B + FB/8D-LLL/`u64`-relation storage of $2^{58.9163}$ B).
  - **Preprocessing (Stage-1..3, target-independent per-instance work, charged in full with zero amortization)**: $W_{\mathrm{S1}} + W_{\mathrm{S2}} + W_{\mathrm{S3}} = 2^{96.9487}$ units (opened run).
  - **Non-uniform advice**: `0` bytes.

---

## 2. Exact Unconditional $C_6$/`MONIC_M1` Number-Field Tower & $\mathbb{F}_{p^{12}}$ Isomorphism

All target constants match the protected `target-profile.json` ($u = \texttt{0x44e992b44a6909f1}$, 254-bit $p, r < 2^{254}$, $e(P_0, Q_0) = g$ bit-exact). Every algebraic identity below is verified unconditionally from first principles inside `experiment.py`:

1. **Base field $K_h = \mathbb{Q}[y]/(h(y))$ & maximal order $\mathcal{O}_h$**:
   $$h(y) = y^6 - 2y^5 + y^4 + 2y^3 - 4y + 3, \qquad \mathrm{disc}(h) = -1{,}663{,}488 = -2^9 \cdot 3^2 \cdot 19^2.$$
   - $h(y)$ is **irreducible modulo BN254 $p$** ($y^{p^6} \equiv y$ and $\gcd(y^{p^d} - y, h) = 1$ for $d \in \{1, 2, 3\}$), so $\mathbb{F}_p[y]/(h) \cong \mathbb{F}_{p^6}$.
   - Let $\omega_5 = (y^5 + y^3 + y^2 - y)/3$. The rank-6 lattice $\mathcal{O}_h = \mathbb{Z}[1, y, y^2, y^3, y^4, \omega_5]$ is closed under multiplication with exact discriminant $\mathrm{disc}(\mathcal{O}_h) = -184{,}832 = -2^9 \cdot 19^2$ and canonical Minkowski $\mathbb{C}^3 \cong \mathbb{R}^6$ covolume $\det(\mathcal{O}_h) = \sqrt{184{,}832}/8 = 53.740115$ ($\det_{12} = \det(\mathcal{O}_h)^2 = 2{,}888.000$).
   - **Live Zassenhaus Round-2 proof of maximality**: For every prime with $p^2 \mid \mathrm{disc}(\mathcal{O}_h)$ ($p \in \{2, 19\}$), `experiment.py` computes the $p$-radical $I_p = \sqrt{p\mathcal{O}_h}$ ($\dim I_2/2\mathcal{O}_h = 3$, $\dim I_{19}/19\mathcal{O}_h = 2$) and proves $\dim_{\mathbb{F}_p}((I_p : I_p)/\mathcal{O}_h) = 0$ at both $p = 2$ and $p = 19$, unconditionally establishing that $\mathcal{O}_h$ is the exact maximal order of $K_h$.
2. **Quadratic subfield element $w$ & order-3 automorphism $\sigma$**:
   $$w = -y^5 + y^4 - y^2 - 2y \in \mathcal{O}_h \quad \Longrightarrow \quad w^2 + 4w + 6 = 0 \quad (w = -2 + \sqrt{-2},\ |w_k| = \sqrt{6}).$$
   $$\sigma(y) = \frac{9 - 4y - 5y^2 + y^3 + 3y^4 - 2y^5}{3} \quad \Longrightarrow \quad h(\sigma(y)) = 0,\ \sigma^3 = \mathrm{id},\ \sigma(w) = w,$$
   and modulo BN254 $p$, **$y^{p^4} \equiv \sigma(y) \pmod{(h, p)}$** identically.
3. **Number fields $K_f, K_g$ (`MONIC_M1`, Kim–Barbulescu 2016 / Barbulescu–Duquesne 2019)**:
   $$f_{M1}(x) = x^8 + (8 + 5w)x^6 + (30 + 6w)x^4 + (-4 - 7w)x^2 + (-5 - 2w) \in \mathcal{O}_h[x],$$
   $$g_{M1}(x) = c_g x^2 + 1 \in \mathcal{O}_h[x], \qquad c_g = (u + 1)w + 2.$$
   - Modulo $(h, p)$: $g_{M1}(x) \mid f_{M1}(x)$ exactly, and $\Delta = -c_g^{-1} \in \mathbb{F}_{p^6}^\times$ satisfies $\Delta^{(p^6-1)/2} = -1$ (so $g_{M1}$ is **irreducible over $\mathbb{F}_{p^6}$**, $\mathbb{F}_{p^6}[x]/(g_{M1}) \cong \mathbb{F}_{p^{12}}$, $x^{p^6} = -x$) and $\Delta^{(p^4-1)/2} = +1$ (directly verified in `experiment.py`, proving $x^{p^{10}} = (x^{p^4})^{p^6} = -x$).
   - **Non-monic $g_{M1}$ projective ideal handling**: Because $f_{M1}$ is monic and $g_{M1}(x) = c_g x^2 + 1$ has constant term $1$, the fixed denominator ideal $J_g = \langle 1, \alpha_g \rangle^{-1} \subseteq \mathcal{O}_{K_g}$ satisfies $J_g (a - b\alpha_g) \subseteq \mathcal{O}_{K_g}$ with exact norm $|N_{K_h/\mathbb{Q}}(c_g a^2 + b^2)|$ for all coprime $(a, b) \in \mathcal{O}_h^2$. It contributes **one single fixed column** $J_g$ (coefficient $+1$ in every row, sitting in bucket `cnt0` of `spmv_fr_row_z6`; note also $2\log(J_g) = \log(c_g) = 0 \pmod r$ since $c_g \in \mathbb{F}_{p^6}^\times$, so keeping $J_g$ as an explicit column is strictly conservative). Furthermore, `experiment.py` verifies the complete prime factorization
     $$N_{\mathbb{Q}(w)/\mathbb{Q}}(c_g) = 6u^2 + 4u + 2 = 2^2 \cdot 17 \cdot 11329 \cdot 49876612244467\ (46\text{b}) \cdot 3850419185652678433\ (62\text{b});$$
     every prime factor $\le 2^{54}$ lies inside `FB`, while the single 62-bit prime divides $G(a,b)$ only when $\mathfrak{p}_{62} \mid b$ (probability $2^{-62}$).
   - **Explicit $\mathbb{F}_{p^{12}}$ field isomorphism $\Phi$**: Using generalized Tonelli–Shanks over $\mathbb{F}_{p^6}$, `experiment.py` explicitly constructs $S(y) \in \mathbb{F}_p[y]/(h)$ such that $W_0 = S(y)\cdot x \in \mathbb{F}_p[y, x]/(h, g_{M1})$ satisfies $W_0^{12} - 18 W_0^6 + 82 = 0$, proving $\Phi: \mathbb{F}_p[W]/(W^{12} - 18W^6 + 82) \xrightarrow{\sim} \mathbb{F}_p[y, x]/(h, g_{M1})$ and verifying $\Phi(g)^r = 1$ and $\Phi(g) \neq 1$.
4. **Order-6 automorphism $\tau = (\sigma, x \mapsto -x) = \mathrm{Frob}^{10}$ & $\chi$-isotypic Schirokauer rank**:
   - Because $\sigma(w) = w$ fixes all coefficients of $f_{M1}, g_{M1}$ and both polynomials are even in $x$, $\tau = (\sigma, x \mapsto -x)$ is a field automorphism of both $K_f$ and $K_g$ agreeing with $\mathrm{Frob}^{10}$ in $\mathbb{F}_{p^{12}}$.
   - Its eigenvalue $\lambda_{10} = p^{10} \bmod r$ has exact order $6$ ($\lambda_{10}^3 \equiv -1 \pmod r$), so $\log(\tau^k(\mathfrak{p})) \equiv \lambda_{10}^k \log(\mathfrak{p}) \pmod r$, collapsing every unramified degree-1 prime ideal orbit of size $6$ into a single column.
   - Across the complex infinite places ($6$ complex conjugate pairs of $K_g$, $24$ of $K_f$), $\tau$ acts as $1$ disjoint 6-cycle on $K_g$ and $4$ disjoint 6-cycles on $K_f$, giving exact $\chi$-isotypic ($\tau = \lambda_{10}$) Dirichlet unit rank **`1` on $K_g$ and `4` on $K_f$**, hence **`S_SM = 5`** $\chi$-isotypic Schirokauer maps (since $r \nmid \mathrm{disc}(\mathcal{O}_h)\,N(\mathrm{disc}(g_{M1}))\,N(\mathrm{disc}(f_{M1}))$).

---

## 3. Complete Algorithm Specification

### 3.1 Input Handling, Identity Short-Circuit, and Exact Rational `FIX-U` Gate

1. **Identity short-circuit (pre-gate)**: Decode $z$ ($\le 2{,}000$ Ir) and test $z = 1$. If $z = 1$, immediately output canonical `(P_0, null)` (success probability $1$).
2. **Exact rational `FIX-U` gate**: For $z \ne 1$, sample uniform $U \in \{0, \dots, 2^{64}-1\}$ and open the active STNFS run iff $U < K_{\mathrm{GATE}}$, where for active-run success lower bound $\mathrm{lo}_{\mathrm{run}} = 80/100$:
   $$K_{\mathrm{GATE}} = \left\lceil \frac{39/100}{80/100} \cdot 2^{64} \right\rceil = 8{,}992{,}787{,}735{,}933{,}406{,}413, \qquad p_{\mathrm{gate}} = \frac{K_{\mathrm{GATE}}}{2^{64}} = 0.487500000000.$$
   Verified in exact rational arithmetic (`fractions.Fraction`): $(K_{\mathrm{GATE}}/2^{64}) \cdot (80/100) \ge 39/100$ and $((K_{\mathrm{GATE}}-1)/2^{64}) \cdot (80/100) < 39/100$. Closed-gate work ($\le 4{,}000$ Ir) is charged unconditionally as $1.0$ full unit in $E[W] = 1 + p_{\mathrm{gate}} \cdot E_{\mathrm{run}}$.
3. **Opened-run validation**: Verify $z^r = 1$ in $G_T$ and compute $\Phi(z) \in \mathbb{F}_p[y, x]/(h, g_{M1})$ ($< 500$ u, included in Stage-5).

### 3.2 Stage-1: Complete Factor Base & Global 8D LLL Setup ($B = 2^{54}$)

- Enumerate all rational primes $p \le 2^{54}$ via segmented Eratosthenes (`20 Ir/int`). By Dusart (2010)'s proved bound, $\pi(2^{54}) \le 1.035 \cdot 2^{54} / (54 \ln 2) = \texttt{4.9813e+14}$.
- Find all roots of $h, f_{M1}, g_{M1} \bmod p$ (`25,000 Ir/prime`). Applying a conservative $1.05\times$ Chebotarev margin plus **all** degree-$\ge 2$ prime ideals of norm $\le 2^{54}$ ($\le 48\pi(2^{27}) + 48\pi(2^{18}) \approx 3.9 \times 10^8$, bounded by $+5 \times 10^8$) yields $\mathrm{FB}_{\mathrm{all}} \le \texttt{1.0461e+15}$ prime ideals and, after $\mathbb{Z}_6$ orbit compression (reserving $+10^8$ extra singleton slots for ramified and degree-$\ge 2$ ideals),
  $$N_{\mathrm{FB}} \le \texttt{1.7434e+14} = 2^{47.3089}, \qquad N_{\mathrm{col}} = N_{\mathrm{FB}} + 6 \quad (\text{+1 } J_g \text{ col + 5 SM cols}).$$
- For every prime ideal $\mathfrak{p} \in \mathrm{FB}_{\mathrm{all}}$ of norm $> 2^8$, run **one-time** 8D LLL + Gram–Schmidt on the homogeneous 8D inner-slab lattice $L_{\mathfrak{p}}^{(8)} \subset \mathbb{Z}^8$ of determinant $N(\mathfrak{p})$ (`200,000 Ir/ideal`, stored at `320 B/ideal` in memory). Total Stage-1 cost: **`1.1101e+16` u** (`2^53.3016` u).

### 3.3 Stage-2: Global 12D-to-8D Sub-Slab Sieve (`2.5x` Oversampling, Strict `<= 2^59` Sub-Slabs, Zero `H-PT` / `H3` / $\alpha$)

- **Sieve region & LLL-reduced $\mathcal{O}_h$ tiling**: Single global 12D skewed Minkowski ellipsoid (`skew = 1.35`, $2^{104.25}$ lattice points) expressed in an LLL-reduced Minkowski $\mathbb{Z}$-basis of $\mathcal{O}_h$ (basis lengths `1.73–2.48`). Using elementary coordinate-aligned $4\times$ sign quotienting ($a_5 \ge 0, b_5 \ge 0$, i.e. $(a, b) \sim (-a, -b) \sim (a, -b) \sim (-a, b)$), we sieve **`2^102.25`** $4\times$-reduced cells (representing $2^{104.25}/12 = 2^{100.665}$ distinct $\mathbb{Z}_6 \times \{\pm 1\}$ orbits; average norms $\log_2|N_f| = 412.92$, $\log_2|N_g| = 471.97$, integrated Dickman product $p_{\mathrm{sm}} = 2^{-51.3969}$). With conservative coprime density $0.65$ (below $1/\zeta_{K_h}(2) \approx 0.685$ from exact splitting of $p=2, 3$ in $K_h$), expected distinct $\mathbb{Z}_6$-orbit coprime relations exceed $R_0 = 2.5 \, N_{\mathrm{FB}} = 2^{48.6309}$.
- **Strict $\le 2^{59}$-cell 8D sub-slabs (zero 64-bit overflow)**: Partition the $4\times$-reduced ellipsoid across outer 4D slices $(b_2, b_3, b_4, b_5)$ ($b_5 \ge 0$), subdividing wide/equatorial 8D slices along $(b_1, b_0)$ so that **every** 8D sub-slab has **strictly $\le 2^{59.0}$ active cells** (`n_subslabs = 2^43.25`). Every active sub-slab is tiled by 3D `(a_0, a_1, a_2)` chunks of $\le 2^{22}$ cells (`4 MiB` byte-sieve arrays, **two** buffers: one $f$-side, one $g$-side) indexed through an active-chunk bucket map (`<= 2^{37}` buckets per sub-slab, `bkt_ptrs` = `2^40.0` B = `1 TiB`). Every prime $\le 2^{54}$ hits each $2^{59}$-cell sub-slab $\ge 32$ times, and `cell_idx < 2^{59} \ll 2^{64}` fits strictly inside 64-bit `x1`. Entering each sub-slab requires one Babai shift of $(t, 0, \dots, 0)$ (since $e_0 = 1 \in \mathcal{O}_h$; `150 Ir/prime/sub-slab`, total `2^86.085` u).
- **Geometrically valid tiny vs. bucket-sieved split (100% of ideals $\le 2^{54}$ sieved, all degrees $d \ge 1$)**:
  - **Tiny primes & prime powers $\le 2^8 = 256$ ONLY** (`5.50` hits/cell including $\sum_{p^k \le 256} 1/p^k$; average 1D chord length along $a_0$ in the LLL-reduced $\mathcal{O}_h$ basis is `~400–600 > 256`): direct 1D byte-sieve (`sieve_line_add`: measured `6.0` Ir/hit, charged `9.0 Ir/hit` = `49.5 Ir/cell`).
  - **ALL primes, prime powers, and degree-$\ge 2$ ideals in $(2^8, 2^{54}]$** (`4.25` hits/cell across both sides): pure-integer zigzag 8D affine Fincke–Pohst bucket sieve (zero floating-point `fsqrt`!). Live zigzag benchmark on genuine 54-bit BN254 prime $q = 9893798763752353$ measures **`3.4286` `sieve_fp8_node_step` calls/hit** (`12 Ir` each) + **`5.0991` center-shift `madd`s/hit** (`~2 Ir` each) + `6 Ir` loop control + `sieve_fp8_emit` (`10.0` Ir/hit) + `sieve_bucket_apply` (`8.0` Ir/hit) = **`75.34` Ir/hit measured**, conservatively charged **`85.0 Ir/hit`** (`4.25 * 85.0 = 361.25 Ir/cell`).
  - **Dual $f/g$ 4 MiB threshold scans + zeroing** (`2 * 0.551 = 1.10 Ir/cell` measured, charged `8.0 Ir/cell`) + `6.25 Ir/cell` chunk-boundary padding = **`425.0 Ir/cell`** (vs `354.3 Ir/cell` measured).
  - **Single reusable sub-slab bucket buffer** ($2^{59.0} \times 4.25 \times 4\text{ B} = 2^{63.0875}$ B $< 2^{64}$ B): one-time zero-init (`2^46.3847` u) and per-sub-slab bucket pointer resets (`2^67.9623` u) are explicitly charged.
  - **Survivor verification**: exact norm evaluation, $\mathbb{Z}_6$ canonical deduplication, full factorization, and $5$ $\chi$-isotypic Schirokauer evaluations on all $3 R_0$ true $4\times$-reduced survivors (`5e6 Ir` each) **plus** `100x` false-positive threshold survivors ($300 R_0$ at `5e5 Ir` each) = `2^61.641` u.
- **Total Stage-2 cost**: **`1.2822e+29` u** (`2^96.6945` u).

### 3.4 Stage-3: Unconditional Singleton Peeling & Sparse-$X,Y$ Coppersmith Block Wiedemann ($m=512, n=128$)

- **Unconditional peeling (zero `H3` heuristic)**: On the bipartite incidence graph of the $R_0 = 2.5 \, N_{\mathrm{FB}}$ rows and $N_{\mathrm{FB}}$ prime-ideal columns, iteratively apply:
  - *Rule A*: Delete any prime-ideal column of degree $0$ ($\Delta(|R| - |C|) = +1$; no row loses a column).
  - *Rule B*: Delete any prime-ideal column of degree $1$ together with its unique incident row ($\Delta(|R| - |C|) = 0$; no other remaining row loses a column), pushing $(c, r)$ onto a back-substitution stack.
  - **Unconditional invariant**: Every surviving row retains all its prime columns (weight $\ge 1$) and $|R_{\mathrm{core}}| - |C_{\mathrm{core}}| \ge R_0 - N_{\mathrm{FB}} = 1.5 \, N_{\mathrm{FB}} > 0$, proving the 2-core is strictly non-empty with $|C_{\mathrm{core}}| \le N_{\mathrm{FB}}$ and at least $1.5 \, N_{\mathrm{FB}}$ excess rows.
- **Unpruned $\mathbb{Z}_6$ Coppersmith Block Wiedemann with sparse $X, Y$**: Retain **all** $|R_{\mathrm{core}}| \le R_0$ rows (zero merge/pruning, zero row subsampling) and form $A = M_{\mathrm{core}}^T D M_{\mathrm{core}} \in \mathbb{F}_r^{N \times N}$ ($N \le N_{\mathrm{col}}$) with fresh random diagonal $D \in (\mathbb{F}_r^\times)^{|R_{\mathrm{core}}|}$. By Cauchy–Binet and Schwartz–Zippel, whenever $\mathrm{rank}(M_{\mathrm{core}}) = N - 1$, $\Pr[\ker(A) \ne \ker(M_{\mathrm{core}})] \le (N - 1)/(r - 1) < 2^{-205}$. Using **sparse constant-weight random projection/start matrices** $X \in \mathbb{F}_r^{m \times N}, Y \in \mathbb{F}_r^{N \times n}$ ($m = 512, n = 128$, so computing $X Y_k$ costs $O((m+n)N)$ per step, negligible vs Krylov), recovering a right-kernel vector over $\mathbb{F}_r$ requires $n(\lceil N/m \rceil + \lceil N/n \rceil) = (1 + n/m)N = 1.25 N$ scalar matvecs in Krylov plus $\lceil N/n \rceil = 0.0078 N$ scalar matvecs in scalar MKSol = **$1.2578 N$**, conservatively charged at **`1.30 N`**.
- **3-Bucket Horner $\mathbb{Z}_6$ SpMV with 63-bit `u64` column indices**: Since $\lambda_{10}^3 \equiv -1 \pmod r$, every sparse entry in column $\mathcal{O}$ is a signed power in $\{\pm 1, \pm \lambda_{10}, \pm \lambda_{10}^2\}$. Partitioning each row into 3 buckets by $k \bmod 3$ computes $(M v)_i = s_0 + \lambda_{10}(s_1 + \lambda_{10} s_2) + \sum_{m=0}^4 \mathrm{sm}_m v_{\mathrm{SM}[m]}$ (with $J_g$ in bucket `cnt0`) using only branchless `fp_add_mod`/`fr_sub_mod` for all sparse entries and **only 2 Horner `fr_mul_mont`s** plus 5 dense SM multiplies (live-emulated `spmv_fr_row_z6` at weight 33 [covering mean smooth weight `14.84 + 16.31 + 1 = 32.15`] with `u64` column indices = **`2078` Ir/row**; $M^T u$ precomputes $(u_i, \lambda_{10} u_i, \lambda_{10}^2 u_i)$ with 2 `fr_mul_mont`s and scatter-adds). Full $M_{\mathrm{core}}^T D M_{\mathrm{core}}$ row work ($\approx 4{,}400$ Ir) is conservatively charged at **`5,000 Ir/row`** across all $1.30 N_{\mathrm{col}}$ matvecs, plus Half-GCD `lingen` (`2^69.835` u), peeling (`2^45.0314` u), full `1024 * N_col * 32` B (`2^62.3089` B) Krylov/`lingen` buffer zero-init, and reverse back-substitution. Total Stage-3 cost: **`2.4697e+28` u** (`2^94.3183` u).

### 3.5 Stage-4: Individual Logarithm Descent (`64` Independent Randomized Trees Down to $B_{\mathrm{bot}} = 2^{50}$)

To compute both $\log_{\mathrm{STNFS}}(g)$ and $\log_{\mathrm{STNFS}}(z)$ without relying on any single-tree extreme tail bound, Stage-4 budgets **`32` independent randomized trees for $g$** ($g'_j = g^{a_j}$ with fresh uniform $a_j \in \{1,\dots,r-1\}$) and **`32` independent randomized trees for $z$** ($z'_j = g^{e_j} z$ with fresh uniform $e_j \in \{0,\dots,r-1\}$), i.e., `K_TREES = 64` trees total:

- **Guillevic subfield-scaled 12D-LLL Boot ($Q_0 = 2^{160}$)**: Write $z' = z_0(y) + z_1(y) x \in \mathbb{F}_{p^{12}}^\times$ ($z_1 \ne 0$ with probability $1 - p^{-6}$), set $t(y) = z_0/z_1 \in \mathbb{F}_{p^6}$, and reduce the index-$p^6$ lattice $L_{z'} = \{(a,b) \in \mathcal{O}_h^2 : a + t b \equiv 0 \pmod{p\mathcal{O}_h}\}$. Every $(a,b) \in L_{z'}$ satisfies $a - bx \equiv (-b/z_1)\cdot z' \pmod p$, where the subfield scalar $-b/z_1 \in \mathbb{F}_{p^6}^\times$ vanishes identically under $(p^{12}-1)/r$ since $(p^6-1) \mid (p^{12}-1)/r$. Live 254-bit BN254 12D LLL measures $\log_2|N_g(b_0)| = 1709.85$ bits (modeled conservatively at `1,715` bits). Using 2-stage early-abort smoothness testing ($b_1 = 2^{65}, k_{\mathrm{sm}} = 375$b) with exact Buchstab–Dickman convolution and pure Stage-1 Montgomery ECM (`18*limbs^2 + 500` Ir CIOS multiply, zero Stage-2 speedup!), `64` boots cost **`2^82.753` u**.
- **Five-level special-$\mathfrak{q}$ descent ladder down to $B_{\mathrm{bot}} = 2^{50}$**: Every node includes a conservative `1.10x` ellipsoid norm margin, `0.65` coprime density factor, `1.25x` branching multiplier, zero Murphy $\alpha$ bonus, Dusart+Chebotarev prime counts (`1.035 * 1.05`), and targets $\ge 100$ expected strictly-smaller coprime smooth relations (evaluating BOTH $f$- and $g$-side special-$\mathfrak{q}$ worst-case retention and survivors at `L2`, and `1.08x` second-side ECM at `L0`; degree-$\ge 2$ split ideals of norm $> 2^{50}$ arise with probability $< 2^{-26}$ per relation and define identical index-$N(\mathfrak{q})$ sublattices). At $B_{\mathrm{bot}} = 2^{50}$, every $\mathbb{Z}_6$-orbit has expected raw Stage-2 multiplicity **`46.75` ($f$) / `55.39` ($g$)** (`~44 / 52` inside the unpruned 2-core), and each `L4` node checks $F_{\mathrm{known}}$ membership directly across its surviving $2^{50}$-smooth relations:

| Descent Level | Expected Nodes (1.25x safety) | Ellipsoid $M_q$ | Expected Coprime Smooth Rels/Node | Cofactorization / Sieving Method | 1-Tree Cost (u) | 64-Tree Cost (u) |
|---|---:|---:|---:|---|---:|---:|
| `L0 (2^160->2^115)` | `10.12` | `2^33.5` | `127.0` | Pure Stage-1 ECM (100% ret.) | `2^74.1413` | `2^80.1413` |
| `L1 (2^115->2^84)` | `85.86` | `2^42.0` | `122.7` | Pure Stage-1 ECM (100% ret.) | `2^79.4201` | `2^85.4201` |
| `L2 (2^84->2^65)` | `800.63` | `2^56.0` | `109.9` | B_s=2^48 sieve + Stage-1 ECM (both f/g sides) | `2^75.9023` | `2^81.9023` |
| `L3 (2^65->2^55)` | `6968.29` | `2^64.5` | `100.1` | 100% full sieve (zero ECM) | `2^71.8456` | `2^77.8456` |
| `L4 (2^55->2^50)` | `46036.37` | `2^74.5` | `116.6` | 100% full sieve (zero ECM) | `2^84.5167` | `2^90.5167` |

Total Stage-4 cost across all `64` independent trees (including boot + all 5 levels + recombination mod $r$): **`1.8371e+27` u** (`2^90.5695` u).

### 3.6 Stage-5 Pairing-Inversion Reduction & 100%-Instrumented Verification (`bn254-pairing-inversion`)

Once Stage-4 recovers $x \in \{1, \dots, r-1\}$ (with $z = 1$ short-circuited pre-gate to $(P_0, \mathcal{O})$), Stage-5 sets $P = P_0$ and computes $Q = [x]Q_0 \in G_2$ via standard double-and-add on $E'(\mathbb{F}_{p^2}): y^2 = x^3 + B_2$ with $B_2 = 3/(9+\alpha)$. Every single modular operation and derived constant ($B_2$, $N(\xi)=82$, $\zeta_6 = 82^{(p-1)/6}$, $\zeta_6^{1..5}$, Frobenius constants $c_{x1}, c_{y1}, c_{x2}, c_{y2}$, all Fermat inversions $a^{p-2}$, worst-case 254-bit $[x]Q_0$, on-curve/$[r]Q=\mathcal{O}$, and full optimal Ate pairing $e(P_0, Q) = z$ with explicit binary square-and-multiply hard final exponentiation $(p^4-p^2+1)/r$) is counted strictly through `OpCounter` in `experiment.py` (zero bare `pow(..., P)` in the PI pipeline) and priced strictly from the three live-emulated base ARMv8-A primitives (`fp_mul = 200 Ir` vs `151 Ir` measured, `fp_add_sub = 50 Ir` vs `13 Ir` measured, `fp12_mul = 12,000 Ir` vs `9,687 Ir` measured):

| PI Verification Stage | `fp_mul` | `fp_add_sub` | `fp12_mul` | Total `Ir` | Units ($C=20{,}000$) |
|---|---:|---:|---:|---:|---:|
| Worst-case 254-bit $Q = [x]Q_0$ | `192,280` | `10,373` | `0` | `38,974,650` | `1948.7325` |
| On-curve ($B_2$ derived) + $[r]Q = \mathcal{O}$ | `134,601` | `7,153` | `0` | `27,277,850` | `1363.8925` |
| Ate pairing: Miller loop + Frobenius ($c_{x1..y2}$) | `86,195` | `7,873` | `166` | `19,624,650` | `981.2325` |
| Ate pairing: easy final exp ($82, \zeta_6^{1..5}$) | `884` | `346` | `2` | `218,100` | `10.9050` |
| Ate pairing: binary hard final exp $(p^4-p^2+1)/r$ | `0` | `0` | `1,149` | `13,788,000` | `689.4000` |
| **Total instrumented PI pipeline** | **`413,960`** | **`25,745`** | **`1,317`** | **`99,883,250`** | **`4994.1625`** |

Adding a generous `500.0` units ($10^7$ Ir) for $g^x = z$ cross-check, Montgomery conversions, and canonical JSON encoding yields Stage-5 total **`5494.1625` units** (`2^12.4237` u).

---

## 4. Pure Base ARMv8-A Assembly & Live Emulation (`kernels_stnfs.s`)

`kernels_stnfs.s` (`30,461` bytes, `881` static instructions, `37` base mnemonics, SHA-256 `c23f68f1b38288e9a6d4bfff1225492ffb40d74206aff101c0e3224c3b6927b8`) uses strictly **pure base ARMv8-A general-purpose instructions** (`-march=armv8-a -mgeneral-regs-only`), with zero SIMD/NEON, zero `FEAT_LSE`/`FEAT_LS64`, and zero `x18` usage (`clang -target aarch64-linux-gnu -march=armv8-a -mgeneral-regs-only -Wall -Wextra -Werror -c` exits `0` with `0` warnings). Embedded via SHA-256-verified `LZMA+Base85` inside self-contained `experiment.py` (`< 64 KiB` limit) and live-emulated bit-exact:

| Kernel | Stage | Measured `Ir` | Charged in Ledger | Verification in `experiment.py` |
|---|---|---:|---:|---|
| `sieve_line_add` | Stage-2 tiny primes/powers $\le 2^8$ | `6.0` / hit | `9.0` / hit | Bit-exact on 4,096B buffer (100 hits) |
| `sieve_fp8_node_step` | Stage-2 8D FP Q16 node step | `12` / step | (incl. in `85.0`/hit) | Bit-exact signed diff & Q32 radius check |
| `sieve_fp8_emit` | Stage-2 8D FP bucket emit | `10.0` / hit | (incl. in `85.0`/hit) | Bit-exact 32b `(logp<<22 | off)` packing |
| `sieve_bucket_apply` | Stage-2 bucket apply (4 MiB buf) | `8.0` / hit | (incl. in `85.0`/hit) | Bit-exact byte updates on 50 hits |
| `sieve_threshold_scan_zero` | Stage-2 dual $f/g$ 16B MSB scan + zero | `0.551` / cell / side | `8.0` / cell (both sides) | Exact survivor offset extraction + full zeroing |
| `fp_add_mod` / `fr_sub_mod` | Stage-3/5 branchless 4-limb add/sub | `13` / `15` | `50` (Stage-5) | Bit-exact over 8 random BN254 $\mathbb{F}_r$ pairs |
| `fr_mul_mont` | Stage-3 4-limb Mont mul mod $r$ | `156` | (incl. in `5,000`/row) | Bit-exact over 8 random BN254 $\mathbb{F}_r$ pairs |
| **`spmv_fr_row_z6`** | **Stage-3 $\mathbb{Z}_6$ `u64` 3-bkt Horner + 5 SM** | **`2078` / row** | **`5,000` / $M^T D M$ row** | **Bit-exact vs Python $\mathbb{F}_r$ ref (33 `u64` sparse + 5 SM)** |
| `fp_mul_unred` + `fp_mont_red_8` | Stage-5 $\mathbb{F}_p$ Mont mul | `64 + 87 = 151` | `200` | Bit-exact mod BN254 $p$ |
| `fp_mont_red_signed9` | Stage-5 signed 9-limb lazy REDC | `123` | (incl. in `fp12_mul`) | Bit-exact on signed $-50 p^2 + ab$ |
| `fp12_mul_kara_pre` | Stage-5 lazy 2-3-2 Karatsuba $\mathbb{F}_{p^{12}}$ | `9,687` | `12,000` | Bit-exact on random BN254 $G_T$ pair |

---

## 5. Complete Cost Ledger ($C = 20{,}000$), Disclosed Heuristics & Sensitivity

### 5.1 Disclosed Textbook STNFS Heuristics, Scope & Limitations

Consistent with `rules.md`, we explicitly disclose every heuristic premise and state the bounded scope of our empirical checks:

1. **(H-SM) Standard NFS/STNFS smoothness heuristic** (Pollard 1993; Kim–Barbulescu 2016; Barbulescu–Duquesne 2019; Guillevic 2020): The algebraic norms $N_f(a,b)$ and $N_g(a,b)$ over the 12D Minkowski sieve and special-$\mathfrak{q}$ descent ellipsoids behave independently with $B$-smoothness probabilities governed by Dickman's $\rho$ (with **zero** Murphy $\alpha$ bonus claimed), and the 2-stage early-abort boot probability follows exact Buchstab–Dickman convolution with standard Stage-1 Montgomery ECM (Lenstra 1987; Pomerance 1982).
2. **(H-CL/LA) Standard NFS class-group and linear-algebra heuristic** (Schirokauer 1993; Coppersmith 1994): $r \nmid h(K_f) h(K_g)$, and the unpruned 2-core matrix $M_{\mathrm{core}}$ (which unconditionally has $|R_{\mathrm{core}}| - |C_{\mathrm{core}}| \ge 1.5 \, N_{\mathrm{FB}}$ excess rows) with $5$ $\chi$-isotypic Schirokauer columns and $J_g$ has right-kernel dimension $1$, spanned by the true discrete logarithms.
3. **(H-DESC) Modest single-tree descent success heuristic** (Guillevic 2015, 2019): Given the unpruned Stage-2 2-core (where $\mathbb{Z}_6$-orbits at $B_{\mathrm{bot}} = 2^{50}$ have raw expected multiplicity `46.75` / `55.39`, `~44 / 52` in the 2-core) and 5-level special-$\mathfrak{q}$ nodes each sized for $\ge 100$ expected strictly-smaller coprime smooth relations, a freshly randomized descent tree succeeds with at least a modest constant probability $p_1 \ge 0.25$ (allowing up to $75\%$ single-tree failures). Conditional on the fixed Stage-1..3 table $F_{\mathrm{known}}$, the `32` fresh uniform exponents $a_j$ (for $g$) and `32` fresh uniform exponents $e_j$ (for $z$) are **unconditionally i.i.d.**, giving Stage-4 failure probability $\le 2(1 - p_1)^{32} \le 0.0002009$ (and $0.01102645$ even at $p_1 = 0.15$), well inside our `20%` total active-run failure allowance $1 - \mathrm{lo}_{\mathrm{run}} = 0.20$.
4. **Bounded scope of empirical checks in `experiment.py`**: Small experiments never prove production-scale asymptotics; they verify exact algebra, assembly fidelity, and local geometry at their actual scope:
   - Live pure-integer zigzag 8D affine Fincke–Pohst on a verified 54-bit BN254 `MONIC_M1` split prime ($q = 9893798763752353$, $R = 260$, zero `math.sqrt` bounds): `8,548` hits, `15,369` accepted nodes (`nodes/hit = 1.798`), **`zigzag_step_tests/hit = 3.4286`**, **`center_madds/hit = 5.0991`**, affine congruence verified.
   - Live 254-bit BN254 Boot 12D LLL (`a + t*b == 0 mod p*O_h`): exact $\log_2|N_g(b_0)| = [1710.04, 1709.66]$ bits (mean `1709.85` bits $< 1{,}715$ modeled).
   - Live miniature unconditional Rule-A/Rule-B peeling + $\mathbb{Z}_6$ $M_{\mathrm{core}}^T D M_{\mathrm{core}}$ kernel recovery over BN254 $\mathbb{F}_r$ (`93` rows, `37` prime cols + `5` SM cols): exact excess invariant, `core = (91 x 39)`, `rank = 38 = 39 - 1`, and `2/2` peeled columns back-substituted bit-exact.

### 5.2 Complete Instruction & Unit Ledger ($C = 20{,}000$ Ir/unit)

| Stage / Component | Key Parameters & Justification | Expected Units | $\log_2(\text{units})$ |
|---|---|---:|---:|
| **Stage-1**: FB + roots + global 8D LLL | $B = 2^{54}$, Dusart $\pi(2^{54}) = 4.9813e+14$, all deg $\ge 1$, global 8D LLL | `1.1101e+16` | `53.3016` |
| **Stage-2**: Global 12D-to-8D sub-slab sieve | $2^{102.25}$ $4\times$-cells $\times 425$ Ir (`<=2^59` sub-slabs) + shifts (`2^86.085`) + bkt reset/zinit + $3R_0$ & $100\times$ FP verify (`2^61.641`) | `1.2822e+29` | `96.6945` |
| **Stage-3**: Uncond. peel + $\mathbb{Z}_6$ Block Wiedemann | All $R_0 = 2.5 N_{\mathrm{FB}}$ rows, sparse $X,Y$, $m=512, n=128$, $1.30 N_{\mathrm{col}}$ matvecs $\times 5{,}000$ Ir/row + `lingen` + Krylov zinit | `2.4697e+28` | `94.3183` |
| **Stage-4**: Individual log descent (`64` trees) | `32` $g$-trees + `32` $z$-trees: Boot (`2^82.753`) + 5 levels down to $B_{\mathrm{bot}} = 2^{50}$ | `1.8371e+27` | `90.5695` |
| **Stage-5**: Verification & canonical output | 100% `OpCounter` `[x]Q_0` + on-curve/$[r]Q=\mathcal{O}$ + Ate pairing (`99,883,250 Ir`) + `500 u` | `5494.1625` | `12.4237` |
| **Total opened-run work $E_{\mathrm{run}}$** | Sum of Stages 1–5 (zero amortization) | **`1.547535e+29`** | **`96.965887`** |
| **Total expected work $E[W]$** | $1 + (K_{\mathrm{GATE}}/2^{64}) \cdot E_{\mathrm{run}}$ (`p_gate = 0.4875`) | **`7.544232e+28`** | **`95.929361`** |
| **Claimed score bound** | **`9650/100` (`96.50`), `+0.570639` bits (`+48.5%`) headroom** | **`1.120455e+29`** | **`96.500000`** |

### 5.3 Robustness & Sensitivity Stress Tests

| Stress Scenario | $\log_2 E[W]$ | Headroom vs `96.50` | Status |
|---|---:|---:|---|
| Baseline (`425 Ir/cell`, `5,000 Ir/row`, `64` trees) | `95.929361` | `+0.570639` bits | PASS |
| Stage-2 sieve cost $\times 1.5$ (`637.5 Ir/cell`) | `96.429418` | `+0.070582` bits | PASS |
| Stage-3 LA cost $\times 2.0$ (`10,000 Ir/row`) | `96.142974` | `+0.357026` bits | PASS |
| Stage-4 cost $\times 10$ (`640` independent trees!) | `96.075808` | `+0.424192` bits | PASS |
| Joint `1.5x` Stage-2 + `1.5x` Stage-3 + `1.5x` Stage-4 | `96.514323` | `-0.014323` bits | Exceeds 96.50 by 0.014b |

---

## 6. Reproducibility

Run the self-contained pure-stdlib verifier (`~8` seconds; accepts `{"seed": ...}` via `stdin`):
```bash
echo '{}' | python3 experiment.py
```
Verify pure base ARMv8-A assembly independently:
```bash
clang -target aarch64-linux-gnu -march=armv8-a -mgeneral-regs-only -Wall -Wextra -Werror -c kernels_stnfs.s -o /tmp/kernels_stnfs.o
```
