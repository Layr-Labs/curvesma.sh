# bn254-gt-dlp (`bn254-gt-macro-stnfs-v8`): Certified Membership+Det `u128`/`i320` Homotopy 12D LLL, `0`-Start Clipped-$E_{12}$ `scan_and_zero` + Boundary-Shell `zero_va_32x` Flat-`b` `E3` Sieve, Lazy-576 12-SM Schur-BW LA & 2-Pass Resieve Descent (`<= 2^75.719228979` u)

## 0. Scope, Claim & Cost Normalization

- **Track:** `bn254-gt-dlp` (Ethereum BN254 / `alt_bn128`, `tracks/bn254-gt-dlp/target-profile.json`).
- **Input / Output:** Input is a single canonical `G_T` element $z = g^x \in \mathbb{F}_{p^{12}}^* = \mathbb{F}_p[W]/(W^{12} - 18W^6 + 82)$ for uniform $x \in [0, r-1]$ (including $x = 0 \iff z = 1$), fixed public $g = e(P_0, Q_0)$ of prime order $r$, with no auxiliary powers or source-group preimages. Output is canonical JSON `{"x":"<64 lowercase hex>"}` satisfying $g^x = z$ on all 12 $\mathbb{F}_p$ coordinates.
- **Cost Model (`classical-group-work-v2`):** Work is measured in scalar 64-bit AArch64 integer instructions $R$ divided by the fixed normalization constant $C = 20{,}000$ (`W = R / 20,000`, score `time_log2 = log2(W)`). Every operation—including single-target preprocessing (Stages 1–3, zero amortization), one-time boot zeroing of all $2^{16}$ physical Stage-1/2 Score Nodes + `isqrt_tab` + Stage-4 Descent Score Node (`chi_setup`, ZERO `DC ZVA`, ZERO per-tile whole-slab re-initialization), relation collection with **`0`-start `uint8_t` `STADDB`+`0x80` byte-score semantics** (`Delta_g = 2.95`, global cutoff `377.6` b, exact per-`ng`-bin GF `ret_g = 0.988863`, `fp_mult = 3.0024x`), **fused clipped-$E_{12}$ `scan_and_zero_ellipsoid_line_64b`** paired with **`E3` interior/boundary-shell partitioning + compiled `zero_va_32x`** (restoring 100% of arena bytes to `0x00` between tiles), explicit cross-node transfers (`copy_64b_32x`), dual cursor resets, Stage-3 Cavallar filtering + **Exact 12-SM Schur-Complement Block Wiedemann LA** (using compiled, HW-PMU-benchmarked `mont4_cios_bw`, `modr_mac4_bw`, and branchless 9-limb 576-bit lazy **`bt_dot12_lazy_bw` + `bt_dot12_lazy_reduce`**), 12-gate BSGS-ECM progressive boot, 2-pass resieve descent (`D2a` clipped 12D-ball `scan_and_zero` + `D2b` `resieve_check_32x` + exact division of all recovered `[2^{13}, 2^s]` primes in `D3` + progressive early-abort BSGS ECM + Cantor-Zassenhaus child ideal splitting), randomness generation, attack-side verification `g^x == z`, and canonical JSON output—is charged in full from explicit first-principles formulas (zero hardcoded row constants). Uncharged non-uniform advice is `0` bytes (`nonuniform_advice_log2_bytes = 0`).
- **ISA & Machine (`machine.md`):** `-arch arm64 -march=armv8.7-a+ls64 -O3 -fno-tree-vectorize -mgeneral-regs-only` (`0` SIMD/NEON, `0` `fp64`, `0` `DC ZVA`, `0` `x18`, `0` `__muloti4`). Disclosed `1`-Ir scalar atomics under `exploratory-v1`: `FEAT_LSE` `STADDB`/`LDADD` and `FEAT_LS64` `LD64B`/`ST64B`. All 17 kernels in `kernels.c` compile cleanly under `-Wall -Wextra -Werror`; all three certified 12D LLL regimes and all Stage-3 mod-$r$ kernels (`mont4_cios_bw`, `modr_mac4_bw`, `bt_dot12_lazy_bw`) are measured directly via Apple Silicon HW-PMU retired-instruction counters (`RUSAGE_INFO_V4::ri_instructions`).
- **Peak Storage (`machine.md` §3 — all 5 per-node upper bounds asserted in code):** Every 64-bit node across all four stages stays strictly below $2^{63}$ bytes and within its declared upward-rounded bound: Stage-1/2 Emitter ($2^{29}$ nodes) `<= 2^62.01` B (`62.0001`), Stage-1/2 Physical Score ($N_{\text{phys}} = 2^{16}$ nodes processing $N_5 = 2^{36.8484}$ logical tiles in waves) `<= 2^62.91` B (`62.8986`, full `1.045x`-guarded untruncated $E_{12}$ with 64B-aligned `stride_b1 = 768` B), Stage-3 LA Owner `<= 2^59.48` B (`59.4733`, holding $M_{\text{sp}}, S, B, W, Y$, and BW buffers simultaneously), Stage-4 Descent Score `<= 2^56.12` B (`56.1105`, 64B-aligned `256` B innermost stride, holding both `f` and `g` arenas simultaneously), Stage-4 Descent Emitter `<= 2^42.27` B (`42.2599`); aggregate peak storage across $2^{29}$ Emitter Nodes ($2^{91.0001}$ B holding all $2^{90.65}$ B of Band-2 hit buffers) plus $2^{16}$ physical Score Nodes ($2^{78.8986}$ B) is $2^{91.0004}$ B `<= 2^91.02` B (`memory_log2_bytes <= 91.02`). All inter-node byte transfers are explicitly charged via `copy_64b_32x` (`0.5625` Ir/hit).
- **Headline Exploratory Claim:** Expected total computation `E[W] <= 2^75.719228979` reference units (`75719228979 / 1000000000`, `gcd = 1`) with exploratory success probability `>= 0.39` (via exact rational Bernoulli gate $K_{\text{gate}} / 2^{64}$ on a full run with `exp_run <= 2^77.077680063` u and conditional exploratory success `>= 0.999998`). Every premise is self-contained below; no prior benchmark score or verdict is used as a premise.

---

## 1. BN254 Tower, Exact `MONIC_M1` Common Specialization & Relation Maps, Certified Interval `JointVor` & CRT Schirokauer Maps

BN254 parameters from `target-profile.json`:
- $u = \text{0x44e992b44a6909f1} = 4{,}965{,}661{,}367{,}192{,}848{,}881$,
- $p = 36u^4 + 36u^3 + 24u^2 + 6u + 1$ (254 bits),
- $r = 36u^4 + 36u^3 + 18u^2 + 6u + 1$ (254 bits), $\operatorname{ord}_r(p) = 12$, $\gcd(r, p^6 - 1) = 1$.

