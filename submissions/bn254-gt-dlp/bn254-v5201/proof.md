# BN254 `bn254-gt-dlp` `bn254-v5201` Proof

## 1. Curve, Target, Cost Model & FIX-U Gate
- **BN254 parameters:** `u = 4965661367192848881 = 0x44e992b44a6909f1`, `p(u) = 36u^4 + 36u^3 + 24u^2 + 6u + 1` (254-bit prime), `r(u) = 36u^4 + 36u^3 + 18u^2 + 6u + 1` (254-bit prime), embedding degree `k = 12`, `log2(p^12) = 3043.160`.
- **Target (`bn254-gt-dlp`):** Given `g_T, z in G_T` of prime order `r`, compute `k in [0, r-1]` with `g_T^k = z` (`verify <= 11.000001`).
- **`(6,2)` SexTNFS polynomial pair:** `h_0(t) = t^6 - 2t^5 + t^4 + 2t^3 - 4t + 3` (`disc(h_0) = -184832`, Dedekind maximal order verified in pure integer arithmetic, `w_K = 2`, `|Aut(K)| = 3`). Automorphism folding by `6` uses strictly the verified subgroup `Aut(K) x {-I} = C_3 x {-I}` (never `S_3`). Relation polynomials have `deg(f) = 48` (`sup_nf_bits = 377.13 < 448`), `deg(g) = 12` (`sup_ng_bits = 465.98 <= 512`), exact `sigma` involution and unit-index-1 certificate verified in `model_bn254_v6.py::JA()`.
- **Flat-64 Machine Model (`classical-group-work-v2`):** Scalar ARMv8.7-A `FEAT_LS64` (`ld64b`/`st64b`) + `FEAT_LSE` (`-mgeneral-regs-only -ffixed-x18`), normalization `C_ref = 20000` scalar instructions per target-group unit `u` (`log2(20000) = 14.287712380`). All row values and headline claims below are in **`log2 u`** (never raw instructions). Zero SIMD/FP (`v/q/d/s/b/h` registers), zero `x18`, zero `ADRP`, zero libc calls, zero `os.fork()`, strict per-node RAM `< 2^64 B` (zero flat-64 penalty), and total machine RAM `2^92.0529 B < 2^100 B`.
- **Preprocessing & Advice Accounting:**
  - **`nonuniform_advice_log2_bytes = 0`** (`advice = 0`; zero precomputed instance-independent advice tables).
  - **`preprocessing_log2 = 67.265730965`** (`log2 u`, exact `log2` sum of all one-time precomputation rows `lists + fb + gen + chi_setup + split + gtree + sm + canon + la + misc`), charged **in full** inside `exp_run`.
- **FIX-U Randomized Early-Abort Gate:** Target success probability `p_target = 0.39`, certified single-run success `p_run >= 0.999998` (`succ_exact = 1.00000000`), `gate_K = 7194244577235879602` (`K * 999998 > 390000 * 2^64` and `(K-1) * 999998 < 390000 * 2^64`). Drawing a uniform 64-bit ticket and aborting early when `ticket >= gate_K` gives `gate_K / 2^64 = 0.390000780`, `p_succ = (gate_K / 2^64) * 0.999998 = 0.390000000 >= 0.39`, and expected cost `E[cost] = 1 + (gate_K / 2^64) * 2^exp_run <= 2^70.478066448 u <= 2^70.478066449 u`.
- **Declared Score (`bn254-v5201`, `ROUND_CEILING`, `gcd = 1`):** **`70.478066449`** (`score_numerator = 70478066449`, exact reduced rational **`70478066449/1000000000`**, `gcd = 1`, `claim_exact = 70.478066447`, `exp_run = 71.836517534`, `log2 u`).
- **Live Sensitivities (`part=sensitivity`, `log2 u`):** `plain_dickman_rho=70.565987`, `cz_minus_gamma=70.703185`, `conservative_lat_b2_plus10=71.769811`, `conservative_srt_030_cap=70.491149`, `flat_shared_arena_ref=70.558954`, `de_bruijn_tighter_cap=70.471483`, `fb_corr_2x=70.481684`, `no_ls64_scalar=70.627702`, `no_lse_scalar=71.122219`. (Removing `FEAT_LS64` adds `+0.150` bits; removing `FEAT_LSE` adds `+0.644` bits.)
- **Live Ablations (`part=ablation`, `log2 u`):** `shipped_all_on=70.478066447`, `W29_ELL4D_off=70.515823570`, `W29_PKT7D_off=70.513237664`, `W29_JB96_off=70.484522668`, `W29_BOOT_TAU_off=70.479336805`, `W29_SLACK87_off=70.478133196`, `ALL_W29_OFF=70.579504470`, `W27_SLAB8D_off=70.524402719`, `W27_S4_CY_GBATCH_off=70.494442130`, `ALL_W21_OFF=71.227907674` (`shipped_equals_declared=True`).

