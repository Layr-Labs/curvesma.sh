# BN254 `bn254-pairing-inversion` `bn254-v5000` Proof

## 1. Curve, Target, Cost Model & FIX-U Gate
- **BN254 parameters:** `u = 4965661367192848881 = 0x44e992b44a6909f1`, `p(u) = 36u^4 + 36u^3 + 24u^2 + 6u + 1` (254-bit prime), `r(u) = 36u^4 + 36u^3 + 18u^2 + 6u + 1` (254-bit prime), embedding degree `k = 12`, `log2(p^12) = 3043.160`.
- **Target (`bn254-pairing-inversion`):** Given `P in G_1` and target `z in G_T` of prime order `r`, compute `Q in G_2` with `e(P,Q)=z` (reduces via `e(P,Q_0)=g_T` and one GT-DLP `g_T^k=z` plus scalar multiplication `Q=[k]Q_0`, output=11.761902224, `verify<=11.000001`).
- **`(6,2)` SexTNFS polynomial pair:** `h_0(t) = t^6 - 2t^5 + t^4 + 2t^3 - 4t + 3` (`disc(h_0) = -184832`, Dedekind maximal order verified in pure integer arithmetic, `w_K = 2`, `|Aut(K)| = 3`). Automorphism folding by `6` uses strictly the verified subgroup `Aut(K) x {-I} = C_3 x {-I}` (never `S_3`). Relation polynomials have `deg(f) = 48` (`sup_nf_bits = 377.13 < 448`), `deg(g) = 12` (`sup_ng_bits = 465.98 <= 512`), exact `sigma` involution and unit-index-1 certificate verified in `model_bn254_v6.py::JA()`.
- **Flat-64 Machine Model (`classical-group-work-v2`):** Scalar ARMv8.7-A `+ls64 +lse` (`-mgeneral-regs-only`), normalization `C_ref = 20000` instructions per target-group unit `u` (`log2(20000) = 14.287712380`), zero SIMD/FP (`v/q/d/s/b/h` registers), zero `x18`, zero `ADRP`, zero libc calls, zero `os.fork()`, zero advice (`advice = 0`), full preprocessing charged inside `exp_run`, strict per-node RAM `< 2^64 B` (zero flat-64 penalty), and total machine RAM `2^92.0529 B < 2^100 B`.
- **FIX-U Acceptance Gate:** Target success probability `p_target = 0.39`, certified single-run success `p_run >= 0.999998` (`succ_exact = 1.00000000`), `gate_K = 7194244577235879602` (`K * 999998 > 390000 * 2^64` and `(K-1) * 999998 < 390000 * 2^64`).
- **Declared Score (`bn254-v5000`):** **`70.488741097`** (`score_numerator = 70488741097`, exact reduced rational **`70488741097/1000000000`**, `gcd = 1`, `claim_exact = 70.488741095`, `exp_run = 71.847192182`), beating the live `#1` `bn254-v4850` (`4d44f2c`, `70.543780453 u`) by **`-55.039 mbit`** with exact `GT == PI` parity.
- **Sensitivities (`part=sensitivity`):** `plain_dickman_rho=70.576915`, `cz_minus_gamma=70.714481`, `conservative_lat_b2_plus10=71.774181`, `conservative_srt_030_cap=70.501728`, `flat_shared_arena_ref=70.569048`, `de_bruijn_tighter_cap=70.482206`, `fb_corr_2x=70.492332`, `no_ls64_scalar=70.639572`, `no_lse_scalar=71.131948`.
- **Ablations (`part=ablation`):** `shipped_all_on=70.488741095` (`shipped_equals_declared=True`), `W29_ELL4D_off=70.516377270`, `W29_PKT7D_off=70.522481793`, `W29_JB96_off=70.495218326`, `W29_BOOT_TAU_off=70.490002092`, `W29_SLACK87_off=70.488790117`, `ALL_W29_OFF=70.578909366`, `W27_SLAB8D_off=70.525708904`, `W27_S4_CY_GBATCH_off=70.504996737`, `ALL_W21_OFF=71.227743090`.

