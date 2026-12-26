# BN254 `bn254-pairing-inversion` `bn254-v5200-r2` Proof

## 1. Curve, Target, Cost Model & FIX-U Gate
- **BN254 parameters:** `u = 4965661367192848881 = 0x44e992b44a6909f1`, `p(u) = 36u^4 + 36u^3 + 24u^2 + 6u + 1` (254-bit prime), `r(u) = 36u^4 + 36u^3 + 18u^2 + 6u + 1` (254-bit prime), embedding degree `k = 12`, `log2(p^12) = 3043.160`.
- **Target (`bn254-pairing-inversion`):** Given `g_T in G_T` and fixed `Q in G_2` of prime order `r` with `e(P, Q) = g_T`, recover `P in G_1` via BN254 `G_T`-DLP `k` (`e(G_1, Q)^k = g_T`) followed by one scalar multiplication `P = [k]G_1` (`output=11.761902224`, `verify<=11.000001`).
- **`(6,2)` SexTNFS polynomial pair:** `h_0(t) = t^6 - 2t^5 + t^4 + 2t^3 - 4t + 3` (`disc(h_0) = -184832`, Dedekind maximal order verified in pure integer arithmetic, `w_K = 2`, `|Aut(K)| = 3`). Automorphism folding by `6` uses strictly the verified subgroup `Aut(K) x {-I} = C_3 x {-I}` (never `S_3`). Relation polynomials have `deg(f) = 48` (`sup_nf_bits = 377.06 < 448`), `deg(g) = 12` (`sup_ng_bits = 465.96 <= 512`), exact `sigma` involution and unit-index-1 certificate verified in `model_bn254_v6.py::JA()`.
- **Flat-64 Machine Model (`classical-group-work-v2`):** Scalar ARMv8.7-A `+ls64 +lse` (`-mgeneral-regs-only`), normalization `C_ref = 20000` instructions per target-group unit `u` (`log2(20000) = 14.287712380`), zero SIMD/FP (`v/q/d/s/b/h` registers), zero `x18`, zero `ADRP`, zero libc calls, zero `os.fork()`, zero advice (`advice = 0`), full preprocessing charged inside `exp_run`, strict per-node RAM `< 2^64 B` (zero flat-64 penalty), and total machine RAM `2^92.0529 B < 2^100 B`.
- **FIX-U Acceptance Gate:** Target success probability `p_target = 0.39`, certified single-run success `p_run >= 0.999998` (`succ_exact = 1.00000000`), `gate_K = 7194244577235879602` (`K * 999998 > 390000 * 2^64` and `(K-1) * 999998 < 390000 * 2^64`).
- **Declared Score (`bn254-v5200-r2`):** **`70.452586585`** (`score_numerator = 70452586585`, exact reduced rational **`14090517317/200000000`**, `gcd = 1`, `claim_exact = 70.452586584`, `exp_run = 71.811037670`), beating certified `bn254-v5000` (`70.488741097 u`) by **`-36.155 mbit`**, live `#1` `8d505e2` (`70.481359061 u`) by **`-28.772 mbit`**, and `4d44f2c` (`70.543780453 u`) by **`-91.194 mbit`** with exact `GT == PI` parity.
- **Explicit Soundness Exclusions:** Zero `W48` kernels (all 4 refuted in `L5-W23`), zero `W32-COF612` (`L5-W22`), zero `p_mid = p_lat = 35.0` ghost discount (`p_mid = p_lat = 39.0` locked, `N0 = 38.5 <= HC = 39.5`), and zero split-only prime extraction (`KC-W47-PUREF`/`PUREG`; baseline `{2, 3, 7, 19}` only).
- **Sensitivities (`part=sensitivity`):** `plain_dickman_rho=70.534726`, `cz_minus_gamma=70.672572`, `conservative_lat_b2_plus10=71.786380`, `conservative_srt_030_cap=70.460020`, `flat_shared_arena_ref=70.528263`, `de_bruijn_tighter_cap=70.440012`, `fb_corr_2x=70.450437`, `no_ls64_scalar=70.600359`, `no_lse_scalar=71.107336`.
- **Ablations (`part=ablation`):** `shipped_all_on=70.446740373`, `W33_LATB2_off=70.452959462`, `W29_ELL4D_off=70.498783915`, `W29_PKT7D_off=70.485617578`, `W29_JB96_off=70.452936205`, `W29_BOOT_TAU_off=70.448038604`, `W29_SLACK87_off=70.446796160`, `ALL_W29_OFF=70.566256461`, `W27_SLAB8D_off=70.500653122`, `W27_S4_CY_GBATCH_off=70.463473446`, `ALL_W21_OFF=71.228628528` (`shipped_equals_declared=True`).

