# KERNELS.md: Scalar ARMv8.7-A +ls64 Kernels (`kernels_v32.s`, `kernels_pt.s`)

All kernels live in `kernels_v32.s` & `kernels_pt.s` (`.arch armv8.7-a+ls64`, GPRs `x0..x30` excl. `x18`, `simd=0`, `clang -arch arm64 -march=armv8.7-a+ls64 -mgeneral-regs-only -Wall -Wextra -Werror -c`: `0/0`). Every hot loop is parsed & live-emulated (`0` errs, `isa_violations=0`, zero register-injection hooks).

## 1. Band-1, 128 KiB All-64-Shell `EMIT8`/`EMIT9` & `+ls64` Kernels

1. **`EMIT8`/`EMIT9` Band-2 (`kernels_pt.s`, `kernels_v32.s`, `v20_lat_b2.py`, `pt_verify.py`):**
   - `ld64b` FP enum (`FP_CL=[24,71,66,95,74,72,70,68,66,64,62,95]`, 6 pinned PT regs preserved: `fp_body43_errs=0`), `8 B` `a_tab`, hoisted `(p1,p0)`, `RTOWER 8/9` (`3/4`, `4/5`), `ld64b` `handoff3` (`PRICE_HAND=31`), `bfxil` `node_L2` (`22`, `PRICE_CAND=23`), `row=6`, `empty=29`, `pt_flush_sync`.
   - **128 KiB `EMIT8` (`[2^{41},2^{64.0}]`, `E8_INNER_SHELLS=64`, `R_A_MAX=510`, `DELTA=0.015`):** `F_s=16,375`, `64 KiB` skew stride, `E_0<=2^{63.6986}` B. `3/4->24/25` Bareiss LLL + `M_s=3*M_gs_ell_K(24)` certifies `p_overflow=0` for `G in {120,248,504,1016,2040,4088,8184}` (`T_s=floor((F_s-G+1)/M_s)>=1`). `emit8_lazy_flush` (`2.375<=2.38`/owner) calls `bl e8_sync_apply` (`mov x19, x23`, zero verifier hook injection; `F_fl=98.0`, actual `<=34`) -> `256x e8_apply` (`1.251`). `C_flush<=J_fix+(98/G)*N_emit`, `D=p*J_fix/V_lo+98/G` (`V_lo=2^{92.7}<V_reg`; `D>0.98`->`EMIT9`).
   - **`EMIT9` & 16-Seed `ht_pool.b85` (`p_lat=41, lx2=64.0, R_a=509`):** `E9FLUSH`(2)+`pt_flush_sync`(13) -> `lat_sync_apply` (`1.268`). All-16-seed max (`k_live=4`: `5.3869`, `k_live=8`: `5.3724`) `<=5.390=C_LAT_LEAF` (`ht_run=5`: `5.3742`/`5.3693`, `C_LAT_EMIT=4.13`, `C_LAT_APPLY=1.26`, `0/16` errs, `0/4,096` fallbacks at `1.50%`, max `eps=1.08%`, `1.05%` stress gate `6>=5` events -> `PT_FB_EXC=0.049>=0.04764`; `PT_ROWS=1.017`, `PT_CANDS=1.043`, `PT_EXTRA=0.0115`, `PT_BUILD_IR=2^{27.41}`).
2. **Band-1 (`[2^{19},2^{41})`, `C_LIST_B1=5.78`):** `N_L=2^{28}`, disjoint VA, `256x b1_apply` (`1.251`), `C_B1_ROW=32.7`, `b1c_row` (`21.125<=21.15`, `p_cut=36`), `b1_row_sec` (`4.125<=4.13`), `list_p1` (`3.2695<=3.28`)+`32x list_b1_p2` (`2.5078`)=`5.7773<=5.78` (`P_B1_SPLIT=32`, `wp_errs=0`).
3. **`+ls64` Scan/Broadcast:** `init1_u8`(19)+`scan1_u8`(85) -> `101/512=0.19727<=0.198=C_SCAN_ZERO`; `init8_u8`/`scan8_u8` `773/4096`; `16x bcast_ls64` (`1.03125<=1.035` Ir/16B).