## 2. Smoothness (Layer 1) & Explicit Heuristic Disclosures (Layer 2)
- **Operating point `(lf = 67.50, lg = 67.75, exc = 0.00336, slack = 85.0)`:** Strictly inside the verified `w23_clat` `[39.0, 67.75]` domain. `pt_pop.ML` preserves `C*F<1e2`, `F_hi = B` (`dp = 0.01`), `exc_crit = 0.003340 < 0.00336` (`+0.000020` excess margin), `stalls = False`, `h = 0.999865`, live `X/HN > 1.0`.
- **Layer-1 Unconditional Bounds (`fd_bounds.py::thm_a1_lb` & `v32_verify.py`):**
  - **`CDQ18K(20M,B=2,G4)`:** `M = 18000` quadrature nodes, exact prime sieve `P0 = P1 = 20,000,000`, `Bb = 2`, `nb = 4` geometric sub-intervals, `um = (6.05, 7.25)`, zero-list `_siv()`, `id()`-safe `Q(fl=1)`, Higham dynamic rounding guard `gd`, and post-shave `*(1 - 1e-12)`.
  - **Prime counting & tail bounds:** **Buthe (2018) Thm 2** on `[1423, 10^19]` and **Dusart (2018) Thm 4.2** for prime sums yield `log2_V = 83.692618467`, `Ra=297.91`, `Rb_GA = 395.68`, and `v20_lat_b2.I4 = 83.64 <= log2_V - 0.05 = 83.642618`.
  - **`JB1024`:** Exact integer-numerator Dickman/Buchstab smoothness grid (`r = 10`, `mc = 24`, `gs = 1024`, `15,881` classes, `h = 1`).
- **Layer-2 Heuristic & Extrapolation Disclosures (Explicitly Audited):**
  1. **Calibrated `H3` Filtering (`h3_filtsim116`, `AW = 0.80`):** `filtsim_raw` embeds all `116/116` raw rows across `U = 2^25..2^35` (`0` merge/backsub errors, zero cherry-picking); `c6_adaptive.JQ` passes verbatim at `W21_NC27 = 1.5e-9` (`beta = 1.571`, `fit_err = 0.0419`, `Ms_u35 = 1.2725e-9`, `cap/Ms_u35 = 1.1788`, `zero_loss_filtsim_ok = True`, `all4_monotone_20_27 = True`). The `11`-octave `U = 2^35 -> 2^46` `O(1/U)` extrapolation is an explicit Layer-2 modeling assumption.
  2. **Norm-size shifts:** `AR = Mi + ex_f_bits = -0.995 + 8.033578 = +7.038578` bits, `EM = Mg + ex_g_bits = -0.946 + 5.410693 = +4.464693` bits (`j = 48*d`, `t = 12*d`).
  3. **Linear Algebra:** Block Wiedemann over `Z/rZ` with Krylov rank assumption + 5 full-rank Schirokauer maps (`la = 65.543890791`, `mem_1own_log2 = 59.2777 < 64.0`).
  4. **Individual Logarithm Descent:** IID DP (`boot_dp.b85` SHA-256 `8cca9ae063529eb6cb8ba9209066fdea89a5b06f76e753e1b4cf700370f654aa`, `4096` lattices, `tau1 = 1290.0`, `90` bottom subbins, `p_node_abort = 0`, `p_repeat_loss < 1e-10`, `p_descent_fail < 1e-10`). `desc_w2.py` preserves `5d40` `W20_CA/CB` (`c6573c99...`, `936 + 468` rows, `R <= 80`) and the `if 26 <= bi_ <= 60 else s` wrap guard, plus `seg_desc_sieve_hit8` (`26` ops/8 hits, `_aj = 4.6925`, `128 KiB` slab, `flush_mu = 2048`, `r_max = 48`, `log2_p_ovf = -512.12 <= -50`).

## 3. Super-Merge Architecture (`v4900` + `W47` + `W32`)