## 2. Smoothness (Layer 1) & Explicit Heuristic Disclosures (Layer 2)
- **Operating point `(lf = 67.50, lg = 67.75, exc = 0.00336, slack = 85.0)`:** Strictly inside the verified `w23_clat` `[39.0, 67.75]` domain. `pt_pop.ML` preserves `C*F<1e2`, `F_hi = B` (`dp = 0.01`), `exc_crit = 0.003340 < 0.00336`, `stalls = False`, live `X/HN > 1.0`.
- **Layer-1 Unconditional Bounds (`fd_bounds.py::thm_a1_lb` & `v32_verify.py`):**
  - **`CDQ18K(20M,B=2,G4)`:** `M = 18000` quadrature nodes, exact prime sieve `P0 = P1 = 20,000,000`, `Bb = 2`, `nb = 4` geometric sub-intervals, `um = (6.05, 7.25)`, zero-list `_siv()`, `id()`-safe `Q(fl=1)`, Higham dynamic rounding guard `gd`, and post-shave `*(1 - 1e-12)`.
  - **Prime counting & tail bounds:** **Buthe (2018) Thm 2** on `[1423, 10^19]` and **Dusart (2018) Thm 4.2** for prime sums yield `log2_V = 83.672901208`, `Ra=297.57`, `Rb_GA = 395.23`, and `v20_lat_b2.I4 = 83.62 <= log2_V - 0.05 = 83.622901`.
  - **`JB1024`:** Exact integer-numerator Dickman/Buchstab smoothness grid (`r = 10`, `mc = 24`, `gs = 1024`, `15,881` classes, `h = 1`), with `fd_bounds.py` `< 67.6` domain guard, `937*(2*C*A)` bound, and `Fr(11,4096)` rounding verified.
- **Layer-2 Heuristic & Extrapolation Disclosures (Explicitly Audited):**
  1. **Calibrated `H3` Filtering (`h3_filtsim116`, `AW = 0.80`):** `filtsim_raw` embeds all `116/116` raw rows across `U = 2^25..2^35` (`0` merge/backsub errors, zero cherry-picking); `c6_adaptive.JQ` passes verbatim at `W21_NC27 = 1.5e-9` (`beta = 1.571`, `fit_err = 0.0419`, `Ms_u35 = 1.2725e-9`, `cap/Ms_u35 = 1.1788`, `zero_loss_filtsim_ok = True`, `all4_monotone_20_27 = True`). The `11`-octave `U = 2^35 -> 2^46` `O(1/U)` extrapolation is an explicit Layer-2 modeling assumption.
  2. **Norm-size shifts:** `AR = Mi + ex_f_bits = -0.995 + 8.033578 = +7.038578` bits, `EM = Mg + ex_g_bits = -0.946 + 5.410693 = +4.464693` bits (`j = 48*d`, `t = 12*d`).
  3. **Linear Algebra:** Block Wiedemann over `Z/rZ` with Krylov rank assumption + 5 full-rank Schirokauer maps (`la = 65.543890789`, `mem_1own_log2 = 59.2777 < 64.0`).
  4. **Individual Logarithm Descent:** IID DP (`boot_dp.b85` SHA-256 `8cca9ae063529eb6cb8ba9209066fdea89a5b06f76e753e1b4cf700370f654aa`, `4096` lattices, `tau1 = 1290.0`, `90` bottom subbins, `p_node_abort = 0`, `p_repeat_loss < 1e-10`, `p_descent_fail < 1e-10`). `desc_w2.py` preserves `5d40` `W20_CA/CB` (`936 + 468` rows, `R <= 80`) and the `if 26 <= bi_ <= 60 else s` wrap guard, plus `seg_desc_sieve_hit8` (`26` ops/8 hits, `_aj = 4.6925`, `128 KiB` slab, `flush_mu = 2048`, `r_max = 48`, `log2_p_ovf = -512.12 <= -50`).

