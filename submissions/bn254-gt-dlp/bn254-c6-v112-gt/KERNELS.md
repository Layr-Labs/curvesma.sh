# KERNELS.md: Scalar ARMv8.7-A +ls64 Kernels (`kernels_v32.s`, `kernels_pt.s`)

All kernels live in `kernels_v32.s` and `kernels_pt.s` (`.arch armv8.7-a+ls64`, GPRs `x0..x30` excl. `x18`, `simd=0`, `clang -arch arm64 -march=armv8.7-a+ls64 -mgeneral-regs-only -Wall -Wextra -Werror -c`: `0/0`). Every hot loop except the analytic `G_T` check (§3) is parsed and live-emulated (`0` errs, `isa_violations=0`).

## 1. Band-1, All-64-Shell `EMIT8`/`EMIT9` & `+ls64` Kernels

1. **`EMIT8`/`EMIT9` Band-2 (`kernels_pt.s`, `kernels_v32.s`, `v20_lat_b2.py`, `pt_verify.py`):**
   - In-place `8 B` `a_tab[pack_a]`, hoisted `(p1,p0)`, `RTOWER 8` (`3/4` ops, 0 `tbnz`) & `RTOWER 9` (`4/5` ops w/`tbnz #15`), `handoff3c` (`38`), `node_L2` (`26`), `pt_flush_sync`.
   - **All-64-Shell `EMIT8` (`p in [2^{41},2^{63.5}]`, `E8_INNER_SHELLS=64`, `R_A_MAX=410`):** `128 KiB`/shell (`cap=16,375`, `E_0<=2^{62.5986}` B). `+ls64` `3/4->24/25` Bareiss LLL + `M_s=3*M_gs_ell_K(24)` certifies `p_overflow=0` for uniform trigger `G in {120,248,504,1016,2040,4088}` (`T_s=floor((F_s-G+1)/M_s)>=1`). For any `N_emit(O,s)>=0`, `C_flush(O)<=J_fix(O,G)+(98/G)*N_emit(O)` (`J_fix=sum_s(ceil(L_s/T_s)*2.75+ceil(L_s/2^{38})*45.5+98)`). Charging `D(O)=p*J_fix/V_lo+98/G` (`V_lo=2^{88.25}<V_reg<V_{E_{12,trunc}}`) cancels `1/p` with `p` identically (`e8_denom_le_current_pop_ok=True`; `D(O)>0.98` -> `EMIT9`).
   - **`EMIT9` & `ht_pool.b85` (`p_lat=41, lx2=63.5, R_a=389`):** `E9FLUSH`(2)+`pt_flush_sync`(13) (`<=0.008`) -> `lat_sync_apply` (`1.268`). Max 16-seed `6.3158<=6.318=C_LAT_LEAF` (`0` replay errs, `0/4,096` fallbacks at `0.50%`, `PT_FB_EXC=0.064>=0.06325`, `PT_ROWS=1.011`, `PT_CANDS=1.032`, `PT_EXTRA=0.0065`, `PT_BUILD_IR=2^{29.39}` via `+ls64` `pt_pair`/`pt_e3_build`, 16-seed max `701.24M=2^{29.385}<=2^{29.39}`, `0` dev).
2. **Direct-Apply `256x` Band-1 (`[2^{19},2^{41})`, `C_LIST_B1=5.78`):** `N_L=2^{27}`, disjoint VA, `256x b1_apply` (`1.251`), `C_B1_ROW=32.7`, `C_B1C_ROW=25.7` (`p_cut=36`), multi-stride `list_p1` (`3.2695`) + `16x list_b1_p2` (`2.5078`) = `5.7773<=5.78` (`P_B1_SPLIT=32`). `u8_scale=0.325` (`u8_thr_max=127`, `u8_init_min=1`, `u8_max_val=170`, `wp_errs=0`).
3. **`64x` `init8_u8`/`scan8_u8`, `init4_u8` (`C_SCAN_ZERO=0.208`) & Broadcast:** `773/4096=0.188721=C_SCAN_G8`; `init4_u8` lowers `C_SCAN_ZERO=0.208`; `16x bcast_ls64` (`1.03125<=1.035` Ir/16B).

## 2. Live-Emulated `+ls64` Sign-Cancelled Radix-8 `sqrt(2)` 4-Tier NTT (`26.20/26.52/27.90/44.20`) & `NTT2`

- **4-Tier Signed/Unsigned NTT (`kernels_v32.s`, `kernels_pt.s`, `verify_ntt_r8_tiers` & `verify_ntt55_harvey4p`, `0` errs):**
  - Fused 2-stage signed-Shoup radix-4 (`r4_4clamp_hoist_tw_x16=398`, `r4_noclamp_hoist_tw_x16=366`, `x8=200/184` -> `26.865<=26.87`) and `+ls64` sign-cancelled radix-8 `sqrt(2)` (`r8_clamp_hoist_tw_x16=1,123`, `r8_noclamp_hoist_tw_x16=1,087`): Tier-1 (`k<=48`, `p48` primes) **`26.1827<=26.20`**, Tier-2 (`k<=53`) **`26.5148<=26.52`**, Tier-3 (`k=54,55`, signed `p55` primes) **`27.8826<=27.90`**, Tier-4 (`k=56`, unsigned `[0,p)` + `4p`) **`44.15625<=44.20`**.
  - Signed `r3_shoup_signed` (`120` Ir) and `r5_shoup_signed` (`268` Ir) + reconciled unsigned `2^{54}..2^{56}` linear caps (`150` / `250` in `AB`, `lin_rate=133`, `lin56_rate=136`).
