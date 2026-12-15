# KERNELS.md: Scalar ARMv8.7-A `+ls64` Kernels (`kernels_v32.s`, `kernels_pt.s`, `kernels_desc.s`)

All kernels live in `kernels_v32.s`, `kernels_pt.s`, `kernels_desc.s` (`.arch armv8.7-a+ls64`, GPRs `x0..x30` excl. `x18`, `simd=0`, `clang -target aarch64-linux-gnu -march=armv8.7-a+ls64 -mgeneral-regs-only -Wall -Wextra -Werror -c`: `0/0`; `isa_violations=0`).

## 1. Stage-2 Band-1, `EMIT8`/`EMIT9`, 2-Tier PT & `+ls64`

1. **Band-2 (`kernels_pt.s`, `kernels_v32.s`, `v20_lat_b2.py`, `pt_verify.py`):** `8 B` `a_tab`, `RTOWER 8/9`, `handoff3` (`32`), `node_L2` (`22`, `PRICE_CAND=23`), `+ls64` FP `FP_CL=[24,71,67,95,74,72,70,68,66,64,62,95]` (PT L3 `59`), 2-row `ld64b` (`5/4/6`), `pt_flush_sync` (`14`).
   - **`EMIT8` (`[2^{40},2^{64}]`, `R_A_MAX=570`):** `139,255` slots/owner (`N_EMIT=25`, `E_0<=2^{63.8539}` B, `A6=(407,379,355,270,270,270)` inside `BC`/`BD`); 14-st `15/16` LLL + `M_s=3*M_gs_ell_K(24)` (`cap=69,627`, `p_overflow=0`, `G in {64..32760}`); `e8_owner_drain` (`4.0` empty, `25.25<=26.0` WC); `D(O)=p*J_fix/V_lo+26/G` (`V_lo=2^{92.45}<<V_tot`, `log2_V<=94.8732`, `>1.02` or `p>2^{64}` -> `EMIT9`).
   - **2-Tier PT (`PT_SPLIT=2^{60}`, `[2^{40},2^{69}]`, `DELTA=2.50%`, `D3=40 ppm`), `EMIT9` & `ht_pool.b85`:** Tier-A `(26,28,24,26)` `1.50%` (`0/4,096` fallback, `PT_BUILD_IR=2^{27.9}`); Tier-B `(26,30,24,28)` `2.50%` (`0/4,096`, `PT_BUILD_IR_B=2^{25.3}`); `PT_CERT_IR=65,536>=33,200`. `EMIT9` (`15+17` + `5,148`+`139.90`) -> `e9_ir_per_hit<=1.3011<=1.31=C_LAT_APPLY` (`hooks=0`). `ht_run=5` `pooled_bound<=5.4935<=5.96=C_LAT_LEAF` (`pooled_bound_uniform_103<=5.6080<=5.96`, `C_LAT_EMIT=4.65`, `0` errs, stress `(0.80%,1.60%)` `10/4,096` `0.05515<=0.080=PT_FB_EXC`, `38/38` `t5` + `11/11` `pop`).
2. **Band-1 (`[2^{19},2^{40})`, `C_LIST_B1=5.78`):** `N_L=2^{27}`, disjoint VA, `256x b1_apply` (`1.251`), `C_B1_ROW=32.7`, `b1c_row`/`apply` (`21.13<=21.15`), `16x b1_row_sec` (`4.125<=4.13`), `list_p1` (`3.2695`) + `32x list_b1_p2` (`2.5078`) = `5.7773<=5.78` (`P_B1_SPLIT=31, p_cut=35`), `u8_scale=0.325`.
3. **Scan & Bcast:** `init8_u8`/`scan8_u8` (`773/4096`); `init4_u8` (`10/256`) + `desc_scan8_u8` (`43/256`) `<=0.208`; `16x bcast_ls64` (`1.03125<=1.035`).

## 2. Live-Emulated NTT (`2^{53..56}`), `F_0`, CRT Norms, SM & BW