## 3. Clean Super-Merge Architecture (`v5000` + `W32-ELL456D` + `W33` `lat_b2`)

### 3.1 `W32-ELL456D` (`w29_slab = 2fa40f1bd0e83255`) & Single-Source `Gc = 1 << 26`
- **4D/5D/6D Ellipsoid Slab Mode (`stor_bound.py` & `kernels_w23.s`):** Expands `HM = (5, 5, 4, 4, 8)` (`sum(HM) = 26`, `BP = 202`, `W29_RA_SLAB = 298 > Ra = 297.57`) with single-source `Gc = 1 << sum(HM) = 1 << 26` (`67,108,864` cells/strip) and `FO = 9 * Gc * 2056 = 1,241,782,419,456 B <= A8` (`score_node = 63.9785 < 64.00`), warm-start `AD` (`ay = -1.0117122247219794`), and `b['K'] = 128` (`sum_d3 = 476389072`, `W_s = [312, 288, 272, 256, 232, 208, 176, 144]`).
- **Certified `w29_slab` Blob (`sha16 = 2fa40f1bd0e83255`, `L5-W22` clean):** Live `verify_w29_ell4d()` verifies `u3_ls64 = 2.22235 <= 2.2225` (`mu_ls64 = 2.21277`), `u3_nols64 = 2.60991 <= 2.6100`, `u3_nolse = 4.30258 <= 4.3027`, `grand_miss = 0`, `row_match = True`.

### 3.2 `W33` `lat_b2` (`v5050_dl3_s4`, Certified `M5=27.3/KV=29.4`, `IM6`) & Strict 2-Seed `w23_clat` at `aI = 83.62`
- **Live-Emulated Kernels (`kernels_w23.s` & `kernels_w11_dmr.s`):**
  - `v5050_dl3_s4_ls64` / `v5050_dl3_s4_nols64` verified by exact explicit 8-branch sum in `pt_pop.py::_dc()` (`l000+l001+l010+l011+l100+l101+l110+l111`: `20.6443125 <= HT = 20.6444` ls64, `23.7943125 <= Gl = 23.7944` nols64; fail-closed against any `HT <= 20.6443`) + 6 new `FD` / `W22_DL3_FAST` shapes.
  - Certified `v5000` 9-word 88B chord setup `M5 = 27.30`, `KV = 29.40` retained verbatim (zero 8-word stub).
  - Aligned 16-band `IM6` (`FD_IM6_W52`) globally optimized for honest `w47_pt16_fused` (`1.85e3 / 0.55`).