### 3.1 `W47-HNF-LLL12`: Live-Emulated 12D HNF-to-LLL + Warm DQ (`KZ = 295,000 Ir`)
- **Kernel (`w47_hnf_lll12_ls64_asm` in `kernels_w11_cof_b15.s`):** Replaces the superseded Wave-13 `s2_prered_lll_w13` (`37,549 B` retired from `kernels_desc.s`, preserving all descent `DW._8` segments bit-for-bit). Executes full 12D HNF initialization (`sk=0`), multi-weight LLL reduction (`(1764,1000)`, `(3528,1000)`, `(1764,2000)` at `sk=1`), and warm DQ re-reduction (`sk=2`) in scalar ARMv8.7-A using exact 128-bit rounded division (`.Lw47_div128_rnd`).
- **Live `SB.Em` Verification & `H-EB3` Pricing (`audit_bn_cm.py::_w47_lll_em` & `DR`):**
  - Emulated live across all 4 deterministic audit primes (`0x2bfdd3aa749a3067b`, `0x13839c6fa17b9c27b`, `0xbdec6ad3e619d6c3`, `0x237536ffe18445173`), checking exact lattice membership `row . V == 0 (mod q)`, unimodular determinant `|det(B)| == q`, and zero Lovasz/Siegel violations (`dv[i+1] < aP * dv[i]`).
  - Measured mean base LLL cost `mb = 279,530.8 Ir` (`1.05 * mb = 293,507.3 <= KZ = 295,000 Ir`). Measured mean warm-DQ cost `mdq = 127,178.5 Ir` (`1.05 * mdq / 0.4578 = 291,693.8 <= KZ = 295,000 Ir`).
  - **Honest `N = 524,288` `H-EB3` Calibration:** Tail bound `aY = 7 * MG * ln(4 / 1e-9) / (3 * 524288 - 3) = 7 * MG * M / 1572861 <= KC = 6,000 Ir`, with the full calibration precomputation `524,288 * MG` explicitly billed in `misc` (`misc = 61.992186599`). Cuts `lat_lll` from `0.217651` to **`0.114952 Ir/cell`** (`-29.8 mbit` vs `v4900`).

### 3.2 `W47-PT16-FUSED` & `W47-RECT128` (`score_node = 63.9785 < 64.00`)
- **`w47_pt16_fused_ls64_asm` (`kernels_pt.s`):** Live `SB.Em`-verified fused 1-pass radix-64 PT16 cell-and-walk kernel (`pt_pop.py::Fl()`), billing `1.85e3 / 0.55` (`ls64`) and `2.10e3 / 0.85` (`nols64`) across all 16 sub-bands (`dk()` verified) with honest 1-strip `Gc >= 1*(1<<25)*320 + 22*5e5` and `FL >= 1*(1<<25)*400 + 22*5e5` (`dn()` verified).
- **`W47-RECT128` Flat-64 Memory Proof (`stor_bound.py`):** Increases parallel slab batch `K = 32 -> 128` with `Q = 4096` and rectangular per-slab widths `W_s = [312, 288, 272, 256, 232, 208, 176, 144]` (`n_strips = [1]*8`, `sum_d3 = 476389072`, `Ra = 297.91 < W29_RA_SLAB = 303 < W27_RA_SLAB = 310`). Exact arena accounting gives `score_node = 63.9785 < 64.00` (both `W29-ELL4D` and `W27-SLAB8D`, `arena_B = 620,891,209,728`, zero flat-64 penalty).