- **Extended `NTT2` (`model_bn254_v6.py::AD`):** `NTT2_52_PRIMES=(1352820,1352670)*2^{40}+1` (`26.52` for `B>=14`), `L_f=51` (`F_0<=2^{63.9278}` B). `mul4_sb` (`105<=160`); `L_g=8` (`496 KiB`).

## 3. CRT Norms, `cios8`+`reg_bingcd8` (`26,400`), CRT SM, `LD64B` BW (`5.87`) & `G_T` Verification

- **CRT norms:** `C_NORM_G=8,130>=8,122`, `C_NORM_F=16,660>=16,654`.
- **`cios8`+`reg_bingcd8` (`kernels_v32.s`, `0` errs):** `512`-odd-step binary GCD bound + `cios8` -> **`26,374<=26,400=C_SRT_G_LEAF`** (also strictly bounding 6/7-limb `f`-SRT `L_f=51` under `F0_67_ON`).
- **CRT SM (`verify_crt_sm_r2`):** 24 quad (`508`b) + 12 lin (`254`b) mod `r^2`; `DESC.Bv(508)[0]=1,685` Ir -> **`sm<=2^{65.538607633}` u**.
- **`LD64B` Gram BW (`bw=(384,24)`, `TAB_R_CAP=1.00`, `LA_MONT4_IR=167>=162` `_seg_mont4_cios`, 24/24 exact):** `5.8688<=5.87=C_UNIT_5`, `c_tail_z6=364>=357.34`.
- **`G_T` Verification (`verify`, `MONT5=286`):** `m_{12}=75*MONT5+6875=28,325` Ir; `508*m_{12}+5000<=14,394,100` Ir (`719.705` u `<2^{11.000001}` u); analytic.

## 4. Descent Kernels, `+ls64` Bareiss LLL & 1-Rung T2 ECM

- **Kernels (`kernels_v32.s`, `kernels_pt.s`, `0` errs):** `desc_zero16` (`34/1024`), **Citardauq `_desc_bound_q2_line8`** (`0.21875+148/(0.7087*R)`, 4-step Newton `isqrt` + `DB_F4` fill, `max_ov=134.594<=148`, `theta_min_ratio=0.70871>=0.7087`, `0` errs), `desc_scan8_u8` (`43/256`), `desc_sieve_hit8` (`34/8=4.25`, `4.25+1.26=5.51`, `SIEVE_HIT=6.39>=6.318+0.064`), `seg_mont2_cios` (`47<=48`), `seg_mont5_cios` (`286`), `seg_cios_gen`, `seg_bingcd_gen`, `seg_modinv_gen`.
- **`+ls64` Sylvester Bareiss 12D LLL (`kernels_v32.s`, `kernels_pt.s`, `fd_bounds.py`):** Live-emulated `bareiss_{add8,addmul8,submul8}_ls64` (`0` errs, `verify_bareiss_ls64`) + `_bareiss_vec_sub2x2` (`86` Ir), `_bareiss_div_knuth` (`0` errs), `_bareiss_swap_u3d1` (`116` Ir) & `_bareiss_swap_u3d2` (`162` Ir): B2 (`3/4->24/25`) **`C_LAT_LLL=2^{27.90}>=248,829,182`**; boot (`11/40->9/10`) **`FIX_LLL=35.8B>=35,743,665,310`**, `sq220=1,233,349,799`; pair (`3/8->3/4`) **`PAIR_SETUP=10.57M>=10,559,630`**.
- **1-Rung T2 Suyama-12 ECM:** `536` targets / `550,764` intervals (`min_iv_ratio=1.005293`), `tdiv20`, `ECM RAM<=601.97 MiB`.

## 5. `kernels_pt.s`: Patch-Stencil Tables, Theorems A–B & Live-Emulated `_exact_*` (`C_LAT_EXC=2^{25.15}`)

58 `//@seg` segments + `2^{55}/2^{56}` NTTs (`PRICE_HAND=38, PRICE_CAND=26, row=6, empty=32`). Incremental `+ls64` `pt_pair` + `pt_e3_cell` + packed `pt_e3_build` prove `PT_BUILD_IR=2^{29.39}` (`ht_run=5` `632.12M=2^{29.236}`, 16-seed max `701.24M=2^{29.385}<=2^{29.39}`, `0` dev). **Theorem A:** C1+C3+level-3 property X -> zero missed points. **Theorem B:** F1 + F2 (`lemma_e min=+1.961>0`) -> `Q/T<=1.005`; exact ellipsoid DP (`I=9,000`) proves `exact_nodes_per_orbit_max=17,849`, and live-emulated `_exact_{mac8x1,mul16x1,sq8,div1w}` (`52/65/164/180/332` Ir, `0` errs, `exact_node_ops=1,940<=1,960`) prove `exact_level_work_ir=36,994,334<=37,230,973=2^{25.15}=C_LAT_EXC`. **Mutants:** `38/38` `t5` + `11/11` `pop` caught; `0/4,096` fail `0.50%` (max `0.430%`), stress `0.414%` (`10/4,096`, `0.06325<=0.064`), `pt_light_ok=True`.
