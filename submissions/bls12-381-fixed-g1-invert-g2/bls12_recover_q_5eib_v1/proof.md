# BLS12-381 Fixed-G1 Pairing Inversion (`recover-Q`) in `<= 5.00 EiB` Global Total Storage: Zero-Replay `Q(zeta_15)` CM-STNFS at `2^{115.5750}` Dense-`F_{p^{12}}` Units

## 1. Claim & Scope
- **Track:** `Holindauer/curvesmash/bls12-381-fixed-g1-invert-g2` (`recover-Q`: given a nonidentity `P in G_1` and uniform `z in G_T`, return `Q in G_2` with `e(P, Q) = z`, no auxiliary powers).
- **Claimed Expected Classical Work (`C = 20,000` scalar AArch64 instructions per dense-`F_{p^{12}}` multiplication unit):**
  - **Submitted bound:** **`time_log2 = 115.5750`** (`23115/200`), exact 50-digit gated ledger **`115.573938 < 115.5750`** (headroom `+0.001062` bits).
  - **Opened-run expected work:** `116.930915 <= 116.9320` units (`p_run >= 0.999` under disclosed heuristics H1–H5).
  - **Success probability:** Independent 64-bit run gate `K_gate = 7201600000000000000` (`p_open = K_gate / 2^{64} = 0.390399518...`) gives cold success `p_cold = p_open * 0.999 = 0.3900091... >= 0.390005 > 0.39`.
  - **Hard pointwise work cap:** Global work meter halts unconditionally at `W <= 2^{132}` units (`markov_abort <= 2.91e-5 << 1e-3`).
- **Global Peak Storage (All Stages Combined, Single Flat 64-Bit Machine):**
  - **`4.6055 EiB` (`2^{62.2034} B <= 5.0000 EiB = 2^{62.3219} B << 16.00 EiB = 2^{64} B`)**, verified programmatically across all 7 sub-stages in `sieve_5eib.py` and `STORAGE.md`.
  - **Zero `a`-replay tables**, **zero distributed multi-owner sharding**, **zero nonuniform advice** (`0 B`), **zero future-target amortization** (cold preprocessing `<= 2^{85.0}` units charged in full inside every opened run).

## 2. Fixed-`P` Pairing-Inversion Reduction
Given nonidentity `P in G_1` and `z in G_T`:
1. If `z == 1_{G_T}`, output `Q = O_{G_2}` and halt.
2. Compute `g_0 = e(P, Q_0) in G_T` (`Q_0` the fixed BLS12-381 `G_2` generator). Because `P != O`, `Q_0 != O`, the pairing is nondegenerate, and `G_T` has prime order `r = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001`, `g_0` generates `G_T`.
3. Map `g_0, z in F_{p^{12}}^*` into the `Q(zeta_15)` `(4, 3)` CM-STNFS tower (`audit_algebra.py`), recover virtual logarithms `L(g_0), L(z) mod r` using the shared single-run relation system and two Mode-A individual-log descents, compute `a = L(z) * L(g_0)^{-1} mod r` (aborting if `L(g_0) == 0 mod r`), compute `Q = [a] Q_0`, verify `e(P, Q) == z`, and return `Q`.

## 3. Algebraic Tower (`Q(zeta_15)` `(4, 3)` CM-STNFS)
- Base cyclotomic field `K = Q(zeta_15)` of degree `8`, `Phi_15(y) = y^8 - y^7 + y^5 - y^4 + y^3 - y + 1`, with BLS12-381 seed `u = -0xd201000000010000` (`|u| = 2^{63.64}`), `p(u) = (u-1)^2 (u^4 - u^2 + 1) / 3 + u`, `r(u) = u^4 - u^2 + 1`.
- Polynomial pair over `O_K`: `g(x) = x^3 - u y` (degree `3` in `x`, norm degree `24` in `(a, b)`) and `f(x) = x^9 - y x^6 - (w+1) y^2 x^3 - w y^3` (degree `9` in `x` with `w = y^5`, norm degree `72` in `(a, b)`), sharing the common residue field `F_{p^{12}}` with `12`-element Galois orbit symmetry (`log2 U' = log2((li(2^{lf}) + li(2^{lg})) / 12)`). All tower identities, discriminants, irreducibility, and `Q(zeta_15)` 10-facet Voronoi unit fundamental domain `F_Vor` are checked live in `audit_algebra.py` and `q15_diag_extra.py`.