We instantiate $(6, 2)$ Special Tower Number Field Sieve (STNFS) over the totally complex $C_6$ sextic base field $K_h = \mathbb{Q}[y]/(h(y))$ with
$$h(y) = y^6 - 2y^5 + y^4 + 2y^3 - 4y + 3, \qquad w = -y^5 + y^4 - y^2 - 2y \quad (w^2 + 4w + 6 = 0,\; N_{K_h/\mathbb{Q}}(w) = 216).$$
The Galois generator $\sigma(y) = (9 - 4y - 5y^2 + y^3 + 3y^4 - 2y^5)/3$ equals $\operatorname{Frob}_p^4$ on $\mathbb{F}_{p^6} = \mathbb{F}_p[y]/(h)$ and fixes $w$. The maximal order $\mathcal{O}_h$ has $\mathbb{Z}$-basis `ZK_NUM/3` with exact Bareiss discriminant $\Delta(\mathcal{O}_h) = -184{,}832 = -2^9 \cdot 19^2$, Dedekind-certified at $p = 2$ and $p = 19$ live in `verify_algebra_and_jointvor()`.

**Exact `MONIC_M1` Polynomial Pair, Common Specialization mod $p$, and Homogenized Ideal Norms:**
Let $c = (u + 1) w + 2 \in \mathcal{O}_h$. The `MONIC_M1` polynomial pair in $\mathcal{O}_h[X]$ is:
$$f_{M1}(X) = X^8 + (8 + 5w)X^6 + (30 + 6w)X^4 + (-4 - 7w)X^2 + (-5 - 2w) \qquad (\text{monic, content } 0,\; r_2 = 24),$$
$$g_{M1}(X) = c X^2 + 1 = \bigl((u + 1)w + 2\bigr) X^2 + 1 \qquad (\text{ascending coeffs } [1, 0, c],\; r_2 = 6).$$
1. **Exact Common Root mod $p$ (verified live in `algebra_and_checks.py::verify_algebra_and_jointvor`, part `"default"` & `"algebra"`):**
   - Writing $f_{M1}(X) = F(X^2)$, exact integer arithmetic in $\mathbb{Z}[y]/(h(y))$ proves
     $$c^4 F(-1/c) = 1 - (8 + 5w)c + (30 + 6w)c^2 - (-4 - 7w)c^3 + (-5 - 2w)c^4 = p(3 + 2w) \equiv 0 \pmod{p}$$
     (`monic_m1_g_eq_cX2_plus_1_res_eq_p_3_2w = True`).
   - Modulo $p$: $h(y)$ is irreducible over $\mathbb{F}_p$, $\gcd(N_{K_h/\mathbb{Q}}(c), p) = 1$, and $N_{\mathbb{F}_{p^6}/\mathbb{F}_p}(-c)$ is a quadratic non-residue mod $p$, proving $g_{M1}(X) = c X^2 + 1$ is irreducible over $\mathbb{F}_{p^6}$ (`monic_m1_g_irred_over_fp6 = True`).
   - Let $\bar{\alpha} = X \in \mathbb{F}_{p^{12}} = \mathbb{F}_{p^6}[X]/(c X^2 + 1)$ ($\bar{\alpha}^2 = -c^{-1}$). Direct evaluation in $\mathbb{F}_{p^6}$ verifies **$f_{M1}(\bar{\alpha}) = 0$ AND $g_{M1}(\bar{\alpha}) = 0$ identically in $\mathbb{F}_{p^{12}}$** (`monic_m1_f_vanishes_at_g_root_fp12 = True`).
2. **Relation Homomorphisms & Homogenized Ideal Norms (100% Consistent Across Proof, Sieve, Quadrature & Descent):**
   - Ring homomorphisms $\phi_f : \mathcal{O}_h[\alpha_f] \to \mathbb{F}_{p^{12}}$ ($\alpha_f \mapsto \bar{\alpha}$) and $\phi_g : \mathcal{O}_h[c\alpha_g] \to \mathbb{F}_{p^{12}}$ ($\alpha_g \mapsto \bar{\alpha}$) map every $(a, b) \in \mathcal{O}_h^2$ to the identical element $a - b\bar{\alpha} \in \mathbb{F}_{p^{12}}$.
   - Homogenized integral ideal norms:
     $$N_f(a, b) = \left|N_{K_h/\mathbb{Q}}\bigl(b^8 f_{M1}(a/b)\bigr)\right|, \qquad N_g(a, b) = \left|N_{K_h/\mathbb{Q}}\bigl(c a^2 + b^2\bigr)\right| = \left|N_{K_h/\mathbb{Q}}\bigl(((u+1)w + 2)a^2 + b^2\bigr)\right|,$$
     verified live (`monic_m1_relation_norm_ca2_plus_b2_ok = True`). Because $c$ (`|c_k| = 1.21633e19`) multiplies $a^2$, $N_g(a, b)$ is dominated by $a$, matching $R_b/R_a = 1.32816352 > 1$ in `pool_quad.json` and yielding constant-norm `b`-slabs `score[a_5][b_5..b_1][b_0]` (§2.2).

**Verified Exact & Outward-Rounded Interval Algebraic Certificates (`verify_all.py`, part `"algebra"` & `"default"`):**
1. **Complete Outward-Rounded Interval `JointVor` + Exact Fincke-Pohst `unit_index1` Proof:** Paired `ROUND_FLOOR`/`ROUND_CEILING` 60-digit Decimal interval arithmetic proves Rouché roots (`rouche_roots_ok = True`), positive-definite interval Gram & LDL^T (`eps_G_hi = 3.845e-8`), zero-float Fincke-Pohst unit index 1 (`fincke_pohst_box_pts = 8`, `fincke_pohst_units = 2`), and 6-facet completeness (`jointvor_6facet_proved = True`, `jointvor_min_slack_lo = +0.450071 > 0`).
2. **Ellipsoidal Domain & First-Principles `{2, 3, 7, 19}` Passive Jensen (`data_calibrated.json`, `pool_quad.json`):** Over $E_{12,\text{trunc}}$ with aspect $R_b/R_a = 1.32816352$, a 1,000,000-point isometric quadrature yields $f_{\text{trunc}} = 0.988342$ and $\text{frac}_{\text{JV}} = 0.666564$ ($1.5002\times$); we use the conservative $1.5184\times$ ($\text{frac}_{\text{use}} = 0.658588$). Exact $p$-adic valuation sampling mod $p^e$ for $p \in \{2, 3, 7, 19\}$ gives a 503-bin CRT distribution ($E_f = 8.240308$ b, $E_g = 5.455512$ b). Coupling this with exact per-`ng`-bin `0`-start byte-score retention (`ret_g_comp = 0.988863`, §2.2), Murphy $\alpha = (-0.995, -0.946)$, $1/\zeta_{K_h}(2) = 0.683542$, and exact Cavallar `peel_EI` gives:
   - **Operating point $(B_f, B_g) = (64.5, 64.5)$:** $\log_2 U' = 57.465902$, $\text{exc}_{\text{crit}} = 0.031625$, $\text{exc}_{\text{op}} = 0.033361$, $h = 0.998336$, $\log_2 V = 88.123380$ ($R_a = 481.868$, $R_b = 640.000$, $+0.005$ b safety margin on relation count $N_{\text{rels}} = 2^{AU} = 2^{52.565208}$).
3. **CRT Schirokauer Maps mod $r^2$ & `NTT3` Primes:** Modulo $r$, $h$ splits into 6 linears, $g_{M1}(X) = c X^2 + 1$ into 12 linears, and $f_{M1}$ into 24 quadratics, verified live by DDF; Hensel-lifting $h \bmod r^2$ gives CRT Schirokauer maps with `0` homomorphism errors (`sm <= 2^66.272737485` u). The three 60-bit `NTT3` primes pass deterministic 64-bit MR and Garner CRT round-trips.