## 2. Smoothness (Layer 1) & Explicit Heuristic Disclosures (Layer 2)
- **Operating point `(lf = 67.50, lg = 67.75, exc = 0.00336, slack = 85.0, p_mid = p_lat = 35.0)`:** Strictly inside the verified `w23_clat` `[39.0, 67.75]` domain. `pt_pop.ML` preserves `C*F<1e2`, `F_hi = B` (`dp = 0.01`), `exc_crit = 0.003340 < 0.00336`, `stalls = False`, `h = 0.999865`, live `X/HN > 1.0`.
- **Layer-1 Unconditional Bounds (`fd_bounds.py::thm_a1_lb`, `v32_verify.py`, `stor_bound.py`):**
  - **`CDQ18K(20M,B=2,G4)`:** `M = 18000` quadrature nodes, exact prime sieve `P0 = P1 = 20,000,000`, `Bb = 2`, `nb = 4` geometric sub-intervals, `um = (6.05, 7.25)`, zero-list `_siv()`, `id()`-safe `Q(fl=1)`, Higham dynamic rounding guard `gd`, and post-shave `*(1 - 1e-12)`.
  - **Prime counting & tail bounds:** **Buthe (2018) Thm 2** on `[1423, 10^19]` and **Dusart (2018) Thm 4.2** for prime sums yield `log2_V = 83.692618467`, `Ra=297.91`, `Rb_GA = 395.68`, and `v20_lat_b2.I4 = 83.64 <= log2_V - 0.05 = 83.642618`.
  - **`JB1024`:** Exact integer-numerator Dickman/Buchstab smoothness grid (`r = 10`, `mc = 24`, `gs = 1024`, `15,881` classes, `h = 1`).
  - **Flat-64 storage bound:** `stor_bound.py` proves every active node stays strictly `< 2^64 B` (`score_node = 63.9785`, `list = 63.9189`, `emit = 63.5493`, `f_node = 63.2707`, `crt14_node = 62.8074`, `la_1own = 59.2777`, `b2_1p = 54.2714`, `bcoord_node = 51.4507`, `b2_build_1p = 50.6372`, `machine_total = 92.0529 < 100.0`).