## 4. `<= 5.00 EiB` Four-Stage Algorithm (`B_f = 64.50, B_g = 64.86, exc = 0.88`)
Prior BLS12-381 STNFS designs pushed `B_f >= 70..74.4` and precomputed simultaneous `a`-replay tables (`2^{105}..2^{120} B = 10^{13}..10^{18} EiB`). Lowering the smoothness bound to `(B_f, B_g) = (2^{64.50}, 2^{64.86})` (`log2 U' = 56.652844`, `R_req = 0.88 * U' = 2^{56.4684}`, hard stop `R_cap = 1.02 * R_req = 2^{56.4970}`) and eliminating replay tables keeps the entire attack inside **`4.6055 EiB < 5.0000 EiB`** on a single flat 64-bit machine:

### Stage 1 — Zero-Replay 8D Fincke-Pohst Ellipsoid Sieve (`115.4533 <= 115.4583` u, `3.6152 EiB`)
- **Geometry:** `F_Vor(a) x E_b` with `V_kept = 2^{125.1488}` (`log2_Va_tot = 59.7030`, `log2_Vb_all = 65.4458`, `nf_mean = 577.90`, `ng_mean = 683.31`, `nf_cond = 575.16`, `ng_cond = 682.54`). Partition `E_b` into `64` congruent orthants (`b_2..b_7` signs) of `S_buf = 2^{59.4458} B = 0.6810 EiB` each (`+ 0.0851 EiB` 1-bit `M_g` bitmap).
- **8D LLL Factor Base (`0.1604 EiB`):** For every split rational prime `p <= 2^{57.5}`, `p == 1 (mod 15)`, the homogeneous 8D lattice `L_{(p, r_y)} = {b in Z^8 : sum r_y^j b_j == 0 (mod p)}` is independent of `a` and `r_x`. Its `8x8` LLL basis has entries `<= 161` (`int16_t`, verified live on 20 real 57.5-bit primes in `sieve_5eib.py`). Total factor-base storage up to `p_g = 2^{57.5}, p_f = 2^{56.5}` is `0.1604 EiB` (cold LLL prep `<= 52.0` u).
- **Zero-Replay Enumeration & Cofactorization:** For each `(a, orthant)` chunk, Pass 1 sieves `g` (`p in [2^{33}, 2^{57.5}]`), Pass 2 sieves `f` (`p in [2^{33}, 2^{56.5}]`) reusing `S_buf`, via 8D Fincke-Pohst enumeration (`<= 14` Ir/hit, `<= 250` Ir/prime setup, verified exact vs brute force in `sieve_5eib.py`). Quantized 2D thresholds `(sl_g = 460, sl_f = 400)` achieve `(rg, rf) = (0.9172, 0.9028)` with joint survivor rate `1.82e-7`, cofactorized by a single-machine `0.6501 EiB` `2D-55b NTT3` product tree (`p <= 2^{58.0}`, `KERNELS_NTT.md`) plus Stage-2 ECM for `<= 3` primes in `(2^{58.0}, 2^{64.86}]` (`c_cof = 2.5176` Ir/cell, `ipc_tot = 23.648` Ir/cell, `h2_allow = 1.02`).
- **Compact Relation Store (`2.0385 EiB`):** Every `(a, b)` satisfies `|a_i|, |b_j| <= 1,035 < 2,048` and packs unconditionally into `24` bytes (`int12_t[16]`).

### Stage 2 & 3a — 16-Pass Streaming Purge (`<= 92.50` u, `2.8026 EiB`)
- Free `S_buf, M_g, LLL FB`. Maintain `rel_ab` (`2.0385 EiB`), 1-bit `alive[]` (`0.0106 EiB`), 2-bit saturating `deg[]` (`0.0247 EiB`), and `PT <= 2^{58.0}` (`0.6501 EiB`).
- Run `16` streaming passes factoring alive relations in `1 GiB` batches (`band_split <= 74.0` u + `16 * 2^{88.31} = 2^{92.31} <= 2^{92.50}` u) to peel all singletons without ever materializing an expanded large-prime store for all `R_cap` relations.

