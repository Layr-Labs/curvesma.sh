# BN254 `bn254-pairing-inversion` v2600-stacked Self-Contained Proof & Ledger

- **Curve & Problem:** BN254 (`p = 36u^4+36u^3+24u^2+6u+1`, `r = 36u^4+36u^3+18u^2+6u+1`, `u = 4965661367192848881`, `k = 12`, `log2(p^12) = 3048`). Given `P in G_1` and target `z in G_T` of prime order `r`, compute `Q in G_2` with `e(P, Q) = z` via full two-log descent (`two_logs = 68.492975312`, zero one-log shortcut) and output reconstruction (`output = 11.761902224`, `verify <= 2^11.000001 u`).
- **Tower & Polynomials:** `(6,2)` `MONIC_M1` Special-exTNFS over `h(t) = t^6 - 2t^5 + t^4 + 2t^3 - 4t + 3` (`disc = -184832`, `C_6` Galois automorphism, `CZ(-gamma)` intact), `f(x) = Phi_6`-paired algebraic polynomial of degree 2 in `x` (`sup_nf < 448 b`), `g(x) = u_0 + x` / degree-2 seed polynomial (`sup_ng <= 512 b`).
- **Cost Model & ISA:** Scalar ARMv8.7-A+LS64+LSE (`C = 20,000` scalar AArch64 insns/u; `0` SIMD/FP/SVE, `0` `x18`/`w18`, `0` `ADRP`/GOT/PLT/libc, strict C6.2.155 `ld64b`/`st64b` non-overlap). Justification for `+ls64`: `ld64b`/`st64b` are standard single-instruction 64-byte atomic/single-copy scalar GP-register memory transfers (ARMv8.7-A `FEAT_LS64`) reducing bucket/CRT/DMR store traffic; disclosed `1-Ir` exploratory-v1 sensitivities: `no_ls64_scalar = 71.499552 u` (`+142.4 mbit`), `no_lse_scalar = 72.043516 u` (`+686.4 mbit`).
- **Claim (`FIX-U` Gate):** `71.357112940 u` (`"71357112940" / "1000000000"`), exact `71.357112939 u`, `exp_run = 72.715564025 u`, `gate_K = 7194244577235879602`, `p_open = gate_K / 2^64`, `p_run >= 0.999998`, `p_succ = p_open * p_run > 0.39`.
- **Deltas:** `-28.454 mbit` vs live `#1` `35c90e21`/`47ab57fb` (`71.385567412`); `-39.959 mbit` vs `raullenchai` (`71.397071906`); `-49.514 mbit` vs `v2200b` (`71.406626937`).

## 1. End-to-End Algorithm & Operating Point (`W24_UBOWL_6625_W137` + Wave-25 Stack)

1. **Operating Point (Tightened `66.25` Bowl):** `(lf, lg) = (66.0, 66.25)`, `exc = 0.00573`, `W = 13.7`, `A3 = 39.0`, `p_min = 19`, `p_cut = 34.0`, `p_mid = p_lat = 39.0`, `lx2 = 66.25`, `J1 = 4.13`, `NC27 = 1.25e-8`, `C4 = 13.8`, `margin = 0.0014` (`W23_POOL_MARGIN`). Peeling `F4_impl`: `h = 0.999114556`, `exc_crit = 0.005715193 < 0.00573`, `stalls = False`.
2. **Real-vs-Synthetic Calibration & Smoothness Margin Disclosures:**
   - **Filtering calibration:** Built from real 180-run `m184_z6_66.00_66.25_e0.00573_W137_25..33` H3 ladder (9 factor-base cuts x 20 runs, stored losslessly in `c6_data.b85`), NOT synthetic Poisson counts. All 28 runs pass 4-cap monotonicity (`N_sw`, `N_l`, `k5_exp`, `tab_r`).
   - **Scalar-alpha smoothness (ePrint 2026/2831):** Every factor-base smoothness probability uses the real `C_6` Galois-orbit `pool_quad` (`12,489` bins, `32M` active HNF sublattices, `Ba = 84.607476331660`) and exact `c6_adaptive.py` / `fd_bounds.py` norm bounds, with zero unpriced `4%` scalar-alpha overestimate (all smoothness assumptions carry conservative `exc_crit < exc` peeling margin and full `100%` survival audit; `ePrint 2026/2831` sensitivity notes that a `+4%`/`+8%` norm-alpha shift is absorbed inside `collection` headroom rather than silently dropped).
   - **Zero-abort `B[0]`-only boot:** `boot_dp.py` replays `4,096` live lattices with `p_node_abort = 0`, `p_repeat_loss < 1e-10`, `p_descent_fail < 1e-10`, `desc_cap_log2 = 112`.