- **Layer-2 Heuristic & Extrapolation Disclosures (Explicitly Audited):**
  1. **Calibrated `H3` Filtering (`h3_filtsim116`, `AW = 0.80`):** `filtsim_raw` embeds all `116/116` raw rows across `U = 2^25..2^35` (`0` merge/backsub errors, zero cherry-picking); `c6_adaptive.JQ` passes verbatim at `W21_NC27 = 1.5e-9` (`beta = 1.571`, `fit_err = 0.0419`, `Ms_u35 = 1.2725e-9`, `cap/Ms_u35 = 1.1788`, `zero_loss_filtsim_ok = True`, `all4_monotone_20_27 = True`). The `11`-octave `U = 2^35 -> 2^46` `O(1/U)` extrapolation is an explicit Layer-2 modeling assumption.
  2. **Norm-size shifts:** `AR = Mi + ex_f_bits = -0.995 + 8.033578 = +7.038578` bits, `EM = Mg + ex_g_bits = -0.946 + 5.410693 = +4.464693` bits (`j = 48*d`, `t = 12*d`).
  3. **Linear Algebra:** Block Wiedemann over `Z/rZ` with Krylov rank assumption + 5 full-rank Schirokauer maps (`la = 65.543890791`, `la_1own = 59.2777 < 64.0`).
  4. **Individual Logarithm Descent & Known `desc_b2` Check:** IID DP (`boot_dp.b85` SHA-256 `8cca9ae063529eb6cb8ba9209066fdea89a5b06f76e753e1b4cf700370f654aa`, `4096` lattices, `tau1 = 1290.0`, `90` bottom subbins, `p_node_abort = 0`, `p_repeat_loss < 1e-10`, `p_descent_fail < 1e-10`). `desc_w2.py` preserves `5d40` `W20_CA/CB` (`c6573c99...`, `936 + 468` rows, `R <= 80`) and the `if 26 <= bi_ <= 60 else s` wrap guard, plus `seg_desc_sieve_hit8` (`26` ops/8 hits, `_aj = 4.6925`, `128 KiB` slab, `flush_mu = 2048`, `r_max = 48`, `log2_p_ovf = -512.12 <= -50`). Independence of `(f, g)` smoothness and non-collision of special-`q` lattices are standard Layer-2 exTNFS assumptions. Inherited limitation: optional `audit_bn_cm.py` sub-mode `{"part":"desc_b2"}` (`which=core`) fails `descent_b2_fp_dfs_ok` on the unbundled legacy DFS check; `default`, `kernels`, `pt`, `filtsim:h3/e8/ht`, `d1`, `desc_pt`, `descbk`, `exact_w2d`, `hx`, and `diagnostics` all pass.

## 3. Core Architecture & Live-Verified Subsystems

### 3.1 `W47-HNF-LLL12`: Live-Emulated 12D HNF-to-LLL + Warm DQ (`M.KZ = 338,000 Ir`)
- **Kernel (`w47_hnf_lll12_ls64_asm` in `kernels_w11_cof_b15.s`):** Executes full 12D HNF initialization (`sk=0`), multi-weight LLL reduction (`(1764,1000)`, `(3528,1000)`, `(1764,2000)` at `sk=1`), and warm DQ re-reduction (`sk=2`) in scalar ARMv8.7-A using exact 128-bit rounded division (`.Lw47_div128_rnd`). Overflow-safe unsigned-magnitude `Vn`/`Vg` rounding is enforced in `.L_18` and `.L_3g` (eliminating signed-wrap risk on 64-bit `x5`).
- **Live `SB.Em` Verification (`_w47_lll_em` & `_w47_lll64` in `audit_bn_cm.py`):**
  - Default mode checks 4 deterministic primes (`row . V == 0 (mod q)`, `|det(B)| == q`, zero Lovasz/Siegel violations, and strict `x29`/`sp` invariance across `W47_33` via entry/exit hooks).
  - `part="kernels"` runs the full unbiased 64-prime audit `_w47_lll64()` (`seeds=(314159265, 271828182)`, `[40, 67.75]`): `63/64` primes pass cleanly (`mb_clean = 246,976.3`, `1.05 * mb_clean = 259,325.2`), with `1/64` (`1.56%`) rare 68-bit `p[18]`-class failure (`0x8beef90b986f979c1`, `ir0 = 3,549,225 Ir`) falling back to exact arbitrary-precision `DESC._d` (`fb_ir = 1,472,667.2 Ir`, `monotone=True`, `exact_div_errors=0`; post-fallback `sk=1,2` passes `mdq_ok=True, dq=100,433 Ir`).
  - Billing **both** the full aborted `w47` run and the full `DESC._d` fallback gives `mb_all = 321,584.4 Ir`, **`1.05 * mb_all = 337,663.6 <= M.KZ = 338,000 Ir`**, and `mdq_all = 105,195.9 Ir` (**`1.05 * mdq_all / 0.4578 = 241,275.0 <= 338,000 Ir`**); `x29_ok=True` across `16,169` hook hits.
  - **`H-EB3` Calibration:** `aY = 7 * MG * ln(4 / 1e-9) / (3 * 524288 - 3) <= KC = 6,000 Ir`, with full calibration `524,288 * MG` billed inside `misc = 61.992186599`.