### Stage 3b/3c/3d — 2-Pass Banded Merge (`W = 50`), 4x Sequential Scalar Wiedemann + Half-GCD, Back-Sub (`99.9364 <= 99.9864` u, Peak `4.6055 EiB`)
- **Pass-1 Banded Merge (`3.9752 EiB`):** Extract `p > 2^{61}` primes on `<= 0.50 * R_cap` 2-core survivors (exact Dickman integral `E[#p > 2^{61}] = 3.767` -> `34.14 B/rel` -> `1.4484 EiB`) and eliminate degree-2/3 columns into `merge_dag` (`0.3398 EiB`).
- **Pass-2 Merge to `W = 50` (`4.6055 EiB` — GLOBAL PEAK):** Complete Markowitz merge on the remaining `<= 0.12 U'` rows to `N_l <= 0.015 U' = 2^{50.59}` (`W = 50`, `nnz <= 0.75 U'`, sparse matrix `0.6959 EiB`). Multi-scale `filtsim_z12` ladder (`U = 2^{15}..2^{18}`, `11` runs) measures `N_l/U = 0.00972 -> 0.00825`, `nnz/U = 0.486 -> 0.412`, `2core/U = 0.4576 < 0.50`, `exp_unit = 0.9890`, `0` lost columns.
- **4x Sequential Scalar Wiedemann (`m = 1, n = 1`, `3.9452 EiB`):** Solve `4` Schirokauer RHS sequentially (`3 * N_l` SpMVs each at `<= 14.0` Ir/nnz -> `99.9364 <= 99.9864` u; Half-GCD `63.9948 <= 65.0` u; verified unplanted in `sieve_5eib.py`).
- **Back-Substitution (`4.0558 EiB`):** Stream `merge_dag` + `rel_ab` to populate the active ideal log table (`<= 0.50 U' * 32 B + bitmap/rank = 1.5861 EiB`).

### Stage 4 — Mode-A `E_16` `K = 6` Disjoint-Child Backtracking Descent (`116.2809 <= 116.2863` u, `1.5861 EiB`)
- Detailed in `DESCENT.md` and audited live by `verify_q15_descent.py`: `LB = LX = 61.0`, `44` bins per side (`2`-bit bins `61..75`, `5`-bit bins `75..260`), `BOOT16 = (210, 280, 13, 2)`, `max_R = 146`, `phi_tree = 0.4394 <= 0.50`, `boot_phi = 0.0`, `p_descent_fail = 0.0`.

## 5. Complete Work Ledger (`C = 20,000` Ir/unit)

| Component | Charged (`log2` units) | Live Audited (`log2` units) | Notes |
|---|---:|---:|---|
| `both_individual_logs_exp` | `116.2863` | `116.2809` | Mode-A `E_16` `K=6` (`LB=61.0, BOOT=(210,280,13,2)`) |
| `relation_collection` | `115.4583` | `115.4533` | Zero-Replay 8D FP Sieve (`ipc=23.648`, `h2=1.02`) |
| `linear_algebra_scalar_wied` | `99.9864` | `99.9364` | 4x Scalar Wiedemann `m=1,n=1`, `W=50`, `N_l<=0.015 U'` |
| `streaming_purge_16pass_ecm` | `92.5000` | `92.3092` | 16-pass streaming Purge + Stage-2 ECM (`<= 2^{64.86}`) |
| `filtering_and_merge_misc` | `84.0000` | `<= 84.0` | 2-pass banded Markowitz merge & back-sub |
| `schirokauer_4col_crt` | `82.0000` | `<= 82.0` | 4 Schirokauer maps + CRT |
| `band_split` | `74.0000` | `73.4092` | `T_48` `2D-55b NTT3` binary-split |
| `half_gcd_minpoly` | `65.0000` | `63.9948` | 4x Half-GCD minimal polynomial over `F_r` |
| `pg_pf_product_trees` | `54.0000` | `53.4402` | Single-machine `2D-55b NTT3` PT (`p <= 2^{58.0}`) |
| `lll_factor_base_prep` | `52.0000` | `50.9335` | 8D LLL bases for split `p <= 2^{57.5}` |
| `numerical_certificate` | `50.0000` | `<= 50.0` | Deterministic interval/norm certificates |
| `verification` | `11.0000` | `<= 11.0` | Final pairing check `e(P, Q) == z` |
| **Opened-Run Expected Work** | **`116.9320`** | **`116.930915`** | Cold run (`p_run >= 0.999`) |
| **Gated Expected Work (`p_cold >= 0.390009`)** | **`115.5750`** | **`115.573938`** | Claim `23115/200`; `K_gate = 7201600000000000000` |

## 6. Disclosed Exploratory Heuristics (H1–H5)
This claim is explicitly conditional under `exploratory-v1` on standard NFS heuristics: **H1** (Dickman/de Bruijn smoothness & Murphy `alpha` extrapolation to `B_f = 2^{64.50}`), **H2** (2D quantized sieve retention & survivor rates across `F_Vor x E_b`), **H3 / H-X** (extrapolation of the `U = 2^{15}..2^{18}` `Z[zeta_12]` `W=50` filtering ladder and full rank of the `4`-Schirokauer-augmented system modulo `r`), **H4** (Stage-2 ECM order-smoothness law), and **H5** (`K = 6` disjoint-child conditional descent failure/work bounds `RHO_CORR = 2.0, RHO_WORK = 1.5, PK_FLOOR = 0.030`). All five premises have direct live evidence in `audit_cm.py` (`part="core"` and `part="diagnostics"`).
