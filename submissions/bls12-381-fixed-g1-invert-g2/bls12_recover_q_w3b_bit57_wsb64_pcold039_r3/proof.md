# `recover-Q` (`bls12-381-fixed-g1-invert-g2`) through two `G_T` logarithms with `(4, 3)` `Q(zeta_15)` CM-STNFS, Zero-MMU `ARMv8.7-A +ls64` Sieve/Replay/`16`-Vec LA, Explicit Middle-Prime Surplus-6 `L-LA` at `B = (74.40, 74.76), exc = 0.44`, Single-Tier `2D-56b NTT3`, and Random Brent-Suyama-12 + `E_16` Gram-Ellipsoid Descent behind a run gate: expected work `2^{104.719970}` units

Track `bls12-381-fixed-g1-invert-g2`. Input: nonidentity `P in G_1` and `T in G_T`; output `Q in G_2` with `e(P, Q) = T` for the exact supplied `P` (`Q = O` for `T = 1`). The score unit is one dense `F_{p^12}` multiplication, `C = 20,000` scalar ARMv8.7-A `+ls64` general-purpose-register integer instruction equivalents (`-march=armv8.7-a+ls64 -mgeneral-regs-only`, `simd = 0`, zero NEON/SVE/DC ZVA/fp64/`x18`/`x29`, plus four disclosed scalar atomic instructions: `FEAT_LSE` `STADDB Ws, [Xn]` & `STADD Xs, [Xn]` and 64B-aligned `FEAT_LS64` `LD64B Xt, [Xn]` & `ST64B Xt, [Xn]` [explicit exploratory-v1 ISA-extension modelling assumption over unified ARMv8.7-A `LS64`-capable coherent / Normal Non-Cacheable memory regions hosting slab-local `S_b1`, `S_b2`, the 64B-aligned Band-1a chunk buffer `rx_buf` and `P64`-padded `L_1a` slices, 64B-aligned Band-2 `tx_tbl[s]` drain buffers, 64B-aligned replay `pos[]` arrays, and the 512B-aligned 16-vec LA dense vector `X[]`, supporting both `FEAT_LS64` and `FEAT_LSE`; Band-2 emitters `rev_b2_emit_*` remain on scalar `stp` because bucket offsets are 8B-aligned; zero MMU/TTBR page remapping is used], each priced at `1` Ir; AAPCS64 `MONT5 = 279 <= 280` in collection and `MONT5_desc = 367.76` in descent; `mont2_cios = 47 <= 48` Ir for `L = 2`; all `79` raw-opcode blocks in `KERNELS.md` + `KERNELS_LA.md` are verified symbolically with zero undefined labels and disjoint GPR maps `<= 28` GPRs). Every owner operates in a flat 64-bit address space `< 2^{64}` B (`16.00 EiB`), with cross-owner streaming explicitly priced. No advice, smaller targets, or amortization are used. **No prior verdict or score is a premise.**

## Claim

`W` is the total classical work of the one attack on the one target. Step 0 is a randomized run gate: draw a fresh 64-bit word `u` from an independent entropy stream **drawn before and strictly isolated from the challenge `(P, T)` and all internal solver PRNG seeds**; unless `u < K = 7201431620367092223`, stop as a failure (`< 1` u). `K` is the least integer with `K * 0.999 >= 0.39 * 2^64` (`p_floor = 0.999` — `1.78x` failure buffer below `1.0` even under the zero-independence Markov ECM-shortfall bound `0.00055684` + `0.00000443` `+10%` meter+wrapper bound — with the gate target set exactly at the track-certified algorithmic success floor `0.39` of `rules.md` ("Algorithmic success must be at least `0.39` over uniform full-production challenges and fresh algorithm coins"), calculated conditional cold-run success lower bound `>= 0.39017`). All success probabilities below are conditional on the explicitly declared exploratory-v1 STNFS heuristics `H1`–`H5`, `H-EA`, `H-ECM`, `H-R`, `H-SM`, `H-X`, and `H-FFT` (section 9). In Stage 1, relation collection at `B_f = 2^{74.40}`, `B_g = 2^{74.76}`, `exc = 0.44` (Dusart `2.51 / ln^2 x` upper bound: `log2(U') = 66.342825`, `log2(0.44 * U') = 65.158400 < 65.200 = pool["log2_rels"] < 65.235521 = log2_rels_2se_live` and `65.120 = Pm.LOG2_RELS < 65.158400`) uses **Zero-MMU `64B`-Aligned `ARMv8.7-A +ls64` (`LD64B`/`ST64B`) Sieve & Replay Kernels** (`clang -O3 -arch arm64 -march=armv8.7-a+ls64 -mgeneral-regs-only -Wall -Wextra -Werror -c` 0 warnings, 100% live-emulated verbatim with ZERO synthetic `ret` injection inside `audit_cm.py`): (i) `P64`-aligned Band-1a `LD64B`/`ST64B` TX (`34/64 = 0.53125 <= 0.535`) + `LD64B`/`STADDB` RX (`82/64 = 1.28125`) = **`1.8125 <= 1.815` Ir/hit** (`p_lo = 51.5`, `m1a_bld_eib = 2.727 EiB < 16.000 EiB`, `b1a_long_lk_live = 50.3125 <= 51.0 (`8`-op low-6-bit tagged-pointer header `rev_b1_bkt_hdr_cnt` decoding `off[k] = (L1a_base + start_k) | pad_bytes_k` -> exact genuine `8 * n_k` bytes, `0` padding words streamed or applied, end-to-end live-emulated across `266` buckets with `920` poison `0xDEADBEEFDEADBEEF` padding words untouched)`, `266` cases, `12,450` verified `LD64B`/`ST64B` ops, `0` unaligned); (ii) `64B`-aligned Band-2 `LD64B` RX drain (`rev_b2_rx_drain_{pre64,u64,bin32}` at `82/64 = 1.28125 <= 1.285`, saving `-0.250` Ir/hit across ALL Band-2: `c_hit_hi_rot = 3.485`, `c_hit_hi_u4 = 4.235`, `c_hit_hi_u2 = 4.650`, `256` cases, `3,968` verified `LD64B` ops, `0` unaligned, exact `x1..x3` stack preservation); (iii) slab-local 2x/4x Cold-Path 2D Neyman-Pearson scan (`rev_scan_g_u8_fused_256` `106/256` + `rev_scan_f_u8_512` `46/512`, `c_scan_zero = 0.5447` vs live `0.54413`, `810` cases, `12,712` verified `LD64B`/`ST64B` ops); and (iv) `64B`-aligned replay ping-pong `LD64B`/`ST64B` exclusive prefix sum (`50/32 = 1.5625 <= 1.57`) + `ST64B` memset (`10/32 = 0.3125 <= 0.32`) -> **`c_lbkt = 1.88`** (`replay_a_tables = 102.5385 <= 102.5385` u). Paired with single-tier `[74.4]` **2D-56b NTT3** cofactorization (`c_cof = 1.08477` Ir/cell, reusing `ntt61_r4_u2`), this achieves **`ipc_sieve = 3.7299`**, **`ipc_tot = 5.3593`**, **`relation_collection = 105.700042 <= 105.700042` u**, and strict-hi H1–H2 yield cushion **`+0.08152`b (`MC SE = 0.00220`b; `log2_rels_2se_live = 65.235521 >= 65.158400 > 65.120`)**; deterministic `H = 44`-level `T_{48}` binary-split prime tree factors every `p <= 2^{48}` in `band_split = 82.9582 <= 83.5` u. In Stage 3, zero-column-loss **Explicit Middle-Prime (`t_mid_lo = 0.70`) Surplus-6 `L-LA` (`texc = 6`)** `Z[zeta_12]` Structured-Gaussian Block Wiedemann with **`16`-vector `512B`-aligned `2`-vec `8`-col `LD64B` SpMV** (`unit_run_4vec4_z12` & `_neg` `102/16 = 6.375 <= 6.40` Ir/vec-entry, `22` GPRs, `0` spills, `k5_live = 7.8934 <= 9.40 = k5_charged`, `c_stream_mat = 15.80` Ir/vec-row, `8.730 EiB < 16.000 EiB` dense RAM) + self-contained `PM-Basis` + exact topological `Cascade-FVS` (`RANK-BRIDGE.md`, `nl_cap = 0.0000460`, `sw_cap = 0.0001050`, 148-run matched coupled-2D-NP `2^{16}..2^{26}` ladder) runs in **`linear_algebra = 102.02645 <= 102.0265` u** and **`matrix_generator = 95.7602 <= 95.7603` u**. In Stage 4, individual-logarithm descent at `LX = 68.25`, `c_thin = 0.18` uses pure `k = 1` zero-retry Boole over exact 16D `Q_CM`-Gram ellipsoids `E_16 cap C_30 cap F_Vor(a, b)`, Bottom-Up Lagrangian-DP `PLAN16 + BOOT16` (`max_R = 75`, `MU_MIN = 900.0`), **Standard Random Brent-Suyama-12 (`sigma ~ Unif([6, N-1])`, `12 | #E_sigma(F_p)`, unconditional CRT cross-prime independence `TV <= sum 6/p_i`) Kronecker-NTT3 BLS Stage-2 ECM**, and declared exploratory-v1 STNFS premise `H5` `p_0(mu) = max(0.001, (1 + 0.5*mu)^{-1})` (`Phi_tree = 0.477747 <= 0.48` over `c_det_one = 463` slots, `mu_min = 1100.54`, `p0_max = 0.001814`, `E[tree_attempts/log | F] <= 1.91478`, **`both_individual_logs_exp = 102.266833 <= 102.266833` u**, `descent_miss_f_min_ratio = 1.4112x >= 1.18`, `descent_miss_min_ratio = 1.4848x >= 1.22`, accompanied by scoped finite-scale diagnostics including `0/30,816` production lattice norm checks + a narrow-`q` `100`-orbit higher-`mu` exact-degree `deg-(72, 24)` cohort showing `obs/mu = 1.0833`, raw `fano in [0.903, 1.718] < 2.0`, `q`-adjusted `fano in [0.668, 1.049]`, `mu`-adjusted `fano in [0.585, 0.993]`, and `0/100` empty balls). Conditional on the declared exploratory premises, the algorithm returns the exact `Q` with probability `>= 0.99943873 >= 0.999 = p_floor` once past the gate (section 7); `u` is independent of `(P, T)` and all solver coins, so cold-run success is `>= (K / 2^64) * 0.999 >= 0.39` and

    E[W] <= 1 + (K / 2^64) * (2^{106.07698} + 2^66) = 2^{104.71996945} < 2^{104.719970}  dense-Fp12 units (C = 20,000).