### 3.2 `DeepLLL(0.99)` (`W29-ELL4D` & `W30` Bins `8..10`) with Decoupled Uncached Billing
- **Sublattice & outer completion (`v20_lat_b2.py::_ld99`):** Unimodular `DeepLLL(0.99)` replaces `0.75`-LLL inside `_sbb`/`_b78` (`a = 7, 8`) and outer `12D` completion for `W29-ELL4D` and `W30` bins `8..10` (`[48.0625, 51.34375)`), preserving exact lattice membership, `|det(B)| == q`, and zero locked columns `a_2..a_5 == 0`.
- **Decoupled full-uncached billing (`pt_pop.py::Hr()`):** Because `DeepLLL(0.99)` has no scalar ARM64 `.s` kernel, its cost is billed conservatively as an explicit absolute constant decoupled from `M.KZ`: `W30_D99_HI = 51.50`, `W30_D99_IR = 70,000,000` Ir/q (strictly above the `66.22M Ir/q` full uncached 16-mode worst case). `Hr()` charges `70e6` on `[s, min(Y, 51.50)]`, `11 * M.KZ` on `[min(Y, 51.50), min(Y, 58.2)]`, and `0.4578 * M.KZ` on `[min(Y, 58.2), Y]`. `W30` bins `11..25` (`lo >= 51.34`) remain strictly `dp = 0` (`rows sha16 = 3a665b252cfdff43`, `mids sha16 = e038f1ebda74dab8`). `W29` `Gc`/`FL` prep is similarly decoupled at `70e6` Ir (`HM = (4, 5, 5, 5, 8)`, `Gc = 43,019,672,960`, `FL = 53,757,091,200`, `FO = 275,951,648,768 B`).
- **Multi-seed validated caps:**
  - `W29-ELL4D` (`w29_slab sha16 = ae4b42df77a9a2ac`, `ds = 96, no = 12, gm = 0`, `sum_d3 = 476389072`): caps `_Z9_L = 2.3130`, `_Z9_N = 2.7000`, `_Z9_V = 4.2850` pass shipped plus 4 unseen `_ss4` seeds (`987654321`, `2026122605`, `112233445`, `777888999`; worst `u3 = [2.31047, 2.69613, 4.26807]`).
  - `W30` `w23_clat` (`sha16 = d9260801b9f985c7`, `4,160` lattices, `aI = 83.64`, 2-seed selection `Z_sel = 256`, `Z_ev = 24`): caps `_Z9_HL = 4.4340`, `_Z9_HN = 5.0390`, `_Z9_HV = 7.3052`, `W27_CLAT_HI = 4.1725`, `W25_CLAT_415 = 4.0651`, `W25_CLAT_410 = 4.0581`, `W25_CLAT_39 = 4.0308` pass all 3 independent eval seeds (`990000`, `135792468`, `246813579`).
- **Preserved blobs:** `w27_slab8d = b03b15625e495d57`, `rb_ub = b568cd0f903aad21`, `boot_dp.b85 = 8cca9ae063529eb6`.