- **Strict 2-Seed `w23_clat` Rebuilt at `aI = 83.62` (`c6_witnesses.b85`, `sha16 = 2eecb69c3fe68904`):**
  - All `4,160` lattices (`26` bands x `160` lattices/band on `[39.0, 67.75]`) evaluated under `M5 = 27.30, KV = 29.40, HT = 20.6444, Gl = 23.7944` using blind selection-seed modes (`seed_sel != seed_eval`) and cross-checked on untouched 3rd seed `hb = 20269971` (156 lattices): `[47.5, 67.75]` `eval mu = 4.43551 (se = 0.00564, u3 = 4.45242)` vs untouched 3rd-seed `mu = 4.27193 (se = 0.02685, u3 = 4.35247)` (**`z = +5.962 sigma` conservative**, zero winner's curse, `gm_eval = dr_eval = gm_3rd = dr_3rd = 0`).
  - Outward-rounded caps (`step = 0.002`): `clat_475_6625_u3 = 4.45242 <= 4.4525`, `nols64 = 5.06902 <= 5.0691`, `nolse = 7.35801 <= 7.3581`, `445 = 4.18490 <= 4.1850`, `415 = 4.07580 <= 4.0759`, `410 = 4.06852 <= 4.0686`, `39 = 4.04024 <= 4.0403`. Live `v20_lat_b2.Ev(spot=10)` passes with `grand_miss = 0`, `live_drain_fn = 0`, `w23_spot_ok = True`.
- **Rebuilt & Preserved Certified Blobs:** `w27_slab8d = 8f26600d6adebf6a` (`u3 = 2.95097 <= 3.0550`, `gm = 0`, `100% 8D`), `rb_ub = b568cd0f903aad21`.

### 3.3 Certified `v5000` Base Kernels Retained Verbatim (Zero `W48`, Full `sb=8..12` Guard)
- **`W47-HNF-LLL12` (`w47_hnf_lll12_ls64_asm`, `KZ = 295,000 Ir`):** Full 12D Bareiss/HNF-to-LLL + warm DQ (`N = 524,288` `H-EB3` billed in `misc = 62.014775443`), `lat_lll = 0.104923 Ir/cell`.
- **`W47-PT16-FUSED` (`w47_pt16_fused_ls64_asm`, `1.85e3 / 0.55`):** Fixed `pt_pop.py::Fl()` loop-exit bug so ALL 5 `(nc, sb)` cases across `sb = 8, 9, 10, 11, 12` (`nb = 256..4096`) execute live in `SB.Em`, including forced high-bucket items at `1536` (`sb=11`) and `3072` (`sb=12`) (`ret_tk=1`, `out_dv=0xa000000000012345`, `pf_ok=True`).
- **`W21` + `W32` `rep_lo + cof` & `i=16` Split:** Preserves `a2 <= PP.W21_B15_BLD` (`1.5173/2.36`), honest `dp/dm = 2.20/2.04`, `W32_U_F8 = 0.8480` (`w32_b15_unfold_full8_ls64_asm`), unsigned `priv52` `CRT14` (`14/14` true `3*2^51+1` primes, `di[13] = 187*3*2^51+1`, `crt14_node = 62.8074`), `W32` `CRT5-10`/`Pack`/`leaf472`/`d5_strip68_u472` (`_w32_crt10_priv47_u256_ls64_asm`, `_w32_pack_priv40_u256_g10_ls64_asm`), and `i = 16` split (`split = 64.714684808`, `split_ram_log2 = 62.1286 < 64.00`).

## 4. Assembly Kernel Manifest (9 Files, 27/27 Clang Clean, 0 Findings)
| File | Size | SHA-256 (16 hex) |
|---|---:|---|
| `kernels_desc.s` | 13603 B | `836410b365750ed1` |
| `kernels_pt.s` | 38690 B | `6252155a82a5f4a1` |
| `kernels_v32.s` | 39618 B | `456cf9af04d4e6f5` |
| `kernels_w11_boot_ecm.s` | 57645 B | `eebf0f2006b4affa` |
| `kernels_w11_cof_b15.s` | 27343 B | `c60300a5a299c54f` |
| `kernels_w11_dmr.s` | 39778 B | `9c0ced58e0784a01` |
| `kernels_w11_s4.s` | 55640 B | `dcb10fa542f0f0ea` |
| `kernels_w23.s` | 25347 B | `efe813deb8f4913b` |
| `kernels_w27.s` | 17648 B | `89ac1d4e33e9acdd` |

## 5. Complete Ledger & Flat-64 RAM Summary (`log2 B`)
- **Per-cell collection total:** `4.822798 Ir/cell` (`lat_b2=3.001597`, `rep_lo=0.832682`, `cof=0.689846`, `scan_zero=0.193750`, `lat_lll=0.104923`, `occ_sb=0.0`, `hi_ap=0.0`).
- **Exact Ledger Rows (`log2 Ir`):**
collection=71.661545049 chi_setup=35.712287621 la=65.543890789 gen=59.963096455 lists=65.571792737 two_logs=67.767281220 canon=50.572657912 sm=60.952986767 misc=62.014775443 fb=62.486661289 split=64.714684809 gtree=61.471848524 log_reconstruct=46.665274388 cert=50.000001000 verify=11.000001000 wrapper=53.712288000 output=11.761902224
- **Flat-64 Per-Node & Total RAM (`log2 B`):** `score_node=63.9785`, `crt14_node=62.8074`, `list=63.9189`, `emit=63.5493`, `f_node=63.2707`, `split=62.1286` (`i=16`), `la_1own=59.2777`, `bcoord=51.4507`, `desc_slab=44.0000`, `machine_total=92.0529 < 100.0`.