## 2. Live-Emulated `+ls64` Signed `2^{53}` (`28.27`) & Unsigned `2^{55}/2^{56}` NTT & `NTT2`

- **Signed `+ls64` Shoup Radix-4 (`k<=53`, `kernels_v32.s`):** `r4_4clamp`/`r4_noclamp` (`<=28.27`), `ntt_pwise_mont` (`6.0`), `ntt3_crt_garner` (`<=91`), `ntt2_crt_garner` (`<=48`), signed `r3=30`, `r5=67`. Extended `NTT2` (`NTT2_52_PRIMES`, `b in {54..44}`, `L_f=51`, `F_0<=2^{63.9278}` B).
- **Unsigned Harvey `4p`/`1p` (`k=54..56`, `kernels_pt.s`):** `NTT3_55` (`r4_harvey4p_x8=39.65625<=39.70`, `pwise_u=18`, `crt3_u=133<=150`); `NTT3_56` (`44.15625<=44.20`, `crt3_u56=136<=150`); `R3_51/R5_51/R3_54` (`C=39.7, lin=258`); `mul4_sb` (`105<=160`); `L_g=8`, `L_f=51`.

## 3. CRT Norms, `cios8`+`reg_bingcd8`, `+ls64` CRT SM, `LD64B` BW (`5.87`) & `G_2`/Ate

- **CRT norms:** `C_NORM_G=8,130>=8,122`, `C_NORM_F=16,660>=16,654`; `cios8`+`reg_bingcd8`: `35,087<=35,100=C_SRT_G_LEAF`, `F0_67_ON`.
- **CRT SM (`verify_crt_sm_r2` + `seg_cios_gen`):** 24 quad (`508`b) + 12 lin (`254`b) mod `r^2`; `DESC.Bv(508)[0]=1,456` Ir -> **`sm<=2^{68.847194953}` u**.
- **`LD64B` Gram BW (`bw=(384,24)`, `_seg_mont4_cios=162<=167`):** `5.8688<=5.87=C_UNIT_5`, `c_tail_z6=364>=357.34`. **`G_2`/Ate (`MONT5=286`):** `[x]Q_0<=5,422,256` Ir; Ate `<=40,297,005` Ir.

## 4. Descent `+ls64` Kernels, Unified 2-Stage Bareiss LLL & 1-Rung T2 ECM

- **Kernels (`0` errs):** `desc_zero16` (`34/1024`), `_desc_bound_q2_line8` (`4.375+13.7/(0.709*sqrt(R))`), `desc_scan8_u8` (`83/512`), `desc_sieve_hit8` (`34/8+1.26=5.51<=5.52=SIEVE_HIT` & `>=5.439=C_LAT_LEAF+PT_FB_EXC`), `seg_mont2_cios` (`47<=48`), `seg_mont5_cios` (`286`), `seg_cios_gen`/`seg_bingcd_gen`/`seg_modinv_gen`.
- **Unified 2-Stage `(11/40->9/10)` Bareiss 12D LLL (`kernels_pt.s`, `fd_bounds.py`, `boot_dp.py`, `verify_bn254_v6.py`):** B2 `C_LAT_LLL=2^{27.85}>=241.75M`; boot `FIX_LLL=41B>=40.693B` (`40,692,922,191` Ir, `sq220=1.2564B=2^{30.23}`); pair `PAIR_SETUP=10M>=9.96M` (`9,959,704` Ir).
- **1-Rung T2 Suyama-12 ECM:** `686` targets (`min_iv_ratio=1.005428>=1.0`), `tdiv20`, `ECM RAM<=601.97 MiB`.

## 5. `kernels_pt.s`: Patch-Stencil Tables, Theorems A–B & `C_LAT_EXC`

`+ls64` `pt_pair` + `pt_e3_build` + `CW=26, PB=28, CW3=24, EB=26` (`DELTA=1.50%`) achieve `PT_BUILD_IR=2^{27.41}` at `R_a=509`. **Thm A/B:** zero missed points, `lemma_e min=+1.961>0`, `Q/T<=1.015`, ellipsoid-DP `<=73.79M<=2^{26.15}=C_LAT_EXC`. **Mutants:** `38/38` `t5` + `11/11` `pop` caught; `0/4,096` fail `1.50%`, `pt_light_ok=True`.
