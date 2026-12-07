# KERNELS.md: Scalar ARMv8.7-A +ls64 Kernels (`kernels_v32.s`, `kernels_pt.s`)

All kernels live in `kernels_v32.s` and `kernels_pt.s` (`.arch armv8.7-a+ls64`, GPRs `x0..x30` excl. `x18`, `simd=0`, `clang -target arm64-apple-macos -march=armv8.7-a+ls64 -c -Werror`: `0/0`). Every hot loop is parsed and live-emulated (`0` errs, `isa_violations=0`).

## 1. Band-1, 2-Tier PT (`PT_SPLIT=2^{62}`), `448 KiB` `EMIT8`/`EMIT9` & `+ls64` Kernels

1. **2-Tier `EMIT8`/`EMIT9` Band-2 (`kernels_pt.s`, `kernels_v32.s`, `v20_lat_b2.py`, `pt_verify.py`):**
   - `handoff3` (`PRICE_HAND=32`), `node_L2` (`22`, `PRICE_CAND=23`, `bfxil`), `+ls64` FP `body_3` (`17`, PT L3 `59`), `body_4` (`75`, pinned PT regs `x16,17,26..29` preserved), `body_5..11` (`FP_CL=[24,71,67,95,74,72,70,68,66,64,62,95]`), 2-row `ld64b` pair dispatch (`PRICE_ROW=5`, `ROWDISP=5/4/6`), `pt_flush_sync` (`14` Ir -> `e9_spill_push`).
   - **All-64-Shell `448 KiB` `EMIT8` (`p in [2^{41},2^{66.50}]`, `R_A_MAX=410`, `DELTA=EPS_OR_MAX=2.50%`, `V_lo=2^{87.55}`):** `57,335` slots/owner, `E_0<=2^{63.983130}` B; `e8_owner_drain+e8_sync_apply` (`4.0` Ir empty, `25.25<=26.0` Ir/flush); `EMIT9` `e9_spill_push` (`17` Ir) + `e9_owner_drain` (`1.27150<=1.272` Ir/hit, `verify_dist_handoff` `hooks_used=0`).
   - **2-Tier PT Calibration (`ht_pool.b85`, `pt_pop.py`):** Tier-A (`p<2^{62}`, `(26,28,24,26)`, gate `1.50%<=2.50%=DELTA`, `maxA=1.244%`, `PT_BUILD_IR=2^{27.35}`), Tier-B (`p in [2^{62},2^{66.50}]`, `(26,30,24,28)`, gate `2.50%<=2.50%=DELTA`, `maxB=1.927%`, `PT_BUILD_IR_B=2^{25.00}`). `0/4,096` fallbacks; stress gates `120/193` (`5/4,096`, `0.04676<=0.050=PT_FB_EXC`); 16-seed max **`6.4072<=6.410=C_LAT_LEAF`** (`C_LAT_EMIT=5.150`, `0` replay errs).
2. **Band-1 `[2^{19},2^{41})` (`C_LIST_B1=5.78`):** `N_L=2^{27}`, disjoint VA, `256x b1_apply` (`1.251`), `b1c_row` (`21.13<=21.15`), `b1_row_sec` (`4.125<=4.13`), `list_p1` (`3.2695<=3.28`) + `32x list_b1_p2` (`2.5078`) = `5.7773<=5.78`.
3. **`+ls64` Scan & Broadcast:** `C_SCAN_G8=773/4096=0.188721`; `init4_u8` (`10/256`) + `desc_scan8_u8` (`43/256`) = `53/256<=0.208=C_SCAN_ZERO`; `16x bcast_ls64` (`1.03125<=1.035`).

## 2. Live-Emulated `2^{53}` (`26.87`), `2^{55}` (`39.70`), `2^{56}` (`44.20`) NTT, `NTT2` & 2-Stage `F_0`

- **`+ls64` 2-Stage Signed-Shoup Radix-4 (`k<=53`, `kernels_v32.s`, `0` errs):** `r4_4clamp/noclamp_hoist_tw_x16=398/366`, `x8=200/184`, `r4_s0_signed_x4=84`, `r2_s0_fwd/inv_ls64=13/29` -> `<=26.865<=26.87` Ir/`(N log2 N)` for `B in [5..53]`. `ntt_pwise_mont` (`6.0`), `ntt2/3_crt_garner` (`48/91`).
- **Unsigned Harvey `4p` (`k=54,55`, `39.70`) & `[0,p)` (`k=56`, `44.20`) + Signed Radix-3/5 (`30/67`, `R3_54` cap `250`):** `kernels_pt.s`, `0` errs (`verify_ntt55_harvey4p`).
- **2-Stage `F_0` (`F2_STAGE_ON=True`, `F2_CAP=202`):** Stage-1 `[0, 62.0]` (`L_f=50`, `F_NODE_SP=8,316,803,598,542,081`) + Stage-2 `(62.0, 66.50]` (`E_S2=51`, `F2_KS2=8`, `F_NODE_SP_S2=23,523,472,752,378,516`, `F_0<=2^{63.292366}` B, `c_leaf=26,400`).

