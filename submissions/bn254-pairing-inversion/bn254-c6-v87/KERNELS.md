# KERNELS.md: Scalar ARMv8.7-A +ls64 Kernels (`kernels_v32.s`, `kernels_pt.s`)

All kernels live in `kernels_v32.s` and `kernels_pt.s` (`.arch armv8.7-a+ls64`, GPRs `x0..x30` excl. `x18`, `simd=0`, `clang -arch arm64 -march=armv8.7-a+ls64 -Wall -Wextra -c`: `0/0`). Every hot loop is parsed and live-emulated (`0` errs, `isa_violations=0`).

## 1. Band-1, All-64-Shell `EMIT8`/`EMIT9` & `+ls64` Kernels

1. **`EMIT8`/`EMIT9` Band-2 (`kernels_pt.s`, `kernels_v32.s`, `v20_lat_b2.py`, `pt_verify.py`):**
   - In-place `8 B` `a_tab[pack_a]`, hoisted `(p1,p0)`, `RTOWER 8` (`3/4` ops, 0 `tbnz`) & `RTOWER 9` (`4/5` ops w/`tbnz #15`), `handoff3c` (`34`, `ld64b` packed frame), `node_L2` (`24`, `ld64b x0,[sp]`), `pt_flush_sync`.
   - **All-64-Shell `EMIT8` (`p in [2^{41},2^{63.5}]`, `E8_INNER_SHELLS=64`, `R_A_MAX=410`):** `128 KiB`/shell (`cap=16,375`, `E_0<=2^{62.5986}` B). `3/4->24/25` Bareiss LLL + `M_s=3*M_gs_ell_K(24)` certifies `p_overflow=0` for uniform trigger `G in {120,248,504,1016,2040,4088}` (`T_s=floor((F_s-G+1)/M_s)>=1`). For any `N_emit(O,s)>=0` (no per-ideal lower bound, no shell-uniformity premise), `C_flush(O)<=J_fix(O,G)+(98/G)*N_emit(O)` (`J_fix=sum_s(ceil(L_s/T_s)*2.75+ceil(L_s/2^{38})*45.5+98)`). Charging `D(O)=p*J_fix/V_lo+98/G` (`V_lo=2^{88.25}<V_reg<V_{E_{12,trunc}}`) cancels `1/p` with `p` identically against `V_{E_{12,trunc}}*ln(63.5/41)` (`e8_denom_le_current_pop_ok=True`; `D(O)>0.98` -> `EMIT9`).
   - **`EMIT9` & `ht_pool.b85` (`p_lat=41, lx2=63.5, R_a=389`):** `E9FLUSH`(2)+`pt_flush_sync`(13) (`<=0.008`) -> `lat_sync_apply` (`1.268`). Max 16-seed `6.3158<=6.318=C_LAT_LEAF` (`0` replay errs, `0/4,096` fallbacks at `0.50%`, `PT_FB_EXC=0.065>=0.06325`, `PT_ROWS=1.011`, `PT_CANDS=1.032`, `PT_EXTRA=0.0065`, `PT_BUILD_IR=2^{29.39}` via `+ls64` computed-ladder `pt_pair` + 3-unrolled `gen_neg/pos` + fused `BP_EXT` + packed `pt_e3_build`, `ht_run=5` `632.12M=2^{29.236}`, 16-seed max `701.24M=2^{29.385}<=2^{29.39}`, `0` dev).
2. **Direct-Apply `256x` Band-1 (`[2^{19},2^{41})`, `C_LIST_B1=6.33`):** `N_L=2^{27}`, disjoint VA, `256x b1_apply` (`1.251`), `C_B1_ROW=32.7`, `C_B1C_ROW=25.7` (`p_cut=36`), `list_p1` (`3.8047<=3.82`) + `16x list_b1_p2` (`2.515625`) = `6.3203<=6.33` (`P_B1_SPLIT=32`). `u8_scale=0.325` (`u8_thr_max=127`, `u8_init_min=1`, `u8_max_val=170`, `wp_errs=0`).
3. **`64x` `init8_u8`/`scan8_u8` & Broadcast:** `773/4096=0.188721=C_SCAN_G8`; `16x bcast_ls64` (`1.03125<=1.035` Ir/16B).

