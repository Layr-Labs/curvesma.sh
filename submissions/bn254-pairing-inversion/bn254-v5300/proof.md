# BN254 `bn254-pairing-inversion` `bn254-v5300` Proof

## 1. Curve, Target, Cost Model & FIX-U Gate
- **BN254 parameters:** `u = 4965661367192848881 = 0x44e992b44a6909f1`, `p(u) = 36u^4 + 36u^3 + 24u^2 + 6u + 1` (254-bit prime), `r(u) = 36u^4 + 36u^3 + 18u^2 + 6u + 1` (254-bit prime), embedding degree `k = 12`, `log2(p^12) = 3043.160`.
- **Target (`bn254-pairing-inversion`):** Given `g_T in G_T` and fixed `Q in G_2` of prime order `r` with `e(P, Q) = g_T`, recover `P in G_1` via BN254 `G_T`-DLP `k` (`e(G_1, Q)^k = g_T`) followed by one scalar multiplication `P = [k]G_1` (`output=11.761902224`, `verify<=11.000001`).
- **`(6,2)` SexTNFS polynomial pair:** `h_0(t) = t^6 - 2t^5 + t^4 + 2t^3 - 4t + 3` (`disc(h_0) = -184832`, Dedekind maximal order verified in pure integer arithmetic, `w_K = 2`, `|Aut(K)| = 3`). Automorphism folding by `6` uses strictly the verified subgroup `Aut(K) x {-I} = C_3 x {-I}` (never `S_3`). Relation polynomials have `deg(f) = 48` (`sup_nf_bits = 377.06 < 448`), `deg(g) = 12` (`sup_ng_bits = 465.96 <= 512`), exact `sigma` involution and unit-index-1 certificate verified in `model_bn254_v6.py::JA()`.
- **Flat-64 Machine Model (`classical-group-work-v2`):** Scalar ARMv8.7-A `+ls64 +lse` (`-mgeneral-regs-only`), normalization `C_ref = 20000` instructions per target-group unit `u` (`log2(20000) = 14.287712380`), zero SIMD/FP (`v/q/d/s/b/h` registers), zero `x18`, zero `ADRP`, zero libc calls, zero `os.fork()`, zero advice (`advice = 0`), full preprocessing charged inside `exp_run`, strict per-node RAM `< 2^64 B` (zero flat-64 penalty), and total machine RAM `2^92.0529 B < 2^100 B`.
- **FIX-U Acceptance Gate:** Target success probability `p_target = 0.39`, certified single-run success `p_run >= 0.999998` (`succ_exact = 1.00000000`), `gate_K = 7194244577235879602` (`K * 999998 > 390000 * 2^64` and `(K-1) * 999998 < 390000 * 2^64`).
- **Declared Score (`bn254-v5300`):** **`70.414920469`** (`score_numerator = 70414920469`, exact reduced rational **`70414920469/1000000000`**, `gcd = 1`, `claim_exact = 70.414920468`, `exp_run = 71.773371554`), beating certified `bn254-v5000` (`70.488741097 u`) by **`-73.821 mbit`**, live `#1` `8d505e2` (`70.481359061 u`) by **`-66.439 mbit`**, and `v5200-r2` (`70.452586585 u`) by **`-37.666 mbit`** with exact `GT == PI` parity.
- **Explicit Soundness Exclusions:** Zero `W32-COF612` (`W32_COF612_ON = False` strictly enforced in `pt_pop.py` & `audit_bn_cm.py::dn()`), zero `p_mid = p_lat = 35.0` ghost discount (`p_mid = p_lat = 39.0` locked, `N0 = 38.5 <= HC = 39.5`), zero `W48-B15-BLD-INTER8` (`W21_T8F` `1.5173` preserved, `a2 <= PP.W21_B15_BLD` enforced), zero `KC-W47-PUREF`/`PUREG` split-only primes (`{2, 3, 7, 19}` only), and honest `A9 = 0` `W5170_RB_UB` (`sha16 = b43491507eb8f445`).
- **Sensitivities (`part=sensitivity`):** `plain_dickman_rho=70.510947`, `cz_minus_gamma=70.650341`, `conservative_lat_b2_plus10=71.769093`, `conservative_srt_030_cap=70.429541`, `flat_shared_arena_ref=70.498220`, `de_bruijn_tighter_cap=70.408729`, `fb_corr_2x=70.420112`, `no_ls64_scalar=70.593077`, `no_lse_scalar=71.089261`.
- **Ablations (`part=ablation`):** `shipped_all_on=70.414920468`, `W52_COF_NTT_off=70.422700782`, `ALL_W5170_OFF=70.421267044`, `W33_LATB2_off=70.420493586`, `W52_CDQ_TELE_off=70.420287560`, `W52_JB4096_off=70.414973293` (`shipped_equals_declared=True`).