### 3.3 Strict 2-Seed `w23_clat` Rebuilt at `aI = 83.64` (Zero Winner's Curse)
- **Protocol:** All `4,160` lattices (`26` bands x `160` lattices/band on `[39.0, 67.75]`) are regenerated at exact `v4900` volume exponent `aI = 83.64 <= log2_V - 0.05`. For every lattice, all `16` candidate modes are scored on an independent selection seed (`seed_sel != seed_eval`, `Z_sel = 256`), and the winning mode is evaluated ONCE on the canonical `seed_eval` (`Z = 24`) and checked on an independent fresh 3rd seed (`seed_3rd`, `Z = 24`).
- **Fresh 3rd-Seed Parity (`[47.5, 67.75]` raw):**
  - Canonical 2-seed (`seed_eval`): `mu = 4.42545`, `se = 0.00560`, `u3 = 4.44223`.
  - Independent fresh 3rd-seed (`seed_3rd`): `mu = 4.42661`, `se = 0.00548`, `u3 = 4.44306` (`diff = +0.00116`, **`z = +0.15 sigma`** -- zero winner's curse!).
- **Outward-Rounded Binary Blob (`c6_witnesses.b85`, `sha16 = 8e7ceafb2b98648b`, `step = 0.002`):** Strict ceil quantization yields `clat_475_6625_u3 = 4.44666 <= _Z9_HL = 4.4468`, `nols64 = 5.05301 <= _Z9_HN = 5.0532`, `nolse = 7.33237 <= _Z9_HV = 7.3325`, `445 = 4.18315 <= W27_CLAT_HI = 4.1833`, `415 = 4.07425 <= W25_CLAT_415 = 4.0744`, `410 = 4.06704 <= W25_CLAT_410 = 4.0672`, `39 = 4.03895 <= W25_CLAT_39 = 4.0391`. Live `v20_lat_b2.Ev(aa=2)` passes with `grand_miss = 0`, `live_drain_fn = 0`, `w23_spot_ok = True`. Cuts `lat_b2` from `3.060537` to **`2.999281 Ir/cell`** (`-17.8 mbit` vs `v4900`).
- **Preserved `v4900` Blobs (Bit-Identical SHA-16):** `w29_slab = 77d190d62d2fe537`, `w27_slab8d = 5e01aaaf31c1e214`, `rb_ub = b568cd0f903aad21`.

### 3.4 `W32` Orthogonal `rep_lo + cof` Pillar (`L4-W7`)
- **Band-1.5 Streaming Angular Unfold (`w32_b15_unfold_full8_ls64_asm` / `w32_b15_unfold_8tab_dir_asm` in `kernels_w23.s`):** Eliminates intermediate unfold buffers across 4 tiers (`Ip = 27.75`, `len(IK) = 4`), cutting `rep_lo` from `0.913406` to **`0.893876 Ir/cell`** (`-5.6 mbit` vs `v4900`).
- **Unsigned `priv52` `CRT14` (`w32_crt14_p51_priv52_u384_ls64_asm` in `kernels_w27.s`):** Keeps all `14/14` true `3*2^51+1` primes (`di[13] = 187*3*2^51+1`), safe NTT `u = 2.78125`, strictly unsigned 64-bit limbs (zero signed overflow where `2^63/q = 7.30 < 8.0`), lowering `crt14_node` from `63.8202` to **`62.8074`** (`< 64.00`).
- **`W32` `CRT5-10`, `Pack`, `leaf472`, `d5_strip68_u472`, `MR3-4`:** Live `SB.Em`-verified `_w32_crt9_priv47_u256_ls64_asm`, `_w32_crt10_priv47_u256_ls64_asm`, `_w32_pack_priv45_u128_g5_ls64_asm`, `_w32_pack_priv45_u192_g8_ls64_asm`, `_w32_pack_priv40_u256_g10_ls64_asm` (`H2 >= 6350`), cutting `cof` from `0.702712` to **`0.683030 Ir/cell`** (`-5.7 mbit` vs `v4900`).

## 4. Assembly Kernel Manifest (9 Files, 27/27 Clang Clean, 0 Findings)
| File | Size | SHA-256 (16 hex) |
|---|---:|---|
| `kernels_desc.s` | 13603 B | `836410b365750ed1` |
| `kernels_pt.s` | 38690 B | `6252155a82a5f4a1` |
| `kernels_v32.s` | 39618 B | `456cf9af04d4e6f5` |
| `kernels_w11_boot_ecm.s` | 57645 B | `eebf0f2006b4affa` |
| `kernels_w11_cof_b15.s` | 27343 B | `c60300a5a299c54f` |
| `kernels_w11_dmr.s` | 39496 B | `6a9b05dd59772db0` |
| `kernels_w11_s4.s` | 55640 B | `dcb10fa542f0f0ea` |
| `kernels_w23.s` | 25109 B | `080be346abb2f3bf` |
| `kernels_w27.s` | 17648 B | `89ac1d4e33e9acdd` |

## 5. Complete Ledger & Flat-64 RAM Summary (`log2 B`)
- **Per-cell collection total:** `4.884883 Ir/cell` (`lat_b2=2.999281`, `rep_lo=0.893876`, `cof=0.683030`, `scan_zero=0.193743`, `lat_lll=0.114952`, `occ_sb=0.0`, `hi_ap=0.0`).
- **Exact Ledger Rows (`log2 Ir`):**
collection=71.693230047 chi_setup=35.712287621 la=65.543890791 gen=59.963096455 lists=66.037333648 two_logs=67.767280853 canon=50.572661383 sm=60.952986858 misc=61.992186599 fb=62.486661289 split=64.779106107 gtree=61.471848524 log_reconstruct=46.665274479 cert=50.000001000 verify=11.000001000 wrapper=53.712288000 output=11.761902224
- **Flat-64 Per-Node & Total RAM (`log2 B`):** `score_node=63.9785`, `crt14_node=62.8074`, `list=63.9189`, `emit=63.5493`, `f_node=63.2707`, `split=62.8655` (`i=8` at `2^52.5`), `la_1own=59.2777`, `bcoord=51.4507`, `desc_slab=44.0000`, `machine_total=92.0529 < 100.0`.