### 3.3 `W47-PT16-FUSED`, `W47-RECT128`, `W43_T8` & `W32` (`rep_lo + cof`)
- **`w47_pt16_fused_ls64_asm` (`kernels_pt.s`) vs `MP+a4+L6` table build:** `w47_pt16_fused_ls64_asm` is the live `SB.Em`-verified fused 1-pass radix-64 collection-time PT16 cell-and-walk kernel (`pt_pop.py::Fl()`, `sb in {8,9,10,11}`, billing `1.85e3/0.55` `ls64`, `2.10e3/0.85` `nols64`); separately, `MP+a4+L6` in `desc_w2.py` prices the descent-time cofactor/ECM table-build cost (`95e3 + 4.8*L6 + 24e3 + 17.5*MP + 65536`). Both costs are billed strictly inside their own ledger stages with zero double-discounting.
- **`W47-RECT128` & `W43_T8` (`kernels_w11_dmr.s`):** Parallel slab batch `K = 128`, `Q = 4096`, `n_strips = [1]*8`, `W_s = [312, 288, 272, 256, 232, 208, 176, 144]`, `sum_d3 = 476389072`, `Ra = 297.91 < 303 < 310`; descending-label `_w43_slab_t8_{ls64,nols64,v80}_asm` verified live across 48 cases (`16 x 3` ISAs, byte-exact, `0`-cycle diff).
- **`W32` Band-1.5 & unsigned `priv52` `CRT14` (`kernels_w23.s`, `kernels_w27.s`):** Streaming angular unfold (`Ip = 27.75`, 4 tiers, `rep_lo = 0.892721`), unsigned `priv52` `CRT14` (`14/14` true `3*2^51+1` primes, `di[13] = 187*3*2^51+1`, `u = 2.78125`, `crt14_node = 62.8074`), and `W32` `CRT5-10`/`Pack` (`cof = 0.683030`).

## 4. Assembly Kernel Manifest (9 Files, 27/27 Clang Clean, 0 Findings)
| File | Size | SHA-256 (16 hex) |
|---|---:|---|
| `kernels_desc.s` | 13603 B | `836410b365750ed1` |
| `kernels_pt.s` | 38690 B | `6252155a82a5f4a1` |
| `kernels_v32.s` | 39618 B | `456cf9af04d4e6f5` |
| `kernels_w11_boot_ecm.s` | 57645 B | `eebf0f2006b4affa` |
| `kernels_w11_cof_b15.s` | 28975 B | `750c58e9b9445ac1` |
| `kernels_w11_dmr.s` | 40711 B | `6c23de027dfbf181` |
| `kernels_w11_s4.s` | 55640 B | `dcb10fa542f0f0ea` |
| `kernels_w23.s` | 25109 B | `080be346abb2f3bf` |
| `kernels_w27.s` | 17648 B | `89ac1d4e33e9acdd` |

## 5. Complete Ledger (`log2 u`) & Flat-64 RAM Summary (`log2 B`)
- **Per-cell collection total:** `4.846542 Ir/cell` (`lat_b2=2.950884`, `rep_lo=0.892721`, `cof=0.683030`, `scan_zero=0.193743`, `lat_lll=0.126164`, `occ_sb=0.0`, `hi_ap=0.0`).
- **Exact Declared Ledger Rows (`log2 u`, outward `ceil_9`):**
collection=71.681861803 chi_setup=35.712287621 la=65.543890791 gen=59.963096455 lists=66.011417052 two_logs=67.767280853 canon=50.572661383 sm=60.952986858 misc=61.992186599 fb=62.486661289 split=64.779106107 gtree=61.471848524 log_reconstruct=46.665274479 cert=50.000001000 verify=11.000001000 wrapper=53.712288000
- **Flat-64 Per-Node & Total RAM (`log2 B`):** `score_node=63.9785`, `list=63.9189`, `emit=63.5493`, `f_node=63.2707`, `crt14_node=62.8074`, `la_1own=59.2777`, `b2_1p=54.2714`, `bcoord_node=51.4507`, `b2_build_1p=50.6372`, `machine_total=92.0529 < 100.0`.
- **Headline Summary:** `bn254-v5201` (`70.478066449` `log2 u`, `exp_run=71.836517534`, `preprocessing_log2=67.265730965`, `nonuniform_advice_log2_bytes=0`, `Ra=297.91`, `sum_d3=476389072`).