- **NTT (`0` errs):** Signed-Shoup R4 (`k<=53`) `<=26.865<=26.87`, `ntt_pwise_mont` (`6.0`), Garner `47.5/91.0`; `NTT2_52_PRIMES=(1352820,1352670)*2^{40}+1`, S1 `L_1=50` + `F2_KS2=32` S2 `L_2=51, F2_CAP=207` (`F_0<=2^{63.3793}` B); Harvey `NTT3_55` (`39.65625<=39.70`), `NTT3_56` (`44.15625<=44.20`), `r3/r5` (`30/67`), `R3_54` (`39.7`), `mul4_sb` (`105<=160`), `L_g=8`.
- **CRT/GCD/SM/BW:** `C_NORM_G=8,130`, `C_NORM_F=16,660`; `cios8`+`reg_bingcd8` `26,374<=26,400`; CRT SM `1,685`; `LD64B` Gram BW (`LA_MONT4_IR=167`, `5.8688<=5.87`, `c_tail_z6=364`); `G_T` `verify<=2^{11.000001000}` u.

## 3. Stage-4 FP-DFS + Real `.Ldx_3..11` Exact Assembly (`kernels_desc.s`), LLL & ECM

- **Wheel-Free S4 B2 FP-DFS + `.Ldx_3..11` (`kernels_desc.s`, `0` errs, `untagged_non_ret=0`):**
  1. **Stack:** `d_pro`/`d_epi` save `x19..x25,x30` `[sp,#2880..2943]`, `x30=sp+2624`; `ld64b` `[sp,#128..383]` disjoint from `d_e9_fl` `[sp,#416..511]`.
  2. **256-Entry `d_e9` + Live Flush (`d_e9_fl`):** `.Ld_e9_255..0` + `d_e9_cold` + `d_e9_fl` (`#16, lsl #12`, preserves `NZCV`, `br x9`).
  3. **Real `.Ldx_3..11` Exact Dispatch (`d_exact_nonzero_mask_ok=True`):** Executable `+ls64` exact arithmetic at `[sp,#3008..4071]`: 3-limb `AK`, 192b/128b `divmod(-AK,C[k+1])`, 5-limb `2^{38} d^2<=Q A_0`, 2-step `udiv` `nr`, resume `.Ldr_11..3`/`.Ldt_k`, unified `k=3..0` emit. Emulated with nonzero exact masks (`5` `R=25` 59b `63` nodes + `5` mixed `105` nodes, `3,893` ref pts, `1` live flush, `0` misses): **`max_ir_per_exact_node<=819.8<=1,960` Ir**. FP: `df_fp_cl=[19,47,51,74,53,51,49,47,45,43,41,41]`, `leaf=8.30`, `SIEVE_HIT=40.0`.
- **Descent / LLL / ECM:** `desc_zero16` (`34/1024`), `desc_scan8_u8` (`43/256`), Citardauq Q2, 6D+6D `B_1` (`_D1_ROW_IR=152`), `_bareiss_swap_gen`: S2 14-st `15/16` `<2^{26.83}`, S4 11-st `7/8` `10.30M+13M<=23.35M`, Boot `<=41B` (`C_LLL_EB=1.56B`); ECM `tdiv20`, `<=601.97 MiB`, 1-rung T2 (`1,229` targets / `1,240,643` intervals incl. 3-tier & `q*q'` fallback, `min_iv_ratio>=1.0056`), Suyama-12 `hsep_lcb95_bal>=0.8013`/`hsep_lcb95_pool>=0.8631`.

## 4. `kernels_pt.s`: Theorems A–B & `E_min` `C_LAT_EXC`

59 `//@seg` + `2^{55}/2^{56}` NTTs (`REGBYTES=891,648` B, `16/16`, `0` dev). **Thms A–B (`p<=2^{69}, R_A_MAX=570`):** `lemma_e k=0,1,2=[+23.714,+13.938,+3.080]>0`, `delta1=39.002 ppm<=40 ppm`. **DP:** `_v_g6_min()=753,729`; `<=27,939` exact (`1,940<=1,960`) + `31,064` FP (`99`) -> `57.84M<=302.01M<2^{28.17}=C_LAT_EXC` (`swar21_max_coord_ub=362,068.63<2^{20}`).