---

## 2. Four Architectural Advances & Complete First-Principles Specifications

### 2.1 Pillar 1 — Overflow-Trapped, Exact Membership+Determinant Bareiss-Certified `u128`/`i320` Homotopy 12D LLL (`p_num = 0` Unconditionally; `2%` Empirical Fallback Reserve `H1-LLL`)

- **Proposal with Explicit Signed Overflow Traps (`kernels.c`):** Band-2 ($p \in [2^{41}, 2^{64.5}]$) and $q \le 65$b descent run 2-step `{32, 0}` homotopy `homotopy_pure_int_lll_12_band2` on `__int128 B[12][12]` via `i128_submul_checked` ($|q B_{j,c}| < 2^{126}$, $|B_{k,c} - q B_{j,c}| < 2^{126}$, returning `-1` on any overflow with zero UB and zero `__muloti4`). 254b Boot (`split_col=6`) and all $q > 65$b Minkowski-weighted special-$q$ descent (`split_col=1`) run unified 5-step `{200,150,100,50,0}` homotopy `homotopy_pure_int_lll_12_boot` on `i320_t B[12][12]` via 6-limb `i320_submul_checked` (returning `-1` on any 320-bit overflow).
- **100% Exact Original-Lattice Membership + Bareiss Determinant Certificate (`certify_lll_exact_12_{band2,boot}`):** Exact `bi_t` arithmetic (`BI_MAX = 112` limbs = `7,168` bits, overflow-checked) verifies: (1) exact original-lattice membership ($\mathcal{L}(B_{\text{out}}) \subseteq \mathcal{L}(B_{\text{in}})$ via `bi_div_exact` on all defining congruences), (2) exact Bareiss Gram determinant $d_{12} = \det(B_{\text{in}})^2$ (proving $[\mathcal{L}(B_{\text{in}}) : \mathcal{L}(B_{\text{out}})] = 1 \implies \mathcal{L}(B_{\text{out}}) = \mathcal{L}(B_{\text{in}})$ unconditionally!), and (3) exact Lovász (`95/100`) & size-reduction (`51/100`). Any overflow (`-1`), swap-cap exit, or certificate failure (`0`) unconditionally runs exact arbitrary-precision integer Bareiss LLL (`293.36M` Ir Band-2; `41.0B` Ir Boot/descent) $\implies p_{\text{num}} = 0$ unconditionally.
- **Compiled ARM64 HW-PMU Audit, Disclosed `2%` Empirical Fallback Reserve (`H1-LLL`) & `4/4` Negative Controls:**
  - Compiled `-mgeneral-regs-only` Apple Silicon HW-PMU (`kernels.c`): Band-2 `[2^41,2^64)` `100/100` PASS (`0` ov, `max = 15.83M` Ir); Band-2 `[2^64,2^64.5]` `100/100` PASS (`0` ov, `mean = 14.52M / max = 16.36M` Ir); 200b descent `20/20` PASS (`max = 64.11M` Ir); 254b Boot `20/20` PASS (`0` ov, `mean = 445.87M / max = 453.79M` Ir).
  - Charged at **`28.0M` Ir** (Band-2 / $q \le 65$b / `D2a`&`D2b`, incl. `2.0%` exact Bareiss fallback reserve `5.87M` Ir) and **`1.0B` Ir** (Boot & $q > 65$b descent). Sensitivity to a `10%` fallback rate (`+0.019145` b) is quantified in §7. Live pure-Python fixed-width verifier (`verify_pure_int_lll_live()`) explicitly reports `execution_mode = "python_fixed_width_126b_319b_emulation_no_c_compiler"` and passes `4/4` live negative controls.

### 2.2 Pillar 2 — Single-Hop Flat-`b` Linear `E3` Sieve + `0`-Start Clipped-$E_{12}$ `scan_and_zero` & Boundary-Shell `zero_va_32x` Clean-Arena Architecture

To eliminate any discrepancy between allocated rectangular arena volume and charged sieve cells, we never bulk-initialize rectangular slabs per tile. Instead, the $N_5 = 2^{36.8484}$ logical `(a_0..a_4)` tiles execute in waves across **$N_{\text{phys}} = 2^{16}$ physical Score Nodes**, maintaining an exact **all-zero clean-arena inductive invariant** across every tile:

1. **Guarded Untruncated $E_{12}$ Arena & 64B-Aligned Layout (`score[a_5][b_5..b_1][b_0]`):**
   - Each physical Score Node allocates a `1.045x`-guarded untruncated $E_{12}$ byte arena (`GUARD = 1.045` on $(R_a, R_b) = (481.868, 640.000)$) in natural row-major order **`score[a_5][b_5][b_4][b_3][b_2][b_1][b_0]`** (`b_5 >= 0` sign-canonicalized so the shortest $O_h$ axis $b_0$ with $G_{00} = 6.000$ retains full signed chords; `stride_b1 = (755 + 63) & ~63 = 768` B so every $b_1$-row starts on a 64-byte boundary and `LD64B`/`ST64B` can never cross into an adjacent row!). Total per-node RAM is $379 \cdot 768 \cdot 703 \cdot 659 \cdot 503^2 \cdot 252 + 128\text{ MiB} + 230\text{ KiB} = \mathbf{2^{62.8986}}$ B $\le 2^{62.91}$ B $< 2^{63}$ B. Both `node_id` and `local_va` remain exact linear functions of $(a, b)$.
   - **Base Case (One-Time Boot Zeroing, Charged in Full in `chi_setup`):** At machine boot, `init_256b_const` (ZERO `DC ZVA`, `10` insns / 256 B) zeroes all $2^{16}$ physical Score Nodes ($2^{16} \cdot 2^{62.8986} = 2^{78.8986}$ B), populates the 230 KiB lookup table `isqrt_tab[k] = ceil(sqrt(k + 1))` ($k \in [0, 115000)$, exceeding $\max R_b^2 / G_{00} = 68{,}267$ by `1.68x`), and zeroes the single Stage-4 Descent Score Node (`2 * 256 * 231^6` B). Total boot zeroing is `2^{59.9328}` u, explicitly included in `chi_setup = 62.355413735` u!