## 2. Live-Emulated `2^{53}` (`29.55`), `2^{55}` (`39.70`), `2^{56}` (`44.20`) NTT & `NTT2`

- **Signed Barrett-Shoup Radix-4 (`k<=53`, `kernels_v32.s`, `0` errs):** `r4_4clamp_hoist_tw_x8` (`29.53125<=29.55`), `x4` (`29.8125<=29.85`), `r4_s0_x2` (`29.25<=29.85`), `ntt_pwise_mont` (`20`), `ntt3_crt_garner` (`149<=150`), `ntt2_crt_garner` (`80.5<=81`).
- **Extended `NTT2` (`model_bn254_v6.py::A3`):** `NTT2_52_PRIMES` for `b in {54..44}` whenever `I<=2^{40}` and `I*(2^b-1)^2<p_1 p_2` (`L_f=51`, `F_0<=2^{63.9278}` B).
- **Unsigned Harvey `4p` (`k=54,55`, `kernels_pt.s`, `0` errs):** `NTT3_55_PRIMES=(116,69,57)*2^{55}+1` (`prod=2^{183.7994}`): `r4_harvey4p_x8` (`39.65625<=39.70`), `ntt_pwise_mont_u` (`18`), `ntt3_crt_garner_u` (`133<=150`).
- **Unsigned `[0,p)` (`k=56`, `kernels_pt.s`, `0` errs):** `NTT3_56_PRIMES=(87,58,27)*2^{56}+1` (`prod=2^{185.0558}`): `r4_harvey1p_x8` (`53.15625`) + 2x `4p` -> avg **`44.15625<=44.20`**; `ntt3_crt_garner_u56` (`136<=150`).
- **Radix-3/5 `NTT3` (`AB`, `verify_ntt55_harvey4p`, `0` errs):** `R3_51=(235,259,269)*3*2^{51}+1` (`5p<2^{63}`, `C=29.55, lin=258`), `R5_51=(115,118,141)*5*2^{51}+1` (`5p<2^{63}`, `C=29.55, lin=318`), `R3_54=(38,46,59)*3*2^{54}+1` (`4p<2^{64}`, `C=39.7, lin=258`); live `r3_shoup_bfly` (`ir=288`) & `r5_shoup_bfly` (`ir=744`) + 3-prime Garner CRT (`0` errs).
- `mul4_sb` (`105<=160`); `L_g=8` (`496 KiB`), `L_f=51` (`F_0<=2^{63.9278}` B, `F_NODE_SP=33,267,214,297,347,988`).

## 3. CRT Norms, `cios8`+`reg_bingcd8` (`35,100`), CRT SM, `LD64B` BW (`5.87`) & `G_2`/Ate

- **CRT norms:** `C_NORM_G=8,130>=8,122`, `C_NORM_F=16,660>=16,654`.
- **`cios8`+`reg_bingcd8` (`kernels_v32.s`, `0` errs):** `723` insns/mul -> **`35,087<=35,100=C_SRT_G_LEAF`**, 6/7-limb `f`-SRT (`F0_67_ON`: 6-limb for `<=384`b, `CW+CW6` tails charged in `misc`).
- **CRT SM (`verify_crt_sm_r2`):** 24 quad (`508`b) + 12 lin (`254`b) mod `r^2`; `DESC.Bv(508)[0]=1,685` Ir -> `2.675e8` Ir/rel, **`sm<=2^{65.538607633}` u**.
- **`LD64B` Gram BW (`bw=(384,24)`, `TAB_R_CAP=1.00`, `LA_MONT4_IR=167>=162` `_seg_mont4_cios`, 24/24 exact tests):** `5.8688<=5.87=C_UNIT_5`, `c_tail_z6=364>=357.34`.
- **`G_2` & Ate (`MONT5=286`):** `[x]Q_0<=5,422,256` Ir; Ate `<=40,297,005` Ir.

## 4. Descent Kernels, Sylvester Bareiss LLL & 1-Rung T2 ECM