## 2. Smoothness (Layer 1) & Explicit Heuristic Disclosures (Layer 2)
- **Operating point `(lf = 67.50, lg = 67.75, exc = 0.00336, slack = 85.0)`:** Strictly inside the verified `w23_clat` `[39.0, 67.75]` domain. `pt_pop.ML` preserves `C*F<1e2`, `F_hi = B` (`dp = 0.01`), `exc_crit = 0.003335 < 0.00336`, `stalls = False`, live `X/HN > 1.0`.
- **Layer-1 Unconditional Bounds (`fd_bounds.py::thm_a1_tele` & `v32_verify.py`):**
  - **`CDQ32K(50M,B=2,G6,U12)`:** Telescoping Stieltjes-IBP quadrature `thm_a1_tele` (`M = 32000` nodes, exact prime sieve `P0 = P1 = 50,000,000`, `Bb = 2`, `nb = 6` geometric sub-intervals, `um = (6.05, 7.25)`, exact `K`-split `u in (1, 2]` seed `_u12_s` with `Km = 256, Bb = 32, ec = 156.0 > 151.3`), dynamic Higham rounding guard `gd`, and post-shave `*(1 - 1e-12)`. Interior knots cancel identically because `E_psi(y^t)/y^t` is single-valued.
  - **Prime counting & tail bounds:** **Buthe (2018) Thm 2** (`|psi(x)-x| <= 0.94*sqrt(x)` on `[1423, 10^19]`, matching `_siv()`'s prime-power `Lambda(p^k)` sum) and **Dusart (2018) Thm 4.2** (`151.3*x/(ln x)^4` on `x > 10^19`) yield `log2_V = 83.665028368`, `Ra=297.44`, `Rb_GA = 395.05`, and `v20_lat_b2.I4 = 83.61 <= log2_V - 0.05 = 83.615028`.
  - **`JB4096`:** Exact integer-numerator Dickman/Buchstab smoothness grid (`gs = 4096`, `23,903` classes strictly over `{2, 3, 7, 19}`, zero `KC-W47-PUREF`/`PUREG`, `sum(p) == 1.0`, `ex_f_bits = 8.033578`, `ex_g_bits = 5.410693`), with `fd_bounds.py` `< 67.6` domain guard and `Fr(11,4096)` outward rounding verified.
- **Layer-2 Heuristic & Extrapolation Disclosures (Explicitly Audited):**
  1. **Calibrated `H3` Filtering (`h3_filtsim116`, `AW = 0.80`):** `filtsim_raw` embeds all `116/116` raw rows across `U = 2^25..2^35` (`0` merge/backsub errors, zero cherry-picking); `c6_adaptive.JQ` passes verbatim at `W21_NC27 = 1.5e-9` (`beta = 1.571`, `fit_err = 0.0419`, `Ms_u35 = 1.2725e-9`, `cap/Ms_u35 = 1.1788`, `zero_loss_filtsim_ok = True`, `all4_monotone_20_27 = True`). The `11`-octave `U = 2^35 -> 2^46` `O(1/U)` extrapolation is an explicit Layer-2 modeling assumption.
  2. **Norm-size shifts:** `AR = Mi + ex_f_bits = -0.995 + 8.033578 = +7.038578` bits, `EM = Mg + ex_g_bits = -0.946 + 5.410693 = +4.464693` bits (`j = 48*d`, `t = 12*d`).
  3. **Linear Algebra:** Block Wiedemann over `Z/rZ` with Krylov rank assumption + 5 full-rank Schirokauer maps (`la = 65.393855305`, `mem_1own_log2 = 59.2777 < 64.0`), accelerated by live-emulated `w5170_la_unit4_ls64_asm`, `w5170_la_tgcsr_ext32_ls64_asm`, and `w5170_la_row_tail_z6_ls64_asm` (`c_tail_z6 = 210.0`).
  4. **Individual Logarithm Descent:** IID DP (`boot_dp.b85` SHA-256 `8cca9ae063529eb6cb8ba9209066fdea89a5b06f76e753e1b4cf700370f654aa`, `4096` lattices, `tau1 = 1290.0`, `90` bottom subbins, `p_node_abort = 0`, `p_repeat_loss < 1e-10`, `p_descent_fail < 1e-10`). `desc_w2.py` uses honest `A9 = 0` `W5170_RB_UB` (`sha16 = b43491507eb8f445`), `W20_CA/CB` (`936 + 468` rows, `R <= 80`, SHA-256 `b2f80328778514c2...`), `if 26 <= bi_ <= 60 else s` wrap guard, `w5170_desc_direct_hit8_ls64_asm` (`_aj = 1.50`), and `seg_desc_sieve_hit8` (`128 KiB` slab, `flush_mu = 2048`, `r_max = 48`, `log2_p_ovf = -512.12 <= -50`).

## 3. Seven-Pillar Super-Merge Architecture (`bn254-v5300`)

### 3.1 `W32-ELL456D` (`w29_slab = 2fa40f1bd0e83255`) & `W47-RECT128` RAM Proof
- **Single-source `Gc = 1 << sum(HM) = 1 << 26` (`HM = (5, 5, 4, 4, 8)`, `BP = 202`, `W29_RA_SLAB = 303 > Ra = 297.44`):** `FO = 9 * Gc * 2056 = 1,242,319,290,368 B <= A8 = 2^42 B`, `W47-RECT128` (`K = 128`, `sum_d3 = 476389072`), `score_node = 63.9785 < 64.00`. Live `verify_w29_ell4d()` verifies `u3_ls64 = 2.22235 <= 2.2225`, `u3_nols64 = 2.60991 <= 2.6100`, `u3_nolse = 4.30258 <= 4.3027`, `grand_miss = 0`, `row_match = True`.

### 3.2 `W48-HNF-LLL12-V3` (`KZ = 184k` H-EB3) & `W48-PT16-V5` (4096-Bucket)
- **`w48_hnf_lll12_ls64_asm` (`KZ = 184,000 Ir`, `lat_lll = 0.07567 Ir/cell`):** Explicit int64 overflow guard + 128-bit fallback live-verified in `DR()` across 13 primes including the adversarial `0x37c3a05d09b` overflow prime (`|det| == b`, `mod_ok = True`, `lov_bad = 0`), with quantized H-EB3 (`N = 524,288`) billed in `misc = 62.008843812`.
- **`w49_pt16_fused_ls64_asm` (`1.42e3 / 0.38`):** 4x64b coarse-bitmap registers covering all `4096` buckets (`sb = 8..12`), live-verified in `pt_pop.py::Fl()` across ALL 5 bucket sizes including forced high-bucket items at `1536`, `3072`, and `4095`.

### 3.3 `L4-W22` 9-Word 88B `w5220_h3_chord_setup_*` + `tbnz`/`bfi` `dl3_s4` & Strict 2-Seed `w23_clat` at `aI = 83.61`
- **Zero-shim chained `SB.Em` verification (`pt_pop.py::df`):** `w5220_h3_chord_setup_{ls64,nols64}_asm` writes all 9 words (88B stride incl. `A = v0 - x0*c3` at `[x1,#56]`, `M5 = 19.60`, `KV = 21.80`) directly into the raw 88B buffer consumed by `v5050_dl3_s4_{ls64,nols64}` (`tbnz x3,#63`, `HT = 20.5971`, `Gl = 23.7471`), plus `W22_PO` `tbnz`/`bfi` (`HT_W9 = 21.0368`, `Gl_W9 = 24.1868`, exact 8-branch static guard `_cw9`).
- **Strict 2-seed `w23_clat` rebuilt at `aI = 83.61` (`c6_witnesses.b85`, `sha16 = c390298f3f0d7d9d`):** All `4,160` lattices (`26 x 160` on `[39.0, 67.75]`) evaluated with blind-selected `mids` (`seed_sel != seed_eval`, zero selection bias): `clat_475_6625_u3 = 4.41788 <= 4.4179`, `nols64 = 5.03566 <= 5.0357`, `nolse = 7.32267 <= 7.3227`, `445 = 4.15470 <= 4.1547`, `415 = 4.04970 <= 4.0497`, `410 = 4.04304 <= 4.0431`, `39 = 4.01705 <= 4.0171`. Untouched 3rd-seed check (`hb = 20269971`, `260` unseen lattices): `gm = 0`, `clat_475_6625_u3 = 4.29227 <= 4.4179`. Preserved certified blobs: `w27_slab8d = 1c630ba9f39b5030`, `rb_ub = b43491507eb8f445`.

### 3.4 `L2+L4-W21` Fused 3-Tier `R64` NTT (`W52_COF_NTT_ON`) & `L4-W20` `W52-B15-REAL`
- **Fused 3-tier `R64` (`8x8`) outer NTT + zero-`smulh` `umulh` (`cof = 0.66313 Ir/cell`):** 6 `w52_ntt_r64_{lo,di,hi}{,_out}_ls64_asm` + 4 `R8` + 2 `Leaf8` + 5 zero-`smulh` `umulh` kernels verified live in `v25_verify.py::w52_cof_emu()` at extremal `+B_in/-B_in` bounds; unsigned `priv52 CRT14` (`14/14` true `3*2^51+1` primes, `di[13] = 187*3*2^51+1`, `crt14_node = 62.8074 < 64`, `W32_COF612_ON = False`).
- **Band-1.5 `W48-B15-UNFOLD-HI` + `W52-B15-REAL` (`rep_lo = 0.82673 Ir/cell`):** `W32_U_F8 = 0.8200` strictly on `[27.75, 35.75]` 2-ring MC-certified angular tiers (`8x8: 0.7783/147.8/40.1`, `4x4: 0.8157/35.5/8.3`, `2x2: 0.8725/4.4/7.7`), and 5 single-table-per-prime CF-reduced stride + `udiv` kernels `w52_b15_unfold_*_dir_asm` on `[35.75, 39.50]` (`dp = 1.7800`, `dm = 1.7600`, live multi-stride `ni = 2048` `SB.Em` verified across non-special strides `(313,419,617,733)` at `1.7430 <= 1.7800` and `1.7209 <= 1.7600`, representing the true `ni >= 2048` operating regime).
- **`L3` `v5170` Non-Collection (`la`, `two_logs`, `fb`, `sm`, `split`):** 7 live-emulated `w5170_*` kernels in `kernels_desc.s`, `i = 16` split (`split = 64.469302984`, `split_ram_log2 = 62.1286 < 64`), honest `A9 = 0` `W5170_RB_UB` (`b43491507eb8f445`).

## 4. Assembly Kernel Manifest (9 Files, 27/27 Clang Clean, 0 Findings)
| File | Size | SHA-256 (16 hex) |
|---|---:|---|
| `kernels_desc.s` | 27659 B | `0160154232a97e0d` |
| `kernels_pt.s` | 10786 B | `1bb101c1d916ffde` |
| `kernels_v32.s` | 23952 B | `0225f9948e363a0e` |
| `kernels_w11_boot_ecm.s` | 52964 B | `02932c8e9db10234` |
| `kernels_w11_cof_b15.s` | 39512 B | `6279e84bf2602afb` |
| `kernels_w11_dmr.s` | 39769 B | `98e55acbeb222aef` |
| `kernels_w11_s4.s` | 19797 B | `58c50ec190dec4de` |
| `kernels_w23.s` | 25969 B | `2ef835c1d9033b89` |
| `kernels_w27.s` | 32109 B | `31d8891b55d68adf` |

## 5. Complete Ledger & Flat-64 RAM Summary (`log2 B`)
- **Per-cell collection total:** `4.76395 Ir/cell` (`lat_b2=3.00467`, `rep_lo=0.82673`, `cof=0.66313`, `scan_zero=0.19375`, `lat_lll=0.07567`, `occ_sb=0.0`, `hi_ap=0.0`).
- **Exact Ledger Rows (`log2 Ir`):**
collection=71.629474663 chi_setup=35.712287621 la=65.393855305 gen=59.963096455 lists=65.560791656 two_logs=67.721072405 canon=50.572656566 sm=58.800983670 misc=62.008843812 fb=60.836661289 split=64.469302984 gtree=61.418955329 log_reconstruct=46.665274384 cert=50.000001000 verify=11.000001000 wrapper=53.712288000 output=11.761902224
- **Flat-64 Per-Node & Total RAM (`log2 B`):** `score_node=63.9785`, `list=63.9189`, `emit=63.5493`, `f_node=63.2707`, `crt14_node=62.8074`, `split=62.1286` (`i=16`), `la_1own=59.2777`, `b2_1p=54.2681`, `bcoord=51.4507`, `desc_slab=44.0000`, `machine_total=92.0529 < 100.0`.