2. **`0`-Start `uint8_t` `STADDB`+`0x80` Byte-Score Semantics & Zero-Wraparound Proof ($\Delta_g = 2.95$, Global Cutoff `377.6` b):**
   - Because every arena byte starts at **`0x00`** (no per-slab `init_val(a)` initialization!), Stage-1/2 accumulates $w_g(p) = \lfloor \log_2(p)/2.95 + 0.5 \rfloor \in \{6..22\}$ via `STADDB` mod 256 and triggers cofactoring whenever `(score & 0x80) != 0` ($\ge 128$ counts $\iff \sum w_g(p) \ge 377.6$ b). The single degenerate slab $a = 0$ is skipped.
   - **Deterministic AM-GM Zero-Wraparound Proof over Full Untruncated $E_{12}$:** On $(R_a, R_b) = (481.868, 640.000)$, $\sup_{E_{12}} \log_2|N_g(a, b)| \le 6 \log_2((\max_k|c_k| R_a^2 + R_b^2)/6) = \mathbf{471.84}$ b (`inf_ng = 380.40` b on nonzero $a$; deterministic slab spread `<= 0.000491` b, live typical `0.0` / unit `a=1` `6.253e-13` b). Each distinct prime ideal in $[2^{19}, 2^{64.5}]$ hits at most once ($K_{\max} = \lfloor 471.84 / 19 \rfloor = 24$), giving:
     $$\text{score}_{\text{final}}(a, b) \le \left\lfloor \frac{471.84}{2.95} \right\rfloor + \left\lceil \frac{24}{2} \right\rceil = \mathbf{171} < 256!$$
     (`85` unused counts = `250` bits below wraparound; Stage-4 `D2a` at $\Delta_{\text{desc}} = 3.5$ gives $\text{score}_{\max} \le \mathbf{165} < 256$.)
   - **Exact Per-`ng`-Bin Generating-Function Retention & FP Accounting (`eval_bytescore_g`):** Because the threshold is a fixed global `377.6` b, the effective slack $\text{slack}(n_g) = n_g - 377.6$ varies with `ng_bits`. `compute_ledger()` evaluates the exact `step = 0.25`-bit generating function (`eval_bytescore_g`, separating squarefree `M_sf` from `M_geo`, 12-prime quantization error, `±0.25` b margin `> 500x` worst-case slab spread) **individually for every integer `ng_bits` in `[380, 475]`** and integrates `ret_g(ng)` inside `fp_yield()` and `fp_mult(ng)` inside `cof` across all 5,269 pool bins: pool-mean **`ret_g_comp = 0.988863`**, **`fp_mult_comp = 3.0024x`**.
3. **Exact `E3` Interior / Boundary-Shell Partition & Inductive Clean-Arena Restoration (`0` Residual Nonzero Bytes!):**
   - **Band-1 Writes:** Every Band-1 shard write lands inside $E_{12,\text{trunc}} \subset E_{12}$.
   - **Band-2 `E3` Interior vs. Boundary-Shell Partition:** For each 3D `E3` table cell `(idx, r_b)` with quantization error bound $\delta_q = \frac{1}{2Q}\sqrt{\sum_{i=0}^2 \|b_i^*\|^2}$ (at worst $p = 2^{64.5}, Q = 12$: $2\delta_q \le 0.0445 < 0.045 = \text{GUARD} - 1$), table build partitions entries into:
     - *Interior* ($\|p_{3d} + x_c\| \le r_{\text{rem}} - \delta_q$): by the triangle inequality, $\|p_{3d} + x_t\| \le r_{\text{rem}} \implies$ **100% strictly inside $1.000 \cdot E_{12}$** (routed to regular `hit_ptrs[]`; hits with $t_a(a_0..a_4) > 0.85$ route to a per-Emitter discard sink);
     - *Boundary Shell* ($r_{\text{rem}} - \delta_q < \|p_{3d} + x_c\| \le r_{\text{rem}} + \delta_q$): routed to a separate per-Score-Node `bnd_ptrs[]` stream (`2` cursor tables on Emitter, `box_a5 * 16` B, both reset in `misc`, and applied normally via `apply_va_32x` so `0` true hits are missed!).
     - **Exact Algebraic Volume Bound ($\forall x = \delta_q/r_{\text{rem}} > 0$):**
       $$\frac{(r_{\text{rem}} + \delta_q)^3 - \max(0, r_{\text{rem}} - \delta_q)^3}{r_{\text{rem}}^3} \;<\; 2\!\left(\frac{(r_{\text{rem}} + \delta_q)^3}{r_{\text{rem}}^3} - 1\right) \;=\; 2(\text{pad\_ov} - 1),$$
       since $2(3x+3x^2+x^3) - (6x+2x^3) = 6x^2 > 0$ on $(0, 1]$ and $2((1+x)^3-1) - (1+x)^3 = (1+x)^3 - 2 > 6 > 0$ on $(1, \infty)$! Integrating `2 * (pad_ov - 1) * 1.015 * 1.5184` over `[41.0, 64.5]` bounds boundary-shell hits by **`bnd_hits_cell <= 0.06139` hits/cell**.
   - **Fused Clipped-$E_{12}$ `scan_and_zero_ellipsoid_line_64b` + `zero_va_32x`:**
     - On each logical tile `(a_0..a_4)`, compiled `scan_and_zero_ellipsoid_line_64b` sweeps ONLY the chords of exact untruncated $E_{12}$ ($V_{E_{12}}/V_{\text{reg}} = 1.5184 / f_{\text{trunc}} = 1.5363$, exact analytic average $b_0$-chord length $L_{0,E_{12}} = \frac{231\pi}{1024} \frac{R_b}{\sqrt{G_{00}}} = \mathbf{185.17}$ B, `n_blk_avg = (185.17 + 1 + 63)/64 = 3.893` 64B blocks/chord), holding `x8..x15 = 0` once per $b_1$-line (`24` fixed/chord + `26`/128B + `11`/odd-64B $\implies$ `0.61075` exact $\to$ **`0.65106` Ir/cell** with `+6.6%` pad!).
     - Immediately afterward, compiled **`zero_va_32x`** (`4x LD64B` + `32x STRB wzr`, `42/32 = 1.3125` Ir/hit exact) zeroes 100% of `bnd_ptrs[]`, charged with `+5%` pad plus `+0.50` Ir/boundary-hit emit-tail headroom = **`0.11530` Ir/cell**.
     - **Total scan+zero cost:** `0.65106 + 0.11530 =` **`0.76635` Ir/cell**, restoring **100.000% of the physical Score Node arena back to `0x00`**!
   - **Live Pure-Python Verifications (`part="default"` & `"sieve"`):** (i) Literal `0`-start `uint8_t` check (`240` smooth trials: `0` wraps, `max_score = 160 < 171 < 256`, `live_ret = 1.0 >= 0.988863`); (ii) **live 6D $O_h$ `isqrt_tab` clipped-ellipsoid `scan_and_zero` + boundary-shell `zero_va` check** (`2,943` ellipsoid pts + `931` boundary-shell pts, 64B-aligned `stride_b1`: **`0` missed pts, `0` missed survivors, `0` row crossings, `0` residual nonzero bytes** across the entire arena!); (iii) live `E3` partition check (`5,389` true hits, **`0` missed hits, `0` interior-outside-ball**, `bnd_ratio = 0.2665 <= 0.2709 = 2*(pad-1)`).
- **Band-2 `E3` Cost:** Across 27 real `fpylll` 12D lattices over 9 scales $2^{41.5} \dots 2^{64.5}$ (`0` missed hits, `1.5184x` unpruned `JointVor`, `+1.5%` pad, explicit `copy_64b_32x` `0.5625` & `apply_va_32x` `1.3125`) $\implies$ `lat_b2 = 5.00504` Ir/cell, `lat_lll = 0.04494` Ir/cell (`28.0M` Ir cap), `scan_and_zero_clipped = 0.76635` Ir/cell, `cof = 0.80038` Ir/cell.

### 2.3 Pillar 3 — Stage-3 Cavallar Filtering, Zero-Gap `[2, 2^{64.5}]` Ladder & Lazy-576 12-SM Schur-Complement Block Wiedemann LA