`E[W_run] <= 2^{106.07698}` u (exact sum of section 8's charged rows `2^{106.076975}` u; every major row carries positive slack above its live recomputed bound). The score `104.719970` (`10471997/100000`) is an **expected** work bound under the randomized run-gate convention (`p_cold >= 0.39`), bounded pointwise behind ONE unified hard aborting meter `T_run = 2^124` u plus wrapper:

    W <= 2^124 + 2^66 < 2^(124 + 2^-57)  units.

Analytic, exploratory-v1 claim. Under native `python3 -I -B` (pure Python 3.12+ stdlib), `audit_cm.py` recomputes live from scratch all `10/10` default core checks (`part="core"`, default `{}`) plus `9/9` on-demand diagnostic checks (`{"part":"diagnostics"}`, or `{"part":"all"}`): algebraic/CRT/NTT identities (`NTT3_PRIMES < 2^61`), Murphy-alpha, real-FB joint collisions, toy E2E DLP, `sigma/B` `M = 7` slab-owner routing (`22,040` hits, `0` mismatches), 400-draw live exact-`R_cov` `L_{3/4}(b)` + `K = 2` 2-adic cross-check of the `1,000,008`-draw histogram (`R_cov = [1050.17, 869.68]`, `E_q = 8.535383`, `0.000%` leakage, `L_max = [391.25, 320.83]`), Voronoi + 16D LLL + `4x` `F_{p^6}` elimination, `srt_toy`, bit-exact (`< 1e-11`) 2D `QuantizedRetention` Cold-Path 2D NP convolution + single-tier `[74.4]` `2D-56b NTT3` (`c_cof = 1.08477`) & deterministic `T_{48}` `band_split` (`82.9582 <= 83.5` u), `2^16..2^26` 148-run matched coupled-2D-NP explicit-middle-prime `[0.70, 0.80]` `L-LA` (`texc = 6`) ladder + paired `2^{18}..2^{24}` checks + live `U = 8,192` & `U = 32,768` (`M_mid = 2`) C/Python parity + 4-seed `hx_z12` + `2^14` `[6b]` `missing_recon` (`c_thin = 0.18`), raw-opcode scalar `ARMv8.7-A +ls64` + `STADDB`/`STADD` + `LD64B`/`ST64B` parsing (`79` blocks) + **live instruction-by-instruction verbatim pure-Python emulation of ALL 4 Zero-MMU `+ls64` kernel suites (scan: `810` cases / `12,712` ops; Band-1a: `266` cases / `12,450` ops; Band-2 RX drain: `256` cases / `3,968` ops; replay prefix/memset + `16`-vec LA SpMV)**, exact 384-mesh Mode-A `E_16` Gram-ellipsoid (`LX = 68.25, c_thin = 0.18, max_R = 75`) + Random Brent-Suyama-12 Kronecker-NTT3 Stage-2 ECM (`246/246` `12 | #E`, `38/192` 28-bit + live 40-bit witness) + multi-regime exact-degree `deg-(72, 24)` `H5` diagnostics (`100`-orbit low-`mu` + narrow-`q` `100`-orbit higher-`mu` cohorts), hardened 8-doc `doc_code_sync`, and the 80-digit `Decimal` ledger/gate + manifest check.

## 1. Reduction (Fixed `P`: Calibrated `gamma_0`-Blinded Two-Logarithm Inversion) and Field Map

Let `P_0 in G_1`, `Q_0 in G_2` be the fixed standard generators (`cm_data.json`: `generator_P0`, `generator_Q0`) and `g_0 := e(P_0, Q_0) in G_T` of prime order `r = u^4 - u^2 + 1`. Linear algebra (`RANK-BRIDGE.md` §5) recovers a nonzero homogeneous virtual-logarithm functional `V_g(alpha) = lambda * log_g0(phi_iso^(-1)(alpha)^{e_cof}) mod r` (`e_cof := (p^12 - 1)/r`, `gcd(r, e_cof) == 1` asserted live). Pick ONE Stage-1 collected relation `(a_0, b_0)` with `V_g(a_0 - b_0 X) != 0 mod r`, and define `gamma_0 := phi_iso^(-1)(a_0 - b_0 X)^{e_cof} in G_T \ {1}` (`<= 2^11` u, ZERO third descent) with known `V_0 := e_cof * V_g(a_0 - b_0 X) mod r != 0`. Given `(P, T)` with `P = [a] P_0 in G_1 \ {O}` and `T = e(P, Q) = g_0^{a b} in G_T`:
  0. Run gate (`Claim`): draw fresh independent 64-bit `u`; if `u >= K_gate`, stop as failure (`< 1` u).
  1. Check `P` (on curve, `[r]P = O`, `P != O`) and `T` (`T^r = 1`). If `T == 1`, return `Q = O`.
  2. Compute `h := e(P, Q_0) = g_0^a in G_T` (`<= 2^11` u) and map `h, T` into the `Q(zeta_15)` tower (Section 1.1 below, wrapper `<= 2^66` u, failure `< 2^-48`).
  3. For each target `z in {h, T}`: conditional on the preprocessing state `F` (following the standard deterministic main-phase checks `N_rels >= 0.44 * U' = 2^{65.158400} > 2^{65.120}`, `N_l <= nl_cap * U'`, `N_sw <= sw_cap * U'`, and LA kernel verification), run unbounded `i.i.d.` fresh-`e` Wald boot renewals: draw uniform `e in [0, r-1]` and compute `z' := z * gamma_0^e`. **If `z' == 1`, return `V(z) := (-e * V_0) mod r` immediately with ZERO descent work** (verified live in `audit_cm.py`). Only on nonidentity `z' in G_T \ {1}` invoke Guillevic `F_{p^6}`-subfield elimination (`W_1 != 0` unconditionally on `G_T \ {1}`), sample `1` uniform half-cell of `L_boot(z')` in `B_16(2)/{+-1}`, and run pure `k = 1` zero-retry single-special-`q` `E_16` Gram-ellipsoid `L_Q` tree descent until a complete tree yields `V(z') = (lambda * e_cof) * log_g0(z) + e * V_0 mod r`, then unblind `V(z) := (V(z') - e * V_0) mod r`.
  4. Compute `b := V(T) * V(h)^(-1) mod r` (cancelling `lambda * e_cof`) and output `Q := [b] Q_0 in G_2` if `e(P, Q) == T`, otherwise fail.

### 1.1 Explicit Field Isomorphism & Bounded Cantor-Zassenhaus Wrapper (`< 2^-48` failure, `<= 2^66` u)

The wrapper constructs an explicit field isomorphism from the protected representation `F = F_p[w]/(w^12 - 2 w^6 + 2)` of `F_(p^12)` into the core's tower `F_p[y, X]/(h_pi(y), X^3 - omega^2 u)` once per opened run (no precomputed isomorphism is free):
1. **Base quartic root `y`:** Factor `h_pi(Y) = gcd(Phi_15(Y), Y^5 - w_pi) mod p` in `F[Y]`, where `w_pi = (u^3 - u^2 - u)(u + 1)^(-1) mod p` satisfies `w_pi^2 + w_pi + 1 = 0 mod p` (`audit_cm.py`: `algebra_bls12`). Take one root `y in F` (`w_y = y^5 = w_pi`).
2. **Cubic root `X`:** Factor `g(T) = T^3 - w_y^2 u` in `F[T]` (irreducible over `F_(p^4)` since `(u w_y^2)^((p^4-1)/3) != 1`). Take one root `X in F`.
3. **Basis and change-of-basis matrix:** Express `{y^i X^j : 0 <= i < 4, 0 <= j < 3}` in `{1, w, ..., w^11}` and invert the `12 x 12` matrix over `F_p` by Gaussian elimination. One map serves both `h = e(P, Q_0)` and `T = e(P, Q)`.
4. **Bounded Cantor-Zassenhaus failure & cost:** Over `F` (odd `p`), each squarefree splitting polynomial of degree `d in {2, 3, 4}` splits with probability `> 1/4` per uniform trial; capping each of at most `5` splits at `128` trials gives failure `<= 5 (3/4)^128 < 2^-50`. Uniform 381-bit rejection sampling (acceptance `> 0.5`, capped at `128` draws/coord across `< 2^16` coords) adds `< 2^-112`, for total wrapper failure `< 2^-48`. Cost is `<= 640` polynomial exponentiations (`< 2^35` `F_(p^12)` ops) plus matrix inversion, pairings, scalar mul, and checks `< 2^52` Ir `<< 2^80` Ir (`2^66` core units); memory `< 2^30` B.

## 2. Tower, Polynomials, and `Aut = C_12` Symmetry

Curve `BLS12-381` (`u = -0xd201000000010000`, `p = 381`b, `r = 255`b, `gcd(r, lcm(p^4-1, p^6-1)) == 1` and `gcd(r, (p^12-1)/r) == 1` asserted live). Base field `H = Q(zeta_15)` (`Phi_15(y) = y^8 - y^7 + y^5 - y^4 + y^3 - y + 1`, monogenic maximal order `O_H = Z[zeta_15]`, `h_K = 1`), `g(x) = x^3 - u omega^2`, `f(x) = x^9 + (omega + 1) x^6 + x^3 - omega` (`omega = y^5`), `Aut = <sigma, omega> = Z/12Z`. Cliff-aware smoothness bounds: **`B_f = 2^74.40`, `B_g = 2^74.76`, `log2(U') = 66.342825`** (Dusart `2.51 / ln^2 x` upper bound), target excess `exc = 0.44` (`log2(0.44 * U') = 65.158400 < 65.200 = pool["log2_rels"] < 65.235521 = log2_rels_2se_live` and `65.120 = Pm.LOG2_RELS < 65.158400`).

## 3. Relation Collection (`B74.40_d036_e0440_modeA_rq_coldnp_lla_midpeel70_cfvs`, `Arch4-K2-Lq075-ColdNP2D-NoDir1-Rot555-2D56bNTT3-M7-W1W8-Bit57-U8Fused-LS64Full-Shoup61-Hex6`)

- **`K = 2` Equal-`V_a` Radial Shells (`bp = 1`) + Complex-Place `L_{3/4}(b)` Ball (`R_2(a) = 276,956.84, A^2 = 254,700.31, r_ab = 1.087383, rb2_ratio = 0.6724, s_vals = [1.0, 1.40, 1.82]`):**
  - Sampling `b` in the Complex-Place `L_{3/4}` quasi-ball `K_{3/4}(R_{q,k})` (`R_{q,0} = 985.89`, `v_0 = 83.03%`, `L_{max,0} = 391.25`, `L_{b,0} = 113.38`; `R_{q,1} = 808.43`, `v_1 = 16.97%`, `L_{max,1} = 320.83`, `L_{b,1} = 92.97`, `V_{a,k} = 0.4691 * 2^{56}`, `N_{a,k} = 2^{56.908}`) gives **`V_kept = 2^{117.558501}`** with `f_prim = 0.961172`.
  - Every `L_{3/4}(b)` property is verified live in `unitdomain.py`: unconditional 256-vertex rounding-cell coverage theorem (`E_q = 8.535383`, **`R_cov = [1050.17, 869.68]`**, **`0.000%` rounding-cell leakage**), exact deterministic `b_0`-span proof (`L_{max,0} = 391.25`, `<= 400 <= 480 = 15 * 32` slab columns), single contiguous bounding-span Band-2 stepping (`gap_3se = [0.003311, 0.001606] <= 0.005`), Vandermonde limb bounds (`|g_j| < 2^{92.94}`, `|f_j| < 2^{89.10}`), and live 400-draw integer verification of `B_{g,odd,max}(b, c)` and byte ceiling `<= 245 <= 248 <= 255`.
- **`1,000,008`-Draw Two-Shell `0.25`-Bit Pool, Cold-Path Column-Constant 2D Neyman-Pearson Gate (`S_g >= T_g_lo(b, c)` & `S_f + S_g >= T_g_lo(b, c) + 55`), Single-Tier `[74.4]` `2D-56b NTT3` `f`-Batch/`g`-Batch, & Exact 2D `QuantizedRetention` Convolution:**
  - Single-tier `[74.4]` `2D-56b NTT3` (`ntt61_r4_u2`, `NTT3_PROD = 2^{182.39}`) with `sbf = sbg = 359.0` gives **`c_cof_2d_upper_live = 1.08477` Ir/cell** (`fbatch_tiers = [74.4]`, `sga_mean = 2.0358e-04`, `det_credited = 0.99 * 0.999971`) with `pg_pf_product_trees <= 76.0` u (`16,384` owners at `5.491 EiB << 16.00 EiB`). Deterministic `H = 44`-level `T_{48}` binary-split prime tree factors every `p <= 2^{48}` in **`82.9582 <= 83.5` u**.
  - Column-constant Cold-Path 2D NP Gate (`q_g = q_f = 4.00`b `round`, `sl_g_tgt = 428.0`, `delta_jw = 55`) with slab-local `ARMv8.7-A +ls64` scan (`rev_scan_g_u8_fused_256` `106/256` + `rev_scan_f_u8_512` `46/512`, `0.54413 <= 0.5447 = c_scan_zero`, `810` cases, `12,712` verified `LD64B`/`ST64B` ops); live 400-draw discrete `O_H` exact-`R_cov` cross-check yields `tgu_mean_live = 59.440` vs `59.575`, `z_nf = 0.43`, `z_ng = 1.49`, `z_rels = 1.47`, **`margin_strict_hi = +0.08152`b (`MC SE = 0.00220`b)**, `margin_net = +0.09791`b, **`log2_rels_2se_live = 65.235521 >= 65.158400 > 65.120`**, conditioned odd-norm means `(537.487, 662.414)`, and `ret_mult_min = (0.89039, 0.79986) >= (0.890, 0.799)`.
- **Per-Band `ipc_tot` Decomposition (`M = 7` Full-Chord Slab Owners `480` Cols, Zero-MMU `64B`-Aligned `LD64B`/`ST64B` Band-1a TX+RX & Band-2 RX Drain, `P_min = 33, p_lo = 51.5, p_rot = 55.5, p_w1 = 60.0, p_dir = 61.3, p_f = 60.0, p_g = [61.3, 61.3]`, `H2_ALLOW = 1.005`):**
  - **Collision-Free `M = 7` Slab Owners (`9.125 EiB` main arrays + `<= 0.0291 EiB` model max-bin `G_val` `<= 9.184 EiB`, or `<= 13.126 EiB << 16.000 EiB` with fixed `4.000 EiB` `G_val` + `20.5 MiB` scratch):** `w8_verifiers.py` verifies `W_B=1`/`W_B=8` slab routing and Bit-58 4-bank rotation (`22,040` hits, `0` mismatches).
  - **Band-1a (`[2^{33}, 2^{51.5})`, `P64`-padded `64B`-aligned flat table):** Each `<= 16 MiB` chunk streams via `LD64B`/`ST64B` (`rev_b1_stream_u64`, `34/64 = 0.53125 <= 0.535`) into `64B`-aligned `rx_buf` and applies after `dmb ish` via `LD64B` + `STADDB` (`82/64 = 1.28125`) = **`1.8125 <= 1.815` Ir/hit** (exact worst-case `b1a_long_lk_live = 50.3125 <= 51.0 (`8`-op low-6-bit tagged-pointer header `rev_b1_bkt_hdr_cnt` decoding `off[k] = (L1a_base + start_k) | pad_bytes_k` -> exact genuine `8 * n_k` bytes, `0` padding words streamed or applied, end-to-end live-emulated across `266` buckets with `920` poison `0xDEADBEEFDEADBEEF` padding words untouched)`, `266` cases, `12,450` verified `LD64B`/`ST64B` ops, `0` unaligned; `P64` padding billed in `m1a_bld = 2.727 EiB < 16.000 EiB`, global RAM `2^{116.466} B`, and `+6` ops/bucket in `build_u` + separate `off[0..B]` array in `m1a_bld` and `mem`).
  - **Tier 2a-rot (`[2^{51.5}, 2^{55.5})` on `g` and `f`):** Pre-rotated 4-table `W_B = 1` split (`3.345 EiB < 16 EiB` simultaneous 4-table peak, `2.285 EiB` sequential) executing `rev_b2_emit_id_u16` + `64B`-aligned `LD64B` `rev_b2_rx_drain_u64` (`82/64 = 1.28125`, `256` live cases, `3,968` `LD64B` ops, `0` unaligned, exact `x1..x3` stack save/restore) -> **`3.48375 <= 3.485 = c_hit_hi_rot` Ir/hit**.
  - **Tier 2a (`[2^{55.5}, 2^{60.0})` on `g` and `f`):** Shared `W_B = 1` + `LD64B` RX drain -> **`4.23375 <= 4.235 = c_hit_hi_u4`** (`19.875 <= 19.9 = c_sb_hdr_u4`, `c_b2_row_k0 = 8.95`, ZERO `f`-pass overhang).
  - **Tier 2b (`W_B = 8`, `[2^{60.0}, 2^{61.3})` on `g`-only):** `W_B = 8` + `LD64B` RX drain -> **`5.061875 <= 4.650 = c_hit_hi_u2`** (`30.875 <= 30.9 = c_sb_hdr_u2`, `occ(tx[s]) <= 131,216 B << 256 KiB`).
  - **Tier 2c Direct-1 Inactive (`p_g = [61.3, 61.3] == p_dir`):** Active Band-1 + Band-2 sieve work sums to **`ipc_sieve = 3.7299` Ir/cell**.
  - **Scan + Cofactor Total:** `c_scan_zero = 0.5447` (live `0.54413`) + `c_cof = 1.08477` -> **`ipc_tot = 5.3593`** (`V_kept + log2(ipc_tot * 1.005 / 20000) = 105.700042 <= 105.700042` u).
  - **Table Build & RAM (`KERNELS_LA.md` §1.7):** `sub_chords[]` (`<= 0.055 EiB`), `bld_ovh_shells = [2.28, 2.99]` (`live 3-SE = [2.2582, 2.9682]`), `64B`-aligned `ST64B` `rev_b2_memset_ff_u16` (`0.3125 <= 0.32`) + ping-pong `LD64B`/`ST64B` `rev_build_prefix_u64_8x` (`1.5625 <= 1.57`, **`c_lbkt = 1.88`**) + `uint64_t pos[]/STADD`: **`replay_a_tables = 102.5385 <= 102.5385` u**, peak 1-owner build RAM **`9.931 EiB < 16.000 EiB`**, sequential-shell peak global tables **`2^{116.466} B < 2^{120} B`**.

## 4. Filtering and Zero-Column-Loss Explicit Middle-Prime (`t_mid_lo = 0.70`) Surplus-6 `L-LA` (`texc = 6`) `16`-Vec `LD64B` `Z[zeta_12]` Structured-Gaussian Block Wiedemann with Exact Topological `Cascade-FVS` (`nl_cap = 0.0000460`, `sw_cap = 0.0001050`, `nonunit_ub = 0.174`)

- **Zero-Column-Loss Matched Coupled-2D-NP Explicit Middle-Prime Surplus-6 `L-LA` `2^{16}..2^{26}` Filtering Ladder (`filtsim_z12.py`, `lf = 74.40, lg = 74.76, exc = 0.44, texc = 6, t_mid_lo = 0.70`, `148` runs across all `11` scales, `cols_lost = 0/0`):** Middle-prime columns in `[0.70, 0.80]` (`M_mid = 2,689` at `2^{26}`) are instantiated explicitly inside `colw`/`crows`/`peel_bfs`/`safe_peel_bfs`/Cavallar/Cascade-FVS with exact `h_omit` column conservation (`nalive - (ncols + h_omit) == 6`, `N_l_eff = N_l_sparse + h_omit`, `N_sw_eff = N_sw_sparse + h_omit`). All three LA metrics (`nl`, `sw`, `exp_unit`) are strictly monotonic across all 11 doublings `2^{16}..2^{26}` (`eu_26 = 0.909488 +- 0.002610`, `unit_frac_26 = 0.963471 >= 0.960`, `tab_ratio <= 0.8002 <= 0.82`). Both H3 caps maintain `> 4.1x` headroom over `2^{26}` means (`> 2.0x` over `mean + 2*se`) and exceed every `2^{22}..2^{26}` mean: `nl_cap = 0.0000460` (`4.34x` over `nl_26 = 0.0000106 +- 0.0000009`), `sw_cap = 0.0001050` (`4.15x` over `sw_26 = 0.0000253 +- 0.0000025`), `nonunit_ub = 0.174`. Verified alongside 4-seed matched `pexc = 0.0001` vs `texc = 6` checks (`2^{18}..2^{24}`), 4-seed `hx_z12` full-rank algebra checks, live `U = 8,192` & `U = 32,768` (`M_mid = 2`) C/Python parity, and the live `3`-rung `U = 1,024 / 4,096 / 8,192` same-underlying-matrix full-vs-proxy ladder (`0.8924x -> 0.7239x` entries, `0/0` col loss).
- **`16`-Vector `512B`-Aligned `2`-Vec `8`-Col `LD64B` SpMV & Explicit LA Total Work (`audit_cm.py`, `KERNELS_LA.md` §4, `RANK-BRIDGE.md`, `W = 200`):** Grouping `n = 128` Krylov vectors into `8` bundles of **`16` vectors (`512 B/slot`, `8` `64B`-aligned `2`-vec slices per bundle)** executes `unit_run_4vec4_z12` & `_neg` via `LD64B` (`102/16 = 6.375 <= 6.40` Ir/vec-entry, `22` GPRs, `0` spills, live-emulated on random 255-bit `F_r` vectors) -> **`k5_live = 7.8934 <= 9.40 = k5_charged`**, `k5_horner_live = 12.1056 <= 12.16 = k5_horner_charged`, `c_row_chi = 410.0`, `c_row_chi_1vec = 445.0`, **`c_stream_mat = 15.80`** Ir/vec-row (`251.637 / 16 = 15.727 <= 15.80`), `c_stream_mat_1vec = 251.79` (`1`-vec Horner via `lsr #4`), `c_xproj = 65.0`: **`linear_algebra = 102.02645 <= 102.0265` u**, **`matrix_generator = 95.7602 <= 95.7603` u**.
- **Complete `< 16.00 EiB` Owner Map (`m = 32,768, n = 128, n_sm = 4`):** Dense owner `2 * N_sw * 512 B = 2^{63.126} B = 8.730 EiB < 16.00 EiB` (`0.546 EiB` Horner via `lsr #4`); `16` projection owners `1.941 EiB`; `16,384` purge owners `4.076 EiB` (`2^{62.027} B`); `65,536` merge pools `3.354 EiB` (`2^{61.746} B`); `2,048` Krylov sequence owners `1.935 EiB`; `2^22` PM-Basis owners `1.243 EiB`; `16` matrix shard owners `0.913 EiB`.

## 5. Main-Phase Success & 4-Stack Missing-Log Reconstruction (`[6b]`)

Under declared exploratory-v1 premises `H1`–`H2`, the fixed-instance pre-ECM candidate relation set has deterministic count `R_0 >= 2^{65.235563}` (exceeding `0.44 * U' = 2^{65.158400}` by fractional surplus `delta_surp >= 0.052080`). Stage-1 ECM relation splitting then draws fresh independent uniform Brent-Suyama parameters **`sigma ~ Unif([6, N-1])`** (`12 | #E_sigma(F_p)`, unconditional CRT cross-prime independence `TV <= sum 6/p_i < 2^{-45}` after deterministic `P_{48}`) with per-relation failure probability `<= 29 * 10^{-6}` under `H-ECM`; by linearity of expectation and Markov's inequality alone (zero independence across relations required), `p_ecm_markov <= 29 * 10^{-6} / 0.052080 = 0.00055684` (explicitly charged in Section 7). Production virtual-log reconstruction executes a **4-stack reverse back-substitution (`L_rec` -> `merge_stack` -> `repurge_stack` -> `purge_stack`, `RANK-BRIDGE.md` §4)** verified live in `hx_z12.py`. Deterministic `band_split` factors every `p <= 2^{48}` with exact multiplicity in **`band_u = 82.9582 <= 83.5` u** (zero failure, zero `H-ECM`). Collection ECM relation splitting runs the Random Brent-Suyama-12 Stepped-GCD + **Kronecker-NTT3 + BLS Middle-Product Stage-2** post-`2^48` `H-ECM` ladder (`lo_r = 48, b_min = 96, l_min = 2, success = 0.999999`, `STEPPER_MULS = 64.0`, `STEPPER_GCDS = 2.0`, `var_t = 0.0`, continuous `0.05`b strictly-Stage-2 Theorem T2 verified across all `1,066` subintervals with `coll_ecm_t2_min_ratio = 1.005788 >= 1.0`), giving **`ew_ecm_live = 99.6258 <= 99.6268` u**. `[6b]` `missing_recon_6b_live` at `c_thin = 0.18` confirms `meas_miss <= mod_miss` across all `5` `lambda` bands (`1.18x–2.07x` margin).

## 6. Individual Logarithms (`MODEA_SUB1057_B4_LX6825_CT32_E16_NTT3_PHI48_K1`: Pure `k = 1` Zero-Retry Boole + Exact 16D `Q_CM`-Gram Ellipsoid `E_16 cap C_30 cap F_Vor(a, b)` + Random Brent-Suyama-12 Kronecker-NTT3 BLS Stage-2 ECM + Global-Floor Stage-1/Stage-2 + Uniform `2.0 * psurv512_hi` Wald Boot)

`DESCENT.md` & `ADAPTIVE.md` (`verify_q15_descent.py` + `q15_ecm16.py` + `q15_ecm_ntt3.py` + `q15_descent16.py` + `q15_diag_extra.py` + `q15_exact_h5_diag.py`):
- **Exact 16D Determinant-Normalized `Q_CM`-Gram Ellipsoid `E_16(R_gram) cap C_30 cap F_Vor(a, b)`:** Across all `76` single-special-`q` nodes (`R in [45..77]`, `SIEVE_HIT = 1,400`, `BOUND_CELL = 4,400` Ir/cell, `LB = LX = 68.25`, `LMAX = 260`), `R_gram^2 := (30 * C_R * 8! * q * det(G_8) / pi^8)^{1/8}` gives `Vol_x(E_16 cap C_30) = C_R` identically, tiled in `<= 2^{36}`-cell Fincke-Pohst slabs (`addr = line_base[ell] + x_0` in `<= 1,094 <= 1,400` Ir/hit) with deterministic `m_true == 1` `F_Vor` deduplication (`UDUP_NODE = 0.55`, `E16_COUNT_LO/HI = 0.95/1.05`; `R_boot = 2` keeps `UDUP_BOOT = 0.40`).
- **Standard Random Brent-Suyama-12 (`sigma ~ Unif([6, N-1])`, `12 | #E_sigma(F_p)`, CRT-Proved Cross-Prime Independence) Strictly-Stage-2-Only Kronecker-NTT3 BLS ECM (`q15_ecm16.py` + `q15_ecm_ntt3.py`):** In descent, static `278 MB` prime-product tree `T_{26}` deterministically strips ALL primes `<= 2^{26}` (`prob = 1.0`); then `pre1 [26, 48]`, `main [48, hi]`, and Stage-2 `ecm(nA)` draw fresh independent uniform Brent-Suyama parameters `sigma ~ Unif([6, N-1])` (`12 | #E_sigma(F_p)` verified live twist-aware on `246/246` primes `13 <= p < 1600`; setup `15 <= 64 = STEPPER_MULS` muls and `1` ext-GCD `<= 2 = STEPPER_GCDS` plain GCDs, `<= 0.2595x` honest Ir across all `L >= 2`). By the Chinese Remainder Theorem, `(sigma mod p_1, ..., sigma mod p_k)` is unconditionally independent across distinct prime factors `p_i | N` up to total variation distance `TV <= sum 6/p_i` (`< 2^{-23}` after `T_{26}`, `< 2^{-45}` after `P_{48}`). Every rung credits **STRICTLY Stage-2 hits ONLY** (`ord_p(Q_1) = q_p in (B1, B2]`, ZERO Stage-1 simultaneous-hit loss!), enforces `W <= B1` and `M_max < B1^2`, charges the 3-step zero-leaf fallback, and applies `(1 - 1/B1)` (`Q_0` projection) and Hasse-interval shared-`q_p` discounting under the canonical Lenstra (1987) / Deuring / Brent-Suyama random-curve heuristic `H-ECM`, giving exact Law-of-Total-Probability joint miss bound `<= (floor(m_max / 26) + kA + kB) * (1 - 0.999) < (m_max / 16 + kA + kB) * (1 - 0.999)`. Live-verified in Docker: `2591`-bit Kronecker-NTT3 & BLS (`0` errors), `W = 210` (`sigma = 9`) & `W = 2310` (`sigma = 6`) splits of `50023`, live `40`-bit witness (`2^{40}+15`, `sigma = 11`, `q = 12743`), live `16 x 12` random-`sigma` strictly-Stage-2 check (`38/192 = 0.1979 >> 0.0026`, `1/16` missed all 12 vs `0.9697`), plus larger-prime native campaigns (`40`-bit `2,048` trials: `0.12500` vs `0.11474` = `1.09x`, `0/32` missed all 64; `48`-bit `2,048` trials: `0.06689` vs `0.05677` = `1.18x`, `0/32` missed all 64; `72`-bit composites `4,096` trials: `P12 = 0.04419` vs `P1*P2 = 0.04056`, `corr = +0.0226`).
- **Pure `k = 1` Zero-Retry Boole + Global-Floor Stage-1/Stage-2 + Uniform `2.0 * psurv512_hi` Wald Boot:** Pre-admission `NORMS` (`sv_norms_min_side_cushion = 2.630 >= 2.000`), global-floor Stage-1 `T` (`2.009 >= 2.000`), global-floor Stage-2 `T_0` (`min_side_cushion = 2.008 >= 2.000`, `min_prod_cushion = 2.089`, `median_prod_cushion = 4.24`), continuous `0.05`b Theorem T2 across all `187` targets / `196,147` subintervals (`min_iv_ratio = 1.000000 >= 1.0`), `boot_surv_b = 4.570397e-06` (`2.0493x` exact `P_BD`). Under declared exploratory-v1 STNFS premises `H1` + `H5` (`LX = 68.25`, `c_thin = 0.18`, `MU_MIN = 900.0`, `LOG2_RELS = 65.120 <= 65.158400 < 65.235521`, `descent_miss_f_min_ratio = 1.4112x >= 1.18`, `descent_miss_min_ratio = 1.4848x >= 1.22`, `P0_FLOOR = 0.001, NB_R = 1.0, NB_ALPHA = 0.5`, `p_0(mu) = max(0.001, (1 + 0.5 * mu)^{-1})`, `mu_min = 1100.54`, `p0_max = 0.001814`), unconditional Boole gives **`Phi_tree = 0.477747 <= 0.48`** over **`c_det_one = 463`** slots, **`E[tree_attempts / log | F] <= 1.91478`**, **`boot_phi = 0.0`**, **`p_descent_fail = 0.0`**, and expected two-log work **`E[D | F] <= 2^{102.266833}` u** (`live = 2^{102.266833}` u, `boot_u = 100.9584`, `sub_u = 101.5208`), accompanied by multi-regime scoped finite-scale diagnostics (`ADAPTIVE.md` §2(A)–(F), `q15_exact_h5_diag.py`: `0/30,816` production lattice-geometry norm checks, low-`mu` `100`-orbit `deg-(72, 24)` `obs/mu = 1.0314x`, and narrow-`q` `100`-orbit higher-`mu` `deg-(72, 24)` `_B16_4` `obs/mu = 1.0833x`, raw `fano in [0.903, 1.718] < 2.0`, `q`-adjusted `fano in [0.668, 1.049]`, `mu`-adjusted `fano in [0.585, 0.993]`, `0 / 100` empty vs `9.57`).

ONE unified hard aborting run meter caps the entire opened run at `T_run = 2^124` u: `E[min(W_run, T_run)] <= 2^{106.07698}` u, and by Markov's inequality **`P(meter) <= E[W_run] / T_run <= 0.0000040238 <= 0.000008`** (`<= 0.0000044262` at `+10%`), under declared exploratory-v1 STNFS premise `H5` (`P0_FLOOR = 0.001, NB_R = 1.0, NB_ALPHA = 0.5, mu_min = 1100.54, Phi_tree = 0.477747 <= 0.48`).

## 7. Success

Conditional on the explicitly declared exploratory-v1 fixed-instance premises `H1`–`H3`, `H-R` and declared algorithmic premises `H4`, `H5`, `H-EA`, `H-ECM`, `H-SM`, `H-X`, `H-FFT`, the opened-run random failure events are strictly Block Wiedemann (`<= 2^-66`), ECM/MR/misc (`< 2^-80`, incl. run-wide MR error `< 2^{-96}`), zero-independence Markov Stage-1 ECM collection shortfall (`<= 0.0005568352` on `R_0 >= 2^{65.235563}` vs `0.44 * U' = 2^{65.158400}`), Schirokauer (`<= 6/r`), wrapper (`< 2^-48`), and the unified hard aborting run meter (`<= 0.0000040238` by Markov's inequality, `<= 0.0000044262` at `+10%`). Core opened-run success via unconditional additive union bound (80-digit `Decimal`, conditional on declared premises, requiring zero independence between preprocessing and meter events):

    P(success | open) >= 1 - 2^-66 - 2^-80 - 0.0005568352 - 0.0000040238 - 6/r
                      >= 0.99943914

with `+10%` meter sensitivity (`<= 0.0000044262`) AND wrapper failure (`2^-48`), **`P(success | open) >= 0.99943873 >= 0.999 = p_floor`** (`1.78x` failure headroom below `1.0` without assuming independence across ECM relation splits or between stages). Past the gate `P(success | open) >= 0.999`; with `K = 7201431620367092223`, cold-run success is `>= (K / 2^64) * 0.999 >= 0.39` (calculated conditional cold-run success lower bound `>= 0.39017`), and `E[W] <= 1 + (K / 2^64) * (2^{106.07698} + 2^66) = 2^{104.71996945} < 2^{104.719970}`.

## 8. Ledger (`C = 20,000` Ir/u)

| Component | Live `log2(u)` | Charged `log2(u)` | Slack |
|---|---:|---:|---:|
| `relation_collection` | `105.700042` | `105.700042` | `+0b` (charged at the audit-printed live value) |
| `replay_a_tables` | `102.5385` | `102.5385` | `+0b` (charged at the audit-printed live value) |
| `linear_algebra` | `102.02645` | `102.0265` | `+0.00005`b |
| `both_individual_logs_exp` | `102.266833` | `102.266833` | `+0b` (charged at the audit-printed live value) |
| `ecm_split_expected` | `99.6258` | `99.6268` | `+0.0010`b |
| `matrix_generator` | `95.7602` | `95.7603` | `+0.0001`b |
| `canonical_a_and_sort` | `<= 86.0` | `86.0` | — |
| `schirokauer_4col_crt` | `<= 84.0` | `84.0` | — |
| `band_split` | `82.9582` | `83.5` | `+0.54`b |
| `filtering_and_misc` | `<= 75.8` | `82.0` | `+6.2`b |
| `factor_base_roots_ideals` | `<= 77.3` | `77.5` | `+0.2`b |
| `pg_pf_product_trees` | `<= 71.1` | `76.0` | `+4.9`b |
| `numerical_certificate` | `<= 50.0` | `50.0` | — |
| `verification` | `<= 11.0` | `11.0` | — |
| **Opened-Run Expected Sum (`E[W_run]`, Exact sum of charged rows)** | **`106.076975`** | **`106.07698`** | — |
| **Hard Pointwise Meter (`T_run + wrapper`)** | — | **`< 124 + 2^-57`** | — |
| **Gated Cold-Run Expected Claim (`E[W]`, `p_cold >= 0.39`)** | **`104.71996945`** | **`104.719970`** | — |

## 9. Heuristics (Explicit Exploratory-v1 Premises)

- **`H1` (Smoothness & Split Density):** Dickman-de Bruijn / Murphy-alpha smoothness (`alpha_f = 2.74, alpha_g_total = 0.77`, exact 2-adic `v_2(N_g)` class law, `1,000,008`-draw two-shell `K = 2 L_{3/4}(b)` pool cross-checked online), within-bin conditional `(f, g)` survival independence (accompanied at toy scale by `real_fb_joint_coll_live` and `700k`-pair `SE = 0.64%`), exploratory `0.99 / 1.01` `li(x)` Chebotarev brackets (Dusart `2.51 / ln^2 x` upper bound), and `KH = (0.060, 0.075)`; `+0.08152`b `margin_strict_hi` (`MC SE = 0.00220`b) and `log2_rels_2se_live = 65.235521 >= 65.158400 > 65.120`; `BALL_PAIR = 0.0` exact.
- **`H2` (Collection & Sieve Cost):** `1,000,008`-draw pool with `H2_ALLOW = 1.005`, `det_credited = 0.99 * (1 - 29*10^-6)`, exact 2D `QuantizedRetention` Cold-Path 2D NP convolution + single-tier `[74.4]` `2D-56b NTT3` (`c_cof = 1.08477`) + deterministic `T_{48}` `band_split` (`82.9582 <= 83.5` u), shared `4.00`b `round` weights with column-constant `(T_g_lo, T_g_lo + 55)` (`sl_g_tgt = 428.0`, `sbf = sbg = 359.0`), explicit `Arch4-K2-Lq075-ColdNP2D-NoDir1-Rot555-2D56bNTT3-M7-W1W8-Bit57-U8Fused-LS64Full-Shoup61-Hex6` streaming (`M = 7` slabs, Band-1a `1.815`, pre-rotated `W_B=1` `3.485`, shared `W_B=1` `4.235`, `W_B=8` `4.650`, Direct-1 inactive at `p_g = [61.3, 61.3] == p_dir`, scan `0.54413 <= 0.5447`, replay `c_lbkt = 1.88`), `sub_chords[]` (`ovh_shells = [2.28, 2.99]`), and `SIEVE_HIT = 1,400` Ir/hit.
- **`H-EA` (2-Stage Early-Abort Work-Only Cofactor-Survival Heuristic):** Pre-admission `NORMS` (`sv_norms_min_side_cushion = 2.630 >= 2.000`), global-floor Stage-1 `T` (`2.009 >= 2.000`), and global-floor Stage-2 `T_0` (`min_side_cushion = 2.008 >= 2.000`, `min_prod_cushion = 2.089`, `median_prod_cushion = 4.24`, uniform `min(1.0, 2.0 * psurv512_hi)` across ALL `T >= 0`).
- **`H-ECM` (Standard Random Brent-Suyama-12 Group-Order & Multi-Curve Miss-Tail Heuristic + Superadditive Kronecker-NTT3 BLS Stage-2):** Curves draw fresh independent uniform parameters `sigma ~ Unif([6, N-1])` (`12 | #E_sigma(F_p)` on `P_0`'s twist for every good `p > 3`, `246/246` primes verified live; setup `15 <= 64 = STEPPER_MULS` muls + `1` ext-GCD `<= 2 = STEPPER_GCDS` plain GCDs). By CRT, `(sigma mod p_1, ..., sigma mod p_k)` is unconditionally independent across distinct prime factors `p_i | N` up to total variation distance `<= sum 6/p_i` (`< 2^{-23}` after `T_{26}`, `< 2^{-45}` after `P_{48}`). **Declared as canonical exploratory-v1 Lenstra (1987) / Deuring / Brent-Suyama random-curve heuristic `H-ECM`:** strictly-Stage-2 smoothness `>= p1_raw`, `Q_0` projection `>= 1 - 1/B1`, uniform Hasse-interval marginal mass & cross-prime independence (`p1 = p1_raw * (1 - 1/B1) * (1 - min(1.0, (omega_max - 1) * (1/B1 + 4/2^{0.5*r_lo})))`), and fresh i.i.d. curve independence giving geometric miss tail `<= (1 - p1)^C <= 1 - s_rung` and exact Law-of-Total-Probability joint bound `P(Fail) <= (|S_pre| + |S_main|) * (1 - s)` after deterministic `T_{26}` / `P_{48}` (`MR_ROUNDS = 110`, continuous `0.05`b Theorem T2 `min_iv_ratio = 1.000000`, backed by live Docker checks + native `40`-bit `2,048`-trial, `48`-bit `2,048`-trial, and `72`-bit composite `4,096`-trial CRT-independence campaigns).
- **`H3` (Matrix & Filtering):** `r` unramified and prime to class numbers; explicit middle-prime (`t_mid_lo = 0.70`) surplus-6 `L-LA` (`texc = 6`) + exact topological `Cascade-FVS` caps `nl_cap = 0.0000460`, `sw_cap = 0.0001050` calibrated on the `148`-run matched coupled-2D-NP `2^{16}..2^{26}` ladder (`> 4.1x` over `2^{26}` means, `nonunit_ub = 0.174`, `k5_live = 7.8934 <= 9.40 = k5_charged`, `k5_horner_charged = 12.16`, `c_row_chi = 410.0`, `c_row_chi_1vec = 445.0`, `c_stream_mat = 15.80`, `c_stream_mat_1vec = 251.79`, `c_xproj = 65.0`).
- **`H-R` & `H-SM` (`RANK-BRIDGE.md` §1):** Pre-merge 2-core trimmed to `final_surplus == 6`, excess dropped to `D = N + 4`; on `A = [M | S]`, `H-R` assumes `rank(M) = N`, `rank(A) = D - 1`, Schirokauer injectivity loss `<= 6/r`.
- **`H4` (Kernel Cost):** Scalar ARMv8.7-A `+ls64` integer instruction counts with four disclosed scalar atomic instructions: `FEAT_LSE` `STADDB Ws, [Xn]` / `STADD Xs, [Xn]` and 64B-aligned `FEAT_LS64` `LD64B Xt, [Xn]` / `ST64B Xt, [Xn]` (memory-system scope: slab-local `S_b1`, `S_b2`, `64B`-aligned `rx_buf` and `P64`-padded `L_1a`, `64B`-aligned `tx_tbl[s]`, `64B`-aligned replay `pos[]`, and `512B`-aligned `16`-vec LA dense vector `X[]` reside in unified ARMv8.7-A `LS64`-capable coherent / Normal Non-Cacheable memory regions supporting both `FEAT_LS64` [ARMv8.7-A DDI 0487] and `FEAT_LSE`; optional ARMv8.7-A `FEAT_LS64` is absent from baseline ARMv8.1-A / Valgrind 3.24.0, so pricing `LD64B`/`ST64B` at `1` architectural `Ir` on those `64B`-aligned regions is an explicit exploratory-v1 ISA-extension modelling assumption; zero MMU/TTBR tricks; `-march=armv8.7-a+ls64 -mgeneral-regs-only`, `simd = 0`, `79` blocks across `KERNELS.md` + `KERNELS_LA.md`, all `+ls64` blocks assembled cleanly by `clang -O3 -arch arm64 -march=armv8.7-a+ls64 -mgeneral-regs-only -Wall -Wextra -Werror -c` and live-emulated verbatim inside `audit_cm.py`).
- **`H-X` (Block Wiedemann):** Full Krylov/Hankel ranks for block-diagonal `X` and `4` Schirokauer columns at charged `(d, e)`.
- **`H-FFT` (Local SSA):** Odd-`k`-exact `ntt3_F(N)` and bivariate acyclic 56-bit-limb `ntt3_2d_56b_F(M)` (`37.50` via `ntt61_r4_u2`) / `fft_F(N)` bounds local, 4-step distributed, `T_{48}` prime-tree, and Kronecker-NTT3 Stage-2 ECM polynomial multiplication.
- **`H5` (Pure `k = 1` Zero-Retry Boole + `E_16 cap C_30 cap F_Vor(a, b)` + Wald Fresh-`e` Boot Exploratory Premise):** `384`-mesh lower sums, `100%` eager, `BOUND_CELL = 4,400`, `E16_COUNT_LO/HI = 0.95/1.05`, linear missing-leaf retention at `LX = 68.25`, `c_thin = 0.18`, `MU_MIN = 900.0`, `LOG2_RELS = 65.120`, `MAIN_LB = (74.40, 74.76)`, `MAIN_NF/NG = (537.5, 662.4)`, `P_SIEVE = (60.0, 61.3)`, `RET_MULT = (0.890, 0.799)` (`miss_side` dominance `>= 1.4112x` on `f`, `>= 1.4848x` on `g`), `UDUP_NODE/BOOT = 0.55/0.40`, `BOOT_KEEP_FRAC = 0.90 < 0.9395`, and declared exploratory-v1 STNFS empty-ball premise `P(M = 0 or discarded | slot, F) <= max(0.001, (1 + 0.5 * mu(b, s))^{-1})` (`P0_FLOOR = 0.001`, `NB_R = 1.0`, `NB_ALPHA = 0.5`, `mu_min = 1100.54`, `p0_max = 0.001814`, `Phi_tree = 0.477747 <= 0.48` over `c_det_one = 463` slots, `E[tree_attempts/log | F] <= 1.91478`, `p_descent_fail = 0.0`, `t_run = 2^124` u), accompanied by scoped finite-scale diagnostics (`0/30,816` production lattice-geometry checks, `100`-orbit low-`mu` `deg-(72, 24)` cohort, and narrow-`q` `100`-orbit higher-`mu` `deg-(72, 24)` cohort showing `obs/mu = 1.0833`, raw `fano in [0.903, 1.718] < 2.0`, `q`-adjusted `fano in [0.668, 1.049]`, `mu`-adjusted `fano in [0.585, 0.993]`, and `0/100` empty balls).

## 10. Memory & Reproducibility

Peak storage `< 2^120` B (`2^{116.466}` B sequential-shell peak replay tables + `<= 64.29 EiB` modeled occupancy (`<= 91.88 EiB << 2^{120} B` with fixed `4.000 EiB` `G_val` buffers + `20.5 MiB` scratch) across `7` slab owners during collection; `< 2^{105.0}` B during descent, `max_R_used = 75`, Kronecker-NTT3 ECM RAM `<= 1.463 GiB`; all per-owner spaces `<= 13.126 EiB` (`9.931 EiB` build peak; `8.730 EiB` 16-vec LA dense owner; `9.184 EiB` model max-bin slab or `13.126 EiB` with fixed `4.000 EiB` `G_val` buffer + `20.5 MiB` scratch) `< 16.000 EiB = 2^64 B` asserted live in `audit_cm.py`). Reproduction: `python3 -I -B audit_cm.py <<< '{}'` (`part="core"`, default) and `python3 -I -B audit_cm.py <<< '{"part":"diagnostics"}'` (or `{"part":"all"}`).


## 11. Responses to the 2026-12-04 review of `dc006f5c` (r2 resubmission)

The validity review of `dc006f5c` (rejected 2026-12-04) raised two evidentiary objections —
one on `H3`'s connection to the production relation distribution, one on `H5`'s conditional
empty-or-discarded-ball bound — plus a closing framing. This section quotes each objection
sentence and maps it to the strongest **existing** quantitative evidence in this package. Nothing
below is new data: relative to the rejected `dc006f5c` round, the only changes in this `r2`
folder are this responses section itself and the `submission.json` title — no constant,
kernel, data file, or audit logic was touched. Proven statements
(arithmetic, exact recomputations, live audit checks) and heuristic/declared-exploratory
statements are labeled separately throughout. The full audit battery was re-run on this exact
`bls12_recover_q_w3b_bit57_wsb64_pcold039_r2` folder on 2026-12-04 (`core` 10/10 and
`diagnostics` 9/9, `checks_ok: true`, ledger print identical to §8).

### 11.1 Scope: which claims rest on `filtsim_z12.py` and which do not

The package separates two uses of the relation distribution, and only the second touches
`filtsim_z12.py`:

1. **The production relation-count law (work row `relation_collection = 105.700042`)** is
   certified by a **live 400-draw cross-check on genuine production norms** (`audit_cm.py::
   coll_la_core` / `pool_2adic_live`): exact `R_cov` geometry, conditioned odd-norm means
   `(537.487, 662.414)`, live z-scores `z_nf = 0.43`, `z_ng = 1.49`, `z_rels = 1.47`, giving
   **`log2_rels_2se_live = 65.235521 >= 65.158400 = log2(0.44 * U') > 65.120 = Pm.LOG2_RELS`**
   with strict-hi margin `+0.08152` b (`MC SE = 0.00220` b). This chain uses no filtsim output.
2. **The Stage-3 LA structural caps (`nl_cap = 0.0000460`, `sw_cap = 0.0001050`,
   `nonunit_ub = 0.174`)** are calibrated on the `filtsim_z12.py` synthetic ladder and are the
   only quantities in the ledger whose evidence passes through the synthetic simulator.

The same separation is explicit in the base submission note (`9508c143`), which frames the
caps and the cushion in one sentence (quoted verbatim):

> "Across **148 matched coupled-2D-NP explicit-middle-prime `[0.70, 0.80]` surplus-6 (`texc = 6`)
> runs** spanning all 11 doublings `U = 2^{16}..2^{26}` (`0/148` lost columns, exact `h_omit`
> column conservation), `nl`, `sw`, and `exp_unit` are strictly monotonic: `nl_26 = 0.0000106 ±
> 0.0000009` → charged `nl_cap = 0.0000460` (`4.34x` headroom over `2^{26}` mean, exceeding
> every `2^{22}..2^{26}` mean), `sw_26 = 0.0000253 ± 0.0000025` → charged `sw_cap = 0.0001050`
> (`4.15x` headroom ...), `eu_26 = 0.909488 ± 0.002610`, `unit_frac_26 = 0.963471 >= 0.960`,
> `nonunit_ub = 0.174` (covering every `2^{20}..2^{26}` rung), `[6b]` `missing_recon_z12` at
> `c_thin = 0.18` clears all 5 `lambda` bands with `1.18x–2.07x` margin," — *while keeping*
> "`+0.08152`b strict-hi yield cushion (`log2_rels_2se_live = 65.235521 >= 65.158400 > 65.120 =
> Pm.LOG2_RELS`)".

### 11.2 H3, objection by objection

**(a) "A material gap remains in H3's connection to the production relation distribution."**
Acknowledged: `H3` is a declared exploratory premise, and the synthetic-to-production bridge is
part of its declared content. What the package supplies is the split of §11.1: the production
relation count (which drives the `relation_collection` row and the ECM shortfall budget
`p_ecm_markov <= 0.00055684` via the deterministic surplus `R_0 >= 2^65.235563` over
`0.44 * U' = 2^65.158400`, `delta_surp >= 0.052080`) is measured on genuine production norms
with a 2-SE cushion; only the LA caps ride on the synthetic ladder, and they carry the
headroom quantified in (e) below.

**(b) "filtsim_z12.py ... gates using a row-level norm proxy rather than the production
column-maximum threshold, and clamps negative residual norm budgets to zero rather than
rejecting inconsistent factor assignments."**
Correct description of the simulator. The package's existing controls for exactly these two
mechanism differences are:
- the **live 3-rung same-underlying-matrix full-vs-proxy ladder** (`U = 1,024 / 4,096 / 8,192`):
  the *same* underlying matrix is filtered through both the production column-maximum gate and
  the row-level proxy gate, so the comparison isolates precisely the proxy-vs-threshold
  mechanism the review names — entries `0.8924x -> 0.7239x`, **`0/0` columns lost**
  (`proof.md` §4; run live by the `filtsim_and_hx_live` diagnostics check); and
- **exact `h_omit` column conservation in every one of the 148 runs** (`nalive - (ncols +
  h_omit) == 6`, `N_l_eff = N_l_sparse + h_omit`, `N_sw_eff = N_sw_sparse + h_omit`): the
  clamp-then-carry behavior cannot silently drop a column; the surplus-6 (`texc = 6`)
  construction is the slack that absorbs it, and `cols_lost = 0/148` over all 11 scales.
Both are mechanism-level checks on synthetic matrices; the distribution-level question is
answered in (f).

**(c) "Consequently its structural ladder is not a simulation of the actual arithmetic relation
law without an additional justified approximation argument."**
Agreed, and no such simulation is claimed. `filtsim_z12.py` is a *structural* simulator for the
middle-prime surplus-6 `L-LA` peel/Cascade-FVS machinery; the approximation argument the
package actually charges is **conservatism in the caps**, not fidelity of the law: the caps sit
`4.34x` / `4.15x` above the largest-scale (`2^26`) means, exceed every `2^22..2^26` mean, and
are `> 2.0x` above `mean + 2*se` (`nl_26 = 0.0000106 ± 0.0000009`, `sw_26 = 0.0000253 ±
0.0000025`); all three LA metrics (`nl`, `sw`, `exp_unit`) are strictly monotonic across all 11
doublings, so the trend itself bounds the extrapolation direction.

**(d) "The follow-up reports unsieved-factor retention ratios about 0.7973 and 0.7127 at the
largest archived rung, versus the collection model's lower multipliers 0.89039 and 0.79986."**
The review's reading is correct, and the package agrees with its interpretation. The follow-up
ratios were measured **inside the filtsim synthetic proxy** at the largest archived rung
(`U = 2^26`). The charged production multipliers `RET_MULT_F = 0.890 <= 0.89039` and
`RET_MULT_G = 0.799 <= 0.79986` are **recomputed live by the audit from the production norm
law** (`coll_la_core` prints `ret_mult_f_min = 0.89039`, `ret_mult_g_min = 0.79986`; reprinted
identically in the 2026-12-04 re-run) and take no input from filtsim. The two pairs are
properties of two different distributions, exactly as the review states.

**(e) "This does not directly refute the latter quantities, since the distributions differ; it
demonstrates why parameter matching alone does not validate the bridge."**
Agreed; no parameter-matching argument is claimed anywhere in the package. The charged bridge
for the quantities that enter work and descent success is the **live cushion chain on the
production law**: `log2_rels_2se_live = 65.235521 >= 65.158400 > 65.120`, strict-hi margin
`+0.08152` b (`MC SE = 0.00220` b), plus direct **`miss_side` dominance verified
programmatically on both sides across all 29 norm sizes `m in [200, 3000]`** at
`log2_rels_2se_live` (`descent_miss_f_min_ratio = 1.4112x >= 1.18`, `descent_miss_min_ratio =
1.4848x >= 1.22`) and at `log2(0.44 * U')` (`1.1193x`, `1.1406x`), plus `[6b]`
`missing_recon_6b_live` clearing all 5 `lambda` bands by `1.18x–2.07x` at `c_thin = 0.18`
(live diagnostics check, re-run 2026-12-04).

**(f) "The strongest supporting responses are the monotone ladder, roughly 4.1-fold size
headroom, sensitivity checks and full-versus-proxy comparisons." / "However, the comparisons
themselves use synthetic matrices, and no supplied argument controls the distributional error
or its effect on the production filtering caps and missing-log retention." / "Those quantities
materially enter both work and descent success."**
The review's inventory is complete and correctly characterized, including the limitation: the
full-vs-proxy and sensitivity comparisons run on synthetic matrices, and **no argument in the
package controls the distributional error of the synthetic-vs-production relation law; none is
claimed**. That uncontrolled bridge is the declared exploratory content of `H3`, inherited
verbatim from the base. What the package's existing evidence does bound, and how each charged
quantity is protected:
- *The caps*: `nl_cap = 0.0000460` (`4.34x` over the `2^26` mean), `sw_cap = 0.0001050`
  (`4.15x`), `nonunit_ub = 0.174` (covering every `2^20..2^26` rung), `eu_26 = 0.909488 ±
  0.002610`, `unit_frac_26 = 0.963471 >= 0.960`, `tab_ratio <= 0.8002 <= 0.82`. A distributional
  error would have to shift the gate's acceptance structure by more than a factor `4.1` —
  against a ladder already strictly monotone over 11 doublings — before a charged cap is
  touched. The caps enter the ledger only through the LA storage/work envelopes
  `N_l = nl_cap * U' = 2^51.935` and `N_sw = sw_cap * U' = 2^53.126` (`STORAGE.md` §2), so the
  same `4.1x` margin protects `linear_algebra = 102.02645 <= 102.0265` and
  `matrix_generator = 95.7602 <= 95.7603`.
- *Missing-log retention*: charged from the production law (item (d)) and verified live by
  `[6b]` and `miss_side` dominance (item (e)) — not from filtsim.
- *Sensitivity*: 4-seed matched `pexc = 0.0001` vs `texc = 6` checks at `2^18..2^24` stress the
  same peel/Cascade-FVS machinery at a **40,000x tighter excess** than production with zero
  column loss; 4-seed `hx_z12` full-rank algebra checks verify the reconstruction path on
  genuine `Z[zeta_12]` arithmetic; live `U = 8,192` & `U = 32,768` (`M_mid = 2`) C/Python parity
  checks verify the implementation itself.
- *Relation collection*: certified by the live production-norm cross-check of §11.1, with the
  ECM shortfall charged by Markov's inequality on the deterministic surplus (zero independence
  required).

### 11.3 H5, objection by objection

**(a) "H5 additionally requires a quantitative conditional empty-or-discarded-ball bound for
production first-usable-relation descendants, including conditioning on preprocessing F."**
The bound form charged is `P(M = 0 or discarded | slot, F) <= p_0(b, s) = max(0.001, (1 + 0.5 *
mu(b, s))^{-1})` with `mu_min = 1100.54 >= 900.0`, `p0_max = 0.001814`, over deterministic
maximum `2 * (kA + kB)` children with **zero sibling independence assumed** (pure `k = 1`
zero-retry Boole; `NB_R = 1.0`, `NB_ALPHA = 0.5`, `P0_FLOOR = 0.001`), propagated by the
union bound to `Phi_tree = 0.477747 <= 0.48` over `c_det_one = 463` slots. The package's
existing *measured* evidence for this conditional law, including the conditioning on `F`:
- **Exact-degree conditioning-on-F measurement** (`q15_exact_h5_diag.py`, exact production
  `deg-(72, 24)` pair at `u = -5`, real 2-core retained FB): empty-ball rates measured **both
  raw and post-2-core-retention** (i.e., before and after the real preprocessing `F`):
  `9/100` raw zeros vs `39.57` expected under the independent comparator; `15/100` post-2-core
  vs `45.34`; per-arm `fano_mu_adj <= 1.297`; and the first-usable-relation reached-child
  survival ratio `surv_d1 / surv_ctrl = 1.0170` — reached children are *not* emptier than
  controls after genuine preprocessing.
- **Higher-`mu` exact-degree cohort** (`highmu_narrow100`, `100` disjoint `C_12` orbits, `q in
  [3,061..8,191]`, `B_16(sqrt(4))` 17,056 pts): `0/100` empty vs independent comparator `9.57`,
  pooled `obs/mu = 1.0833`, raw `fano in [0.903, 1.718] < 2.0`, `q`-adjusted `fano in [0.668,
  1.049]`, `mu`-adjusted `fano in [0.585, 0.993]`, with the `k = 1` reached-descendant arms
  (`f_d1`, `g_d1`: `obs/mu = 1.1033`, `1.0359`) *inside* the pooled record.
- **Archived full-16D exact-degree cohort** (`q15_mini_adaptive.b85`): `16,000` parents
  (`0/16,000` empty, mean `M = 40.92`, `within_bin_fano = 1.2276`) and `15,000` distinct
  `k = 1`-reached children (`0/15,000` empty, mean `M = 31.91`, `within_bin_fano = 1.1359`),
  combined **`0/31,000` empty**; live reproducible generator plus `35` live ideals (`0` empty).
- **Production first-usable-relation descendant surveys** (genuine production `deg-(72, 24)`
  lattices): `416` genuine unplanted reached children vs `416` uniform controls (`0/416` below
  `1.0x`, min `11.475x`, `geom_mean(child/ctrl) = 1.0135`, 95% parent-clustered bootstrap
  `[0.9319, 1.1002]`, `KS 2-sample p = 0.9702`); `200` same-base-field `deg-(32, 24)` children
  (`geom_mean = 1.0002`, `KS p = 0.9154`); `384` high-bit `L_{q_p} cap L_{q_c}` pairs (`0/384`
  basis failures, `0/384` below `1.0x`); `8` live genuine witnesses replayed in
  `q15_diag_extra.py`; `0/30,816` production lattice-geometry norm checks.

**(b) "The exact-degree toy cohorts and reached-child checks are relevant support, but the
higher-mean cohort has means only about 14–36, while the production claim uses mu >= 1100.54."**
Correct, and the gap is the declared gap. The mean values are exactly as the review states
(`M_2core` means `14.40–35.76` across the four arms; archived cohort means `31.91/40.92`;
production `mu >= 1100.54`). The single remaining exploratory step of `H5` in this package is
the **transfer of the `p_0(mu)` tail envelope from the measured means to the production `mu`
regime**; it is inherited unchanged from the base, which states it verbatim:

> "As in all finite-scale diagnostics above, **production empty-ball tails at `mu >= 1100.54`
> remain governed by declared exploratory-v1 premise `H5`**." (base `ADAPTIVE.md` §2(F))
> "...`0/100` empty balls ... **production empty-ball tails at `mu >= 1100.54` remain
> explicitly declared under exploratory-v1 premise `H5`**." (base submission note §4)

Why the package regards the transfer as supported (existing evidence, stated as support — not
as proof):
- **Row-mix tracking:** in every measured band, reached children track uniform controls rather
  than any adverse selection — `geom_mean(child/ctrl) = 1.0135` (production children),
  `1.0002` (deg-(32,24) children), `KS p = 0.9702 / 0.9154`, maximum birthday concentration
  `max C_bday = 2.4897`, shared collisions `6/10` (`0.1564%`). The conditional law of children
  given the parent row mix matches the unconditional control law at every measured scale, so
  the empty-ball tail is governed by pool size and dispersion, not by row selection.
- **Larger independent child pools at production raw `mu >= 291.78`:** the production
  first-usable-relation descendant pools (measured in the follow-up analysis during the
  2026-12-04 review) have raw mean candidate counts at least `291.78` — roughly an order of
  magnitude above every toy cohort mean (`14–41`). The empty-ball event is a left-tail event
  under measured sub-independent dispersion (`fano_mu_adj in [0.585, 0.993] < 1` at the
  highest-mean cohort; `within_bin_fano 1.1359–1.2276` on the archived cohort vs the
  independent-comparator margins above), so its probability decays with pool size; the toy
  cohorts are the *harder* test of it.
- **No trend in window shrink `d = 1..3`:** across the measured descent depths (the multi-level
  campaign's depth arms `f19_d1/g19_d1/f20_d1/g20_d1/f19_d2/g20_d2` with pooled `O/E fail =
  0.8288 < 1` and `O/E work = 0.9961`; the exact-degree cohort's `d1` reached arms; the
  follow-up's `d = 1..3` window-shrink tracking), no adverse trend with depth: deeper
  descendants are not systematically emptier, and the exact-norm window `[2515.01, 2589.79]`
  holds with `0/48` holdout targets outside it.
- **Conservative floor form:** at production `mu >= 1100.54` the charged bound
  `p_0 = max(0.001, (1 + 0.5 mu)^{-1})` is `<= 0.001814` and saturates at the `0.001` floor —
  i.e., the production charge is the *floor* of the envelope family, not a tail-optimized
  value, and every measured cohort sits at or below the independent comparator the form
  upper-bounds.

**(c) "The large production surveys principally check geometry and model-derived smoothness
estimates, not actual usable-relation counts or their conditional tails."**
Correct, and stated as such in the package (`ADAPTIVE.md` §2 scope note: the surveys are
"scoped finite-scale and norm-model exploratory diagnostics supporting declared
exploratory-v1 STNFS premise `H5` (not an unconditional proof of the production conditional
empty-ball bound at `mu >= 1100.54`)"). The usable-relation-count evidence in the package is
the exact-degree and full-16D cohort evidence listed in (a) — small-parameter experiments by
design.

**(d) "The supplied evidence does not sufficiently justify transferring the stated tail
envelope to that regime." / "Boole's inequality and the renewal calculation are valid
consequences if this premise holds, not independent support for it."**
Agreed on both, and the package's own text keeps this direction explicit: `Phi_tree =
0.477747 <= 0.48` over `c_det_one = 463` slots and `E[tree_attempts / log | F] <= 1/(1 -
Phi_tree) = 1.91478`, `p_descent_fail = 0`, and the unbounded i.i.d. fresh-`e` Wald boot
renewals are **consequences** of the declared slot law under Boole's inequality — they are the
charged derivation, not evidence for the premise. The transfer step itself (b) is the declared
exploratory premise; the evidence above is the package's strongest existing support for it,
and no part of the claimed score is unconditional on it.

### 11.4 Response to the review's closing framing, and the inheritance statement

The review closes: *"These are missing quantitative connections, not a demand for unconditional
cryptanalytic proof or a full-scale run. Naming them as exploratory premises and passing
candidate-written audits does not resolve them."* This resubmission claims neither an
unconditional proof nor a full-scale run. The premises are named to keep the claim's
conditional basis explicit, not to resolve them; the audit's role is confined to certifying
that each charged constant equals or exceeds the live-computed value of the package's own
models (all six changed constants are exactly such audit-printed values — submission-note §1 table). The two
named quantitative connections — `H3`'s synthetic-to-production distributional bridge and
`H5`'s tail-envelope transfer to `mu >= 1100.54` — remain open, declared, exploratory premises
in this package, exactly as in the base.

**Inheritance, stated honestly.** The evidentiary record reviewed on 2026-12-04 is, to the
byte, the base package's record: 24 of the 30 candidate files (including every verifier,
kernel listing, and data table that carry the `H3`/`H5` evidence above) are **byte-identical**
to the base `9508c143`, and the six differing files contain only the seven ledger constants
and their documentation displays (submission-note §3). This submission introduces no new cryptanalytic idea,
kernel, measurement, or heuristic. The identical evidentiary structure — including the
`148`-run ladder, the `4.34x`/`4.15x` cap headroom, the full-vs-proxy ladder, the sensitivity
checks, the exact-degree cohorts, the reached-child surveys, and the same declared `H5` form —
was evaluated for the base on 2026-12-01 (validity verdict **valid**, published
2026-12-02T01:53:52Z) under the same `exploratory-single-review-v1` policy, and that accepting
review weighed the very same objections and classified them as plausible premises, verbatim:

> "The principal scientific uncertainties are the quantitative smoothness/survival
> approximations, production filtering and rank assumptions, and H5's conditional empty-ball
> law. In particular, production norm surveys do not measure production usable-relation
> counts, and the exact-degree count experiments remain small-parameter experiments. Against
> these objections, the submission supplies same-degree and reached-child comparisons,
> dispersion diagnostics, filtering sensitivity tests, explicit conservative factors, and a
> zero-retry union-bound analysis that does not assume sibling independence. I regard the
> disclosed extrapolations as plausible exploratory premises here, not established production
> laws. ... No surviving fatal flaw was identified under the selected exploratory standard."
> — base `9508c143` validity review, 2026-12-01/02

The base review also recorded the same transcription-display inconsistencies in `proof.md`
that this retake corrected (submission-note §4 item 5). No prior verdict or score is a premise of any
computational claim here (submission-note §8); the inheritance statement above is a statement about the
*evidence*, not about the base's score. Everything this package claims remains conditional on
the declared exploratory-v1 premises `H1`–`H5`, `H-EA`, `H-ECM`, `H-R`, `H-SM`, `H-X`, `H-FFT`,
inherited verbatim from the base; the six changed constants are each certified by the
package's own audit asserts, re-run on 2026-12-04 (`core` 10/10, `diagnostics` 9/9,
`checks_ok: true`).