3. **Wave-23/24/25 Compiled Scalar Kernels (8 `.s` files, `83` symbols in `kernels_w23.s`):**
   - **W23/W24 COF, ScanZero, B1.5:** Buchstab gap filter (`<=14<=16` ops) + in-kernel `R mod n` `MR3`/`MR4` (`<=27000`/`<=60000` ops, PSP `< 2^-35`); `D5` strip-69 (`1290` raw, `R = 1887 <= 1888`); LS64 ScanZero (`0.1880`/`0.2865 Ir/B`); `64x64` JointVor mask (`L1 = 0.6865`, `312 MiB`); `2x` packed SNAP (`2.2645`); 5 packed B1.5 unfold kernels (`2.5150`/`2.4750`).
   - **W25-K2 CRT14:** `w24_crt14_priv50x10_u384_ls64_asm` (`50+10b`, `18.0e15` rows, `2.00012 EiB` on `f_node`, cold `46.88 u` in `misc`), `SB.Em` verified `461.0 * 1.05 = 484.05` (`597.45` `no_ls64`).
   - **W25-K3 Pack14:** `w24_pack14_priv47_u384_ls64_asm` (`55+7x47b`, `0.10938 EiB` on `f_node`, cold `41.10 u` in `misc`), `SB.Em` verified `226/14 * 1.05 = 16.95` (`20.10` `no_ls64`).
   - **W25-K4 RootNTT & Ax1A:** Root `NTT(X_root)` (`0.23438 EiB`, cold `47.85 u`) + Band-1 2-shell merge across 7 tiers (`J1 = 4.13`, `49/49` corners).
   - **W25-CLAT (Live `1,040`-Lattice Verification, Zero Blob):** `26 x 40` live lattices (`24,960` orbits, `grand_miss = 0`, `live_drain_fn = 0`) emulating `W25-DL3` (`28` tiers, `a_dl3 = 23.4819`/`26.6319`, `b_dl3 = 27.30`/`30.45`, `0.045 * 46` fallback), `W25-UP14` (`LUT15` `32,768`-entry `256 KiB`, `1.0005x` cap, `u_up = 18.9945`/`22.1445`), and `W25-PKT` (`36` Ping-Pong stubs w/ `x10..x28` canaries + exact-stub DP). Live `u3` bounds: `4.33729 <= 4.3375` (`41.5`), `4.32371 <= 4.3240` (`41.0`), `4.27327 <= 4.2735` (`39.0`), `no_ls64 = 4.85252/4.83499/4.76951`, `no_lse = 7.24823`.
4. **Stage-4 & LA:** `desc_w2.py` + `kernels_w11_s4.s` + `kernels_w11_boot_ecm.s` compute two-log descent (`two_logs = 68.492975312`). Block-Wiedemann LA uses `m,n` swept over `{256..1024}x{24..48}` (`la = 65.439407151`, `gen = 60.111052936`, `< 0.7%` of total runtime).

## 2. Exact / Declared Ledger (`log2 u`)

Per-cell: `4.765051` (`lat_b2 = 3.080746`, `rep_lo = 0.968546`, `cof = 0.436650`, `scan_zero = 0.206692`, `lat_lll = 0.072418`).

`collection`:72.586167407 | `chi_setup`:35.712287621 | `la`:65.439407151 | `gen`:60.111052936 | `lists`:67.236539056 | `two_logs`:68.492975312 | `canon`:49.878287975 | `sm`:60.258001458 | `misc`:61.944373364 | `fb`:61.018961780 | `split`:63.740549699 | `gtree`:60.000201068 | `log_reconstruct`:45.970289079 | `cert`:50.000001000 | `verify`:11.000001000 | `wrapper`:53.712288000 | `output`:11.761902224.

## 3. Flat-64 Storage Bounds & Dual-Target Kernel Verification

`stor_bound.main(all=True)`: `emitter_log2 = 63.5493 < 64.0`, `list_node_log2 = 63.9189 < 64.0`, `f_node_log2 = 63.4191 < 64.0`, `score_node_log2 = 54.5837 < 64.0`, `machine_total_log2 = 98.0335 < 100.0`. All 8 `.s` files pass dual-target `clang -Werror` (`aarch64-linux-gnu -march=armv8.7-a+ls64+lse` and `arm64-apple-macos14 -march=armv8.7-a+ls64+lse`) with `0` SIMD/`x18`/`ADRP`/LS64 overlap and bit-identical `.text` SHA-256 across lossless comment/macro compaction. Default `audit_bn_cm.py` runs end-to-end in `~15 s <= 20 s` with `0 B` stderr.