- **Exact Stage-3 Cavallar Filtering (`stage3_rows_dropped = 0`):** Deduplication + iterative 2-core purge on $M_{\text{sp}}$ (keeping all $d_{\text{sm}} = 12$ dense mod-$r$ SM columns in $S$), followed by exact signed-integer unit-pivot Markowitz $k$-way merge ($k = 2 \dots 14$, $|c_{r_p,c}| = 1$, weight $\le 40$) up to `W_stop = 20.0` (`W_row <= 20.5`), dropping **ZERO** surplus rows into $M_{\text{full}} = [M_{\text{sp}} \mid S] \in \mathbb{F}_r^{N_r \times (N_c + 12)}$. Sparse SpMV pricing `k_5`: $|c|=1 \to 5.87$ Ir, $|c| \in \{2,3,4\} \to 5.87|c|$ Ir, $|c| \ge 5 \to 42.0$ Ir.
- **Exact 12-SM Schur-Complement Block Wiedemann LA with Compiled Lazy-576 `bt_dot12_lazy_bw`:**
  Writing $G = M_{\text{full}}^T D M_{\text{full}} = \begin{bmatrix} A & B \\ B^T & C \end{bmatrix}$ with $A = M_{\text{sp}}^T D M_{\text{sp}}$, $B = M_{\text{sp}}^T D S$, $C = S^T D S$, under `H4` ($\operatorname{rank}(M_{\text{full}}) = N_c + 11$, $y^* \neq 0$) Cauchy-Binet + Schwartz-Zippel guarantees both $\det(A) \neq 0$ and $\operatorname{rank}(G) = N_c + 11$ except with probability $\le (2N_c + 12)/(r-1) \le 1.36 \times 10^{-65}$. We solve $G(x^*, y^*) = 0$ in 4 exact steps:
  1. **One-Time Precomputation (explicitly charged in `la`):** Draw uniform $W \in \mathbb{F}_r^{N_c \times 12}$ and $Y_{\text{rand}} \in \mathbb{F}_r^{N_c \times (n_{\text{bw}} - 12)}$ (randomness in `wrapper`); compute $B, C, \widetilde{B} = B + AW, B^T W$; set $Y = [\widetilde{B} \mid Y_{\text{rand}}]$ ($n_{\text{bw}} = 24$, 100% uniform in $\mathbb{F}_r^{N_c \times n_{\text{bw}}}$).
  2. **Purely Sparse Krylov + Branchless 9-Limb (576-bit) Lazy 12-SM `B^T v` Projection:**
     - Sparse $A v = M_{\text{sp}}^T(D(M_{\text{sp}} v))$: $A_{\text{sp}} = r_c (2 W_{\text{row}} K_5 + \text{diag\_ir}) = 4.8 (2 \cdot 20.5 \cdot 9.5 + 226.0) = \mathbf{2{,}954.40}$ Ir/col (`diag_ir = 226.0 > 216.5` HW-PMU of `mont4_cios_bw`).
     - Dense 12-SM projection $b_k = B^T A^k Y$: instead of reducing mod $r$ after every single column entry, compiled **`bt_dot12_lazy_bw`** (`kernels.c`) accumulates all 12 products $B_{i,s} v_i$ into twelve 9-limb (576-bit) integers `acc12[12][9]` using branchless row-by-row schoolbook `__uint128_t` arithmetic, reducing ONCE per Krylov step via **`bt_dot12_lazy_reduce`** (`1,200` Ir per `(step, chain, SM)`, charged in `schur_ir`).
     - **Deterministic Zero-Overflow Proofs:** Since $B_{i,s}, v_i < r < 0.38 \cdot 2^{254}$, $b_3 < 0.38 \cdot 2^{62}$, so every inner `__uint128_t` term satisfies $b_3 v_j + r_k + c + \text{hi} < 2^{126} \ll 2^{128}$, and across all $N_c < 2^{37.2}$ columns $\sum_i B_{i,s} v_i < 2^{37.2} \cdot 2^{508} = 2^{545.2} < 2^{576}$ unconditionally!
     - **Apple Silicon HW-PMU & Bit-Exact Verification:** `bt_dot12_lazy_bw` measures **`1,370.545` Ir/col** (bit-exact `12/12` vs Python exact BN254 `R_BN` on 500x random & 1000x max-254b limbs) $\implies$ charged **`1,440.00` Ir/col** (`+5.1%` pad), giving **$A_{\text{krylov}} = 2{,}954.40 + 1{,}440.00 + 28.00 = \mathbf{4{,}422.40}$ Ir/col**!
  3. **Exact Schur-Complement Recovery of $y^*$ (ZERO Extra Matvecs):** `lingen` on $(a_k)$ (`gen = 66.576769930` u) produces $F(z) = \sum_{k=0}^{d_{\max}} F_k z^k$ with unconditionally invertible $F_0 = F(0)$, yielding $B^T A^{-1} Y = -(\sum_{k=1}^{d_{\max}} b_{k-1} F_k) F_0^{-1}$, $\Sigma = C - ((B^T A^{-1} Y)_{[:,0:12]} - B^T W) \in \mathbb{F}_r^{12 \times 12}$ of rank 11, and exact unique $y^* \in \ker(\Sigma)$.
  4. **Single-Vector Horner Evaluation of $x^*$:** Computes $\text{acc} = \sum_{k=1}^{d_{\max}} A^{k-1} Y (F_k F_0^{-1} [y^*;0])$ (`A_eval = 10,064.40` Ir/col charging all `n_bw = 24` columns of $Y$ dense via `modr_mac4_bw` `285.0 > 280.7` Ir HW-PMU), recovers $x^* = W y^* + \text{acc}$, and verifies $M_{\text{sp}} x^* + S y^* = 0$ on all $N_r$ rows.