- **Kernels (`kernels_v32.s`, `kernels_pt.s`, `0` errs):** `desc_zero16` (`10/256`), upgraded computed-branch `_desc_bound_q2_line8` (`kernels_pt.s`, `4.375+13.7/(0.709*sqrt(R))`, `60/60` exact tests, `max_ov=13.625<=13.7`, `theta_3^{12}/theta_3^{11}>=0.70958>=0.709` over `R in [8..117]`), `desc_scan8_u8` (`13/64`), 8x-unrolled `desc_sieve_hit8` (`41/8+1.26=6.385<=6.39=SIEVE_HIT`, `9/9` tests `0` errs), `seg_mont2_cios` (`47<=48`), `seg_mont5_cios` (`286`), `seg_cios_gen`, `seg_bingcd_gen`, `seg_modinv_gen`.
- **Schedule-Matched Per-Column Sylvester Bareiss 12D LLL + Live-Emulated Scalar Kernels (`kernels_pt.s`, `fd_bounds.py`, `descent_bn254_v6.py`):** Exact Abel-summation prefix-max LP over exact matching schedules (`swap_back_sr_updates==0` verified live, generous `8*D+8` swap-back check) + live-emulated `_bareiss_vec_sub2x2` (`109` Ir, 12x signed 128-bit `M-=P*e`), carry-preserving `_bareiss_div_knuth` (Möller-Granlund `invert_limb` + Knuth Alg D with `sub/cbnz` add-back loop, static `<=17*ql*D+68*ql+8*U+8*D+60` for `D>=2` / `<=19*ql+8*U+68` for `D=1`, `ql=U-D+1`, verified `0` errs incl. forced multi-limb add-back), `_bareiss_swap_u3d1` (`116` Ir, `<=64b` D & `<=191b` U) & `_bareiss_swap_u3d2` (`207` Ir, `<=128b` D & `<=191b` U) Hensel exact swap-row updates (+`35` Ir/swap setup): B2 (`3/4->24/25`, matching `ht_orbit`) **`C_LAT_LLL=2^{28.13}>=293,356,496`**; boot (`11/40->9/10`, matching `boot_dp`) **`FIX_LLL=41B>=40,692,920,651`**, `sq220=1,256,299,175`; pair (`3/8->1/2->5/8->11/16->3/4`, live-verified) **`PAIR_SETUP=11.8M>=11,798,286`**.
- **1-Rung T2 Suyama-12 ECM:** `525` targets / `563,461` intervals (`min_iv_ratio=1.005288`), `tdiv20`, `ECM RAM<=601.97 MiB`.

## 5. `kernels_pt.s`: Patch-Stencil Tables, Theorems A–B & `C_LAT_EXC`

58 `//@seg` segments + `2^{55}/2^{56}` NTTs (`PRICE_HAND=38, PRICE_CAND=26, row=6, empty=32`). Incremental `pt_pair` (`pair_inc_init`/`pair_inc_bp`, `FEAT_LS64` `ld64b`/`st64b` 16-block computed-ladder bulk copy, `st64b` `.Lp_allempty`, computed-tail `.Lf_fill`, 3-unrolled `gen_neg`/`gen_pos`, fused-shift `BP_EXT` `bp_scan`) + outward early-exit `pt_e3_cell` + 8-word borrow-free packed `pt_e3_build` cut `PT_BUILD_IR` from `2^{30.50}` to `2^{29.39}` (`ht_run=5` `build_mean=593.16M`, `build_bound=632.12M=2^{29.236}`, all-16-seed max `701.24M=2^{29.385}<=2^{29.39}`, `0` count dev). **Theorem A:** C1+C3+level-3 property X -> zero missed points. **Theorem B:** F1 (`Q>=1000*753729`) + F2 (`fd_bounds.py` `Lg=63.5, R_a>=385`: `lemma_e min=+1.961>0`) -> `Q/T<=1.005`; exact ellipsoid DP (`I=9,000`) proves `exact_nodes_per_orbit_max=17,849`, `exact_level_work_ir=162,651,294<=2^{27.30}=C_LAT_EXC`. **Mutants:** `38/38` `t5` + `11/11` `pop` caught; `0/4,096` fail `0.50%` (max `0.430%`), stress `0.414%` (`10/4,096`, `0.06325<=0.064`), `pt_light_ok=True`.