## 3. CRT Norms, `cios8`+`reg_bingcd8` (`26,400`), CRT SM & `LD64B` BW (`5.87`)

- `C_NORM_G=8,130>=8,122`, `C_NORM_F=16,660>=16,654`; `cios8` (`723`) + `reg_bingcd8` (`u'+v'=(u+v)/2`, `N_odd<=512`, `+ls64` io/done -> `26,374<=26,400=C_SRT_G_LEAF`, `F0_67_ON`).
- **CRT SM (`verify_crt_sm_r2`):** 24 quad (`508`b) + 12 lin (`254`b) mod `r^2` -> `sm<=2^{67.681139440}` u.
- **`LD64B` Gram BW (`bw=(640,32)`, `LA_MONT4_IR=167>=162`):** `C_UNIT_5=5.87`, `c_tail_z6=364`.

## 4. Descent Kernels, 6D+6D `B_1`, 7-Stage Bareiss `24/25` & 1-Rung T2 ECM

- **Kernels (`kernels_v32.s`, `kernels_pt.s`, `0` errs):** `desc_zero16` (`34/1024`), Citardauq `_desc_bound_q2_line8` (`0.21875+148/(0.7087*R)`), `desc_scan8_u8` (`43/256`), `desc_sieve_hit8` (`5.51<=6.460<=6.46=SIEVE_HIT`), 6D+6D `B_1` descent sieving (`verify_desc_b1_6d6d`), `seg_mont2/5_cios` (`47/286`).
- **Multi-Stage Bareiss 12D LLL (`kernels_pt.s`, `fd_bounds.py`, `descent_bn254_v6.py`, `v25_verify.py`):** Exact Abel-summation LP (`_bareiss_vec_sub2x2_{1..12}`, `_bareiss_div_u3d2_inv=49`, `_bareiss_div_u2d1_inv=20`, `_bareiss_swap_*=80..236`, `_bareiss_chk_sr_d1/d2=9/12`):
  - Band-2 7-stage `->24/25`: deterministic WC `Q_wc=257,713,916<=2^{27.95}=C_LAT_LLL_WC`, `EXC_wc=169,588,671<=2^{27.35}=C_LAT_EXC_WC`; declared exploratory empirical mean-work premise `H-EB3-B2` (100% live-reconstructed directly inside `default` via exact uniform-orbit `k_orb/12` rejection sampling over `N=256` Band-2 orbits at `delta=10^{-6}`, `full_eb_checked=True`, `0/256` errs, `0/256` exact-level hits, zero hardcoded reference stats) -> **`C_LAT_LLL=2^{25.55}`** (`>=46.504M=2^{25.4709}`), **`C_LAT_EXC=2^{24.90}`** (`>=29.640M=2^{24.8210}`).
  - Boot uncapped `11/40->9/10`: WC `FIX_LLL=41B>=40,692,920,651` (`P(Abort)===0`, `H-EB3` `E[lll_ir]<=1.56B`).
  - Pair 8-stage `9/32->3/4`: **`PAIR_SETUP=8.417M>=8,416,539`**.
- **1-Rung T2 Suyama-12 ECM:** `tdiv20`, `ECM RAM<=601.97 MiB`.

## 5. `kernels_pt.s`: Patch-Stencil Tables, Theorems A–B & Exact-Node Bounds

59 `//@seg` segments + `2^{55}/2^{56}` NTTs (`PRICE_HAND=32, PRICE_CAND=23, PRICE_ROW=5, empty=28`; Tier-A `(26,28,24,26)` & Tier-B `(26,30,24,28)` both live-assembled and tested in `pt_light`/`pt_full`). **Exact-Node Bounds (`fd_bounds.py`, `exact_levels.py`, `kernels_pt.s`):** At `p^2<=2^{133}`, `delta=24/25` certifies exact levels `2..11` (`81,438` max nodes, `1,960` Ir/node -> `EXC_wc=169,588,671<=2^{27.35}`), while `0/256` live exact-uniform-orbit Band-2 hits directly inside `default` (`full_eb_checked=True`) yield Maurer-Pontil `EB_EXC=29,639,839.1<=2^{24.90}=C_LAT_EXC`. **Mutants:** `30/30` `t5` + `11/11` `pop` caught; `pt_light_ok=True`, `pt_full` PASS.