- **Zero-Gap `[2, 2^{64.5}]` Cavallar Scaling Ladder, Analytical 2-Core & Live Verifiers:**
  Untruncated $[19, 64.5]$ analytical 2-core predicts `388.1`/`776.2` rows at $2^{26}/2^{27}$ vs zero-gap `[2, 2^{64.5}]` exact-integer C simulator's `389`/`818` (`0` rows dropped, `172` real small primes $[2, 1021]$ x 2 + medium + exact $[2^{30}, 2^{64.5}]$):

  | $\log_2 U_{\text{sim}}$ | Seeds | Mean 2-core rows | $N_c / U$ (mean / max) | `nc` range | $N_r / U$ (mean / max) | $W_{\text{tot}}$ (mean / max) | $k_5$ (mean / max) | `unit_frac` |
  |---:|---:|---:|---:|---:|---:|---:|---:|---:|
  | 22 | 8 | 25 | `5.96e-7` / `9.54e-7` | `1..4` | `3.07e-6` / `4.05e-6` | `16.43` / `17.89` | `9.646` / `12.055` | `0.714` |
  | 23 | 8 | 58 | `4.92e-7` / `7.15e-7` | `2..6` | `3.46e-6` / `4.17e-6` | `18.24` / `18.87` | `8.912` / `10.060` | `0.760` |
  | 24 | 8 | 98 | `4.25e-7` / `8.35e-7` | `3..14` | `2.90e-6` / `4.17e-6` | `19.01` / `19.64` | `8.376` / `9.096` | `0.804` |
  | 25 | 6 | 220 | `4.62e-7` / `7.45e-7` | `10..25` | `3.29e-6` / `3.93e-6` | `19.60` / `19.86` | `8.040` / `8.226` | `0.814` |
  | 26 | 6 | 389 | `4.40e-7` / `7.15e-7` | `20..48` | `2.98e-6` / `3.35e-6` | `19.76` / `19.94` | `7.830` / `7.908` | `0.831` |
  | **27** | **6** | **818** | **`5.73e-7` / `6.33e-7`** | **`63..85`** | **`3.16e-6` / `3.38e-6`** | **`19.95` / `19.97`** | **`7.532` / `7.599`** | **`0.852`** |
  | **Cap (`h3_caps`)** | — | — | **`7.50e-7`** (`+18%`) | `>= 50` | **`3.60e-6`** (`+6.4%`) | **`20.50`** | **`9.500`** (`+25%`) | — |

  All four simultaneous caps dominate `12/12` runs at $2^{26}..2^{27}$ (`all4_caps_dominate_26_27_ladder = True`). With `bw = (384, 24)` and lazy-576 `bt_dot12_lazy_bw`, **`la = 72.338186239` u**, `gen = 66.576769930` u, and `mem_la = 2^{59.4733}` B `<= 2^{59.48}` B. Verified live in `verify_all.py` (`part="la"` & `"default"`): live exact-integer Cavallar filtering (`0` drops) + Gram rank (`65/65`), live 12-SM Schur-BW (`N_c = 28, N_r = 96, d_sm = 12`, `F0_invertible = True`, `schur_12x12_nullity = 1`, `M_sp x^* + S y^* == 0` on `96/96` rows), and genuine 2-side $\mathbb{Z}[i]$ NFS DLP (`part="mini_dlp"`).

### 2.4 Pillar 4 — Stage-4 Multi-Factor Union-Bound 12-Gate BSGS-ECM Boot (`H5-ECM`) + Clipped-Ball 2-Pass Resieve Descent (`D1`–`D4`) + Disclosed `H5` Fixed-`R` Model

- **4A. Multi-Factor Union-Bound 12-Gate Progressive Boot (`B_boot = 176`, `B_last = 146`):**
  Gate 1 ($b_1 \le 16$) runs exact deterministic TD over all `6,542` primes $\le 2^{16}$ (`3.271M` Ir, $p_{\text{miss},1} = 0$ unconditionally). Gates $2 \dots 12$ apply deterministic multiplicity caps $M_k = \lfloor c_{k-1}/b_{k-1} \rfloor$ under disclosed exploratory heuristic `H5-ECM` (`ecm_curve_p1`, `cal_factor = 0.85`), giving `det_union = 0.911317`, `boot_ecm_ir = 1.03638e8` Ir, `boot_p_cap = 3.59394e-17`, `two_boot = 68.961141` u (live 3-scale single-prime BSGS ECM ladder `20b/28b/36b` PASS; sensitivity to `ecm_cal = 0.70` is `+0.004725` b).
- **4B. 386-Node Production 2-Pass Resieve Descent Pipeline (`D1`–`D4`, Exact 1-Bit Resolution, Clipped 12D-Ball `scan_and_zero`, ZERO Factor Base $> 64.5$ Bits):**
  Every one of the 386 planned nodes (`max_R = 115`, `max_s = 55 <= 64.5`) runs:
  - **`D1`:** Certified Minkowski-weighted special-$q$ LLL (`28.0M` Ir for $q \le 65$b; `1.0B` Ir for $q > 65$b).
  - **`D2a` (Pass-1 Score Sieve `[2^{13}, 2^s]`):** Full `28.0M` Ir certified LLL on ALL $2.05 \cdot \pi(2^s)$ ideals across both sides + direct 12D chord sieving strictly inside $U_{\text{ball}}(R)$ (`7.66` Ir/hit, zero boundary overshoot!) + **per-node clipped 12D-ball `0`-start `scan_and_zero_ellipsoid_line_64b`** on both `f` and `g` arenas (`L12_R = (63*pi/256)*R`, `+6.6%` pad, `stride_desc = 256` B 64B-aligned, `2 * 256 * 231^6 + 128 MiB = 2^{56.1105}` B `<= 2^{56.12}` B, one-time boot zeroing charged in `chi_setup`; $\Delta_{\text{desc}} = 3.5$, $\text{score}_{\max} \le 165 < 256$). Dead `score_f` is overwritten in-place as `surv_flag[va]`.
  - **`D2b` (Pass-2 Exact Resieve Prime-Factor Extraction):** Replays all `2.05 * pi(2^s)` ideals paying full `28.0M` Ir certified LLL a second time via `emit_direct_ldadd_8x` (`4.25`), `copy_64b_32x` (`0.5625`), and `resieve_check_32x` (`3.71875`, charged `4.0000`, + `1.5375` pad = `10.35` Ir/hit; `D2a + D2b = 18.01` Ir/hit).
  - **`D3` & `D4`:** Exact norm (`16,660` Ir) + TD $\le 2^{13}$ (`310,000` Ir) + exact division of all $\le 32$ `D2b`-recovered primes (`48,000` Ir/side) + 64-round MR + progressive early-abort BSGS ECM (`<= 0.02`/side under `H5-ECM`), plus winning-relation final cofactor ECM (`<= 10^{-6}`) and degree-6 Cantor-Zassenhaus child ideal splitting directly from `(a, b) mod p_i`. Live 12D $K_h$ `MONIC_M1` witness (`q = 33,556,571`) confirms certified LLL, exact `D2b` division, and `8/8` CZ child ideal extraction.
- **4C. Disclosed Exploratory `H5` Fixed-`R` Node Failure Model:**
  Under $p_0(\mu) = \min(1.0, \max(2.0/(\mu + 2.0), 0.001))$ (`mu >= 500.3019`, `p0_max = 0.003982` on all 386 nodes, `omit_phi = 0.003706`), the exact 1D nested-suffix Pareto Knapsack gives **$\Phi_{\text{knap}} = 0.421352$**, **$E[\text{runs}/\log] = 1.728167$**, `two_dag = 73.927740` u, `two_boot = 68.961141` u, and **`two_logs = 73.973157589` u** (Las Vegas `p_descent_fail = 0.0`). Supplementary real-parameter BN254 `MONIC_M1` geometry calibrations (`q = 65b/150b/175b`, `280/280` lattices, small Fano checks) are explicitly disclosed as geometry/norm calibrations, not production smooth-relation counts or proofs of `H5`.

---

## 3. First-Principles Stage-1/2 Per-Cell Breakdown & Remaining Rows

Every component of `collection` (`tot_cell = 7.67235` Ir/cell) and all 14 other rows is computed live from first principles in `model_bn254_macro.py`:
- **Band-1 `rep_lo` (`1.05564` Ir/cell):** $\ln(41/19) \cdot (42/32 + 0.0600) = 1.05564$ Ir/cell.
- **Band-2 `lat_b2` (`5.00504` Ir/cell) & `lat_lll` (`0.04494` Ir/cell):** Integrated over `[41.0, 64.5]` across 9 calibrated `E3` scales (`1.5184x` unpruned `JointVor`, `+1.5%` pad) with `28.0M` Ir certified LLL cap (`2%` fallback reserve, `+5%` pad, `0.32` orbits/prime).
- **Clipped-$E_{12}$ `scan_and_zero` + Boundary-Shell `zero_va_32x` (`0.76635` Ir/cell):** `scan_and_zero_ellipsoid_line_64b` over exact $E_{12}$ (`0.61075` exact $\to$ `0.65106` charged Ir/cell) + `zero_va_32x` on 100% of `E3` boundary-shell hits (`<= 0.06139` hits/cell $\times (1.3125 \cdot 1.05 + 0.50)$ = `0.11530` Ir/cell). Zero per-tile whole-slab initialization; one-time boot zeroing of all $2^{16}$ physical Score Nodes + `isqrt_tab` + Stage-4 Descent Score Node (`2^{59.9328}` u) is charged in `chi_setup = 62.355413735` u.
- **First-Principles `cof` (`0.80038` Ir/cell):** Integrated over all 5,269 pool bins and 503 `{2, 3, 7, 19}` CRT PJ bins using per-`ng`-bin `0`-start `eval_bytescore_g` (`Delta_g = 2.95`, `fp_mult_comp = 3.0024x`, `ret_g_comp = 0.988863`).
- **Remaining 10 Rows (`lists`, `split`, `fb`, `gtree`, `canon`, `sm`, `misc`, `chi_setup`, `verify`, `cert`, `wrapper`):** Exact Band-1 shard build $F_J + F_N$, 65-level `NTT3`/`NTT2` factor-base splitting ($4\times$ safety), CRT Schirokauer evaluations, explicit $2^{29}$ dual-cursor table resets ($2^{74.46}$ Ir in `misc`), boot zeroing + $2\times(N_{\text{fb}} \cdot 2^{16} + N_5 \cdot 4096 + 2^{36})$ (`chi_setup`), 254-bit $g^x == z$ (`verify`), 10,000-relation verification + $2^{55}$ Ir (`cert`), and GT basis bridge + fresh uniform randomness (`wrapper = 33.679623585` u).

---

## 4. Complete Itemized 15-Row Ledger, FIX-U Failure Budget & Exact Bernoulli Gate

All 15 rows are recomputed live from first principles in `verify_all.py` (`part="default"`) with strict `Declared >= Computed` on every single row:

| Row | Computed ($\log_2$ u) | Declared ($\log_2$ u) | Row | Computed ($\log_2$ u) | Declared ($\log_2$ u) |
|---|---:|---:|---|---:|---:|
| `collection` | 76.775336260 | 76.775336260 | `misc` | 69.099970600 | 69.099970600 |
| `chi_setup` | 62.355413735 | 62.355413735 | `fb` | 68.457583074 | 68.457583074 |
| `la` | 72.338186239 | 72.338186239 | `split` | 68.942034345 | 68.942034345 |
| `gen` | 66.576769930 | 66.576769930 | `gtree` | 62.513327274 | 62.513327274 |
| `lists` | 71.695416820 | 71.695416820 | `cert` | 40.712287624 | 40.712287624 |
| `two_logs` | 73.973157589 | 73.973157589 | `verify` | 9.491261871 | 9.491261871 |
| `canon` | 50.830204230 | 50.830204230 | `wrapper` | 33.679623585 | 33.679623585 |
| `sm` | 66.272737485 | 66.272737485 | **Total `exp_run`** | **77.077680063** | **77.077680063** |

- **Preprocessing:** Stages 1–3 sum to `2^76.899367` u (`preprocessing_log2 <= 76.90`), charged in full on the single target with zero amortization.
- **FIX-U Failure Budget (for a full run conditioned on H1–H5, H1-LLL & H5-ECM):**
  - Unmodified Cauchy-Binet Gram ($\det(A) \neq 0$ & $\operatorname{rank}(G) = N_c + 11$) + Schur-BW Schwartz-Zippel: $5 N_{c,\text{cap}} / 2^{64} + (2 N_{c,\text{cap}} + 12)/(r - 1) \le 4.046 \times 10^{-8}$,
  - Unified work meter $t_{\text{run}} = 2^{112}$ u (Markov): $2^{77.078} / 2^{112} \le 3.071 \times 10^{-11}$,
  - Split abort: $2^{68.942} / (2^{112} - 2^{84}/C) \le 1.092 \times 10^{-13}$,
  - 64-round Miller-Rabin: $2^{69} \cdot 2^{-128} \le 1.735 \times 10^{-18}$,
  - Group-order boot / SM degeneracy: $(8 + 2 E[\text{runs}]/p_{\text{cap}}) / r \le 4.394 \times 10^{-60}$,
  - Exact Membership+Det Bareiss-certified LLL numerical error (`p_num`) & Las Vegas descent abort: $0$ unconditionally.
  - Total conditional success: $\text{succ}_{\text{exact}} = 0.9999999595 \ge 0.999998 = \text{succ}_{\text{decl}}$.
- **Exact Rational Bernoulli Gate:** Draw a fresh 64-bit uniform $U \in [0, 2^{64}-1]$; run the full attack iff $U < K_{\text{gate}} = 7{,}194{,}244{,}577{,}235{,}879{,}602$, else output `0` (`<= 1` unit). Then:
  $$\frac{K_{\text{gate}}}{2^{64}} \cdot 0.999998 \ge \frac{39}{100} > \frac{K_{\text{gate}} - 1}{2^{64}} \cdot 0.999998,$$
  $$E[W] \le 1 + \frac{K_{\text{gate}}}{2^{64}} \cdot 2^{77.077680063} = 2^{75.719228977} \le 2^{75.719228979} \text{ units.}$$

---

## 5. Disclosed Exploratory Heuristics, Support & Limitations

Under `exploratory-v1`, this claim is an exploratory cryptanalysis estimate, not an unconditional production complexity proof. Every heuristic assumption is explicitly disclosed:
- **H1 (Smoothness, Local Divisibility & `0`-Start Byte-Score Sieve):** De Bruijn $\rho_{\text{dB}}$ with coprime-to-6 Murphy $\alpha = (-0.995, -0.946)$, 503-bin `{2, 3, 7, 19}` CRT Passive Jensen, exact per-`ng`-bin `0`-start `uint8_t` byte-score generating functions ($\Delta_g = 2.95$, global cutoff `377.6` b, `±0.25` b conservative slab margin `> 500x` worst-case `0.000491` b spread, `ret_g_comp = 0.988863`, `fp_mult_comp = 3.0024x`, deterministic zero wraparound `score_max <= 171 < 256`), $1/\zeta_{K_h}(2)$ primitivity, and uniform equidistribution on $E_{12,\text{trunc}} \cap \text{JointVor}$. *Limitation:* Extrapolated to $2^{88.12}$ cells; sensitivity to plain Dickman $\rho$ (`-0.132770` b) and `2x` `cof` (`+0.117159` b) is quantified in §7.
- **H1-LLL (Certified LLL Empirical Fallback Rate):** Correctness ($p_{\text{num}} = 0$) is **unconditional** via inline signed overflow traps + exact original-lattice congruence membership + exact Bareiss Gram determinant + unconditional exact Bareiss fallback. The `<= 2%` fallback cost reserve (`28.0M` Ir Band-2 / `1.0B` Ir Boot) is an empirical heuristic supported by `0/240` fallbacks in compiled ARM64 HW-PMU runs; sensitivity to a `10%` fallback rate (`+0.019145` b) is quantified in §7.
- **H2 (Band-2 `E3` Lattice Statistics):** 27 real `fpylll` 12D lattices over $2^{41.5} \dots 2^{64.5}$ (`0` missed hits, `+1.5%` pad, `0.32` Chebotarev cap, exact boundary-shell ratio `<= 2*(pad_ov - 1)` zeroed by `zero_va_32x`); sensitivity to `+0.5` and `+1.0` Ir/cell is quantified in §7.
- **H3 (Stage-3 Full-Spectrum Cavallar Filtering 4-Cap Envelope):** Zero-gap `[2, 2^{64.5}]` exact-integer-coefficient 6-scale $2^{22} \dots 2^{27}$ C Cavallar ladder (`42` runs, `0` rows dropped, `nc = 63..85 >= 50` at $2^{27}$), matching the untruncated $[19, 64.5]$ analytical 2-core and strictly dominated on `12/12` $2^{26}..2^{27}$ runs by simultaneous caps `(7.5e-7, 3.6e-6, 20.5, 9.5)`. *Limitation:* Core ratios and `k_5` are extrapolated from $U = 2^{27}$ to $U = 2^{57.47}$ under the Dickman relation-incidence model; sensitivity to `h3_caps_2x_higher` (`+0.149343` b) is in §7.
- **H4 (Class Group, Schirokauer Maps & Schur-Complement Block Wiedemann):** Standard STNFS assumption that $\text{Cl}(K_f)[r]_\chi, \text{Cl}(K_g)[r]_\chi$ is trivial, unmodified $M_{\text{full}} = [M_{\text{sp}} \mid S]$ has rank $N_c + 11$ (conditional on which $\det(A) \neq 0$, $\operatorname{rank}(G) = N_c + 11$, $F_0$ invertibility, and Schur-BW exact recovery hold except with probability $\le (2N_c + 12)/(r-1)$), and Coppersmith BW fails with probability $\le 5 N_c / 2^{64}$.
- **H5 & H5-ECM (Stage-4 Boot, 2-Pass Resieve Descent & Fixed-`R` Node Failure):**
  - **`H5-ECM`:** Single-prime BSGS Montgomery ECM detection per curve (`4 | #E` torsion) is modeled by heuristic `0.85`-scaled Dickman Stage-1 + 1-LP Stage-2 semismoothness (`ecm_curve_p1`, *not* unconditional); conditional on `H5-ECM`, deterministic multiplicity caps yield union bounds `det_union = 0.911317` (Boot) and `<= 0.02`/side (Descent `D3`), while Gate-1 TD $\le 2^{16}$ is exact (`p_miss = 0`). Sensitivity to `ecm_cal = 0.70` (`+0.004725` b) and `2x` descent ECM (`+0.010804` b) is in §7.
  - **`H5`:** Fixed-`R` 386-node 2-pass resieve descent under $p_0(\mu) = \max(2/(\mu + 2), 0.001)$ (`mu >= 500.3019`, `p0_max = 0.003982`) and `< C_t` omission $\le \exp(-0.60 M(q))$. *Limitation:* Finite-scale geometry calibrations, 280-lattice norm checks, 26-bit live 12D $K_h$ relation collection, and small Fano checks leave substantial extrapolation in `H5`; sensitivity to `p0_2x_higher` (`+0.391152` b) and `C_t = 54.5` (`+0.544442` b) is in §7.
- **ISA Assumption:** `FEAT_LSE` `STADDB`/`LDADD` and `FEAT_LS64` `LD64B`/`ST64B` priced at `1` scalar AArch64 instruction each (`machine.md`).

---

## 6. GT Input / Output Bridge (`wrapper`, `verify`)

Target $z$ and fixed generator $g$ live in $\mathbb{F}_p[W]/(W^{12} - 18W^6 + 82)$. Once per run (`wrapper <= 2^33.679623585` u), Cantor-Zassenhaus finds a root $w_0$ of $h(y)$ in $\mathbb{F}_{p^{12}}$ and applies the $\mathbb{F}_p$-linear tower isomorphism, plus uniform randomness for $e, U, D \in (\mathbb{F}_r^*)^{N_r}$, and Schur-BW randomization $W, Y_{\text{rand}}$. Stage-4 descends $z \cdot g^e$ and $g$, recovers $x = (\ell(z g^e)\ell(g)^{-1} - e) \bmod r$, and `verify` (`<= 2^9.491261871` u) checks $g^x == z$ across all 12 coordinates before emitting canonical JSON `{"x":"<64 lowercase hex>"}`.

---

## 7. Sensitivity & 4-Pillar Ablation (`part="sensitivity"`, `part="ablation"`)

Reproduced live in `verify_all.py`:
- **Sensitivity (11 perturbations around `75.719228977`):**
  - `plain_dickman_rho`: `75.586458906` (`-0.132770` b)
  - `C_t_54_5_conservative` ($C_t = 54.5$): `76.263671354` (`+0.544442` b)
  - `lat_b2_plus_0.5_ir` (`+0.5` Ir/cell): `75.793525911` (`+0.074297` b)
  - `lat_b2_plus_1.0_ir` (`+1.0` Ir/cell): `75.864183315` (`+0.144954` b)
  - `cof_2x_higher` (`2x` `cof` / `2x` byte-score FP): `75.836387957` (`+0.117159` b)
  - `h3_caps_2x_higher` (`2x` `NC_CAP` & `2x` `NR_CAP` simultaneously): `75.868572249` (`+0.149343` b)
  - `lll_fallback_10pct` (`10%` LLL fallback rate = `5x` reserve): `75.738373520` (`+0.019145` b)
  - `p0_2x_higher` (`2x` node failure `p0`): `76.110381134` (`+0.391152` b)
  - `ecm_cal_0_70` (`cal_factor = 0.70` in Boot & Descent ECM): `75.723953499` (`+0.004725` b)
  - `desc_ecm_2x_higher` (`2x` descent ECM cost): `75.730033209` (`+0.010804` b)
- **4-Pillar Ablation (`all_pillars_strictly_improve = True`):**
  - `shipped_all_4_pillars_on`: **`75.719229`**
  - `pillar1_certified_lll_off` (Exact Bareiss `293.36M`/`41.0B` instead of Certified `28.0M`/`1.0B`): `75.919306` (`+0.200078` b)
  - `pillar2_flat_b_e3_off` (`+0.85` Ir/cell reverting single-hop flat-`b` linear `E3`): `75.843347` (`+0.124118` b)
  - `pillar3_op64_5_mont4_off` (Reverting $(64.5, 64.5) \to (63.5, 63.5)$, $C_t = 54.4$, `mont4` $210 \to 286$ Ir): `76.631816` (`+0.912587` b)
  - `pillar4_minkowski_freemer_off` (Plain LLL `nf0=372, ng0=463` + expensive SIQS boot): `76.363559` (`+0.644330` b)
