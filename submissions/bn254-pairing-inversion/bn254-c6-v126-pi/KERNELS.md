# KERNELS.md: Scalar ARMv8.7-A `+ls64` Kernels (`kernels_v32.s`, `kernels_pt.s`, `kernels_desc.s`)

All kernels live in `kernels_v32.s`, `kernels_pt.s`, and `kernels_desc.s` (`.arch armv8.7-a+ls64`, GPRs `x0..x30` excl. `x18`, `simd=0`, `clang -arch arm64 -march=armv8.7-a+ls64 -mgeneral-regs-only -Wall -Wextra -Werror -c`: `0/0`). Every hot loop is parsed and live-emulated (`0` errs, `isa_violations=0`).

## 1. Stage-2 Band-1, `1,088 KiB` `EMIT8`/`EMIT9`, 2-Tier PT & `+ls64` Kernels

1. **Band-2 (`kernels_pt.s`, `kernels_v32.s`, `v20_lat_b2.py`, `pt_verify.py`):** `8 B` `a_tab`, `RTOWER 8/9`, `handoff3` (`PRICE_HAND=32`), `node_L2` (`22`, `PRICE_CAND=23`, `bfxil`), `+ls64` FP `body_3` (`17`, PT L3 `59`), `body_4` (`75`), `body_5..11` (`FP_CL=[24,71,67,95,74,72,70,68,66,64,62,95]`), 2-row `ld64b` dispatch (`PRICE_ROW=5`, `ROWDISP=5/4/6`), `pt_flush_sync` (`14` Ir -> `e9_spill_push`).
   - **64-Shell `1,088 KiB` `EMIT8` (`p in [2^{40},2^{64}]`, `R_A_MAX=R_enum=J_lemE=364`):** `139,255` slots/owner (`E_0<=2^{63.9131}` B); 14-stage `15/16` Bareiss LLL + `M_s=3*M_gs_ell_K(24)` (`cap=69,627`) certifies `p_overflow=0` (`G in {64..32760}`); `e8_owner_drain`+`e8_sync_apply` (`4.0` empty, `25.25<=26.0` Ir/flush); `D(O)=p*J_fix/V_lo+26/G` (`V_lo=2^{85.05}<V_reg=2^{85.1298}`, `>1.02` -> `EMIT9`).
   - **2-Tier PT (`PT_SPLIT=2^{60}`, `DELTA=2.50%`, `D3=40 ppm`), `EMIT9` & `ht_pool.b85`:** Tier-A (`p<2^{60}`): `(26,28,24,26)` gate `1.50%` (`0/4,096` fail even at `1.25%`, `PT_BUILD_IR=2^{27.57}>=2^{27.370}`, `PT_ROWS=1.014, PT_CANDS=1.035, PT_EXTRA=0.011`). Tier-B (`[2^{60},2^{64}]`): `(26,30,24,28)` gate `2.50%` (`maxB=1.83%`, `PT_BUILD_IR_B=2^{25.16}>=2^{25.101}`, `PT_ROWS_B=1.050, PT_CANDS_B=1.095, PT_EXTRA_B=0.042`). `PT_CERT_IR=65,536>=33,068`. `EMIT9` `e9_flush_wrap`/`e9_spill_push` (`15`+`17`) + `e9_owner_drain` (`5,148` body + `9.82` amort.) -> **`1.26921<=1.272` Ir/hit** (`hooks_used=0`). Default `ht_run=5` **`pooled_bound=6.1754<=6.195=C_LAT_LEAF`** (`<=6.1936` across `16/16` replays, `C_LAT_EMIT=4.935`, `0` errs, stress `8/4,096` `0.06471<=0.065=PT_FB_EXC`).
2. **Band-1 (`[2^{19},2^{40})`, `C_LIST_B1=5.78`):** `N_L=2^{27}`, disjoint VA, `256x b1_apply` (`1.251`), `C_B1_ROW=32.7`, 2-row `ld64b`/`st64b` `b1c_row`/`b1c_apply` (`21.13<=21.15`), `16x b1_row_sec` (`4.125<=4.13`), 2-lane `list_p1` (`3.2695<=3.28`) + `32x list_b1_p2` (`2.5078`) = `5.7773<=5.78` (`P_B1_SPLIT=31, p_cut=35`). `u8_scale=0.325` (`wp_errs=0`).
3. **Scan & Broadcast:** `init8_u8`/`scan8_u8` (`773/4096`); `init4_u8` (`10/256`) + `desc_scan8_u8` (`43/256`) = `53/256<=0.208=C_SCAN_ZERO`; `16x bcast_ls64` (`1.03125<=1.035` Ir/16B).

## 2. Live-Emulated `2^{53}` (`26.87`), `2^{55}` (`39.70`), `2^{56}` (`44.20`) NTT & Single-Batch Stage-2 `F_0`

- **Signed-Shoup Radix-4 (`k<=53`, `kernels_v32.s`, `0` errs):** `ld64b`/`st64b` 2-stage butterfly (`r4_4clamp_hoist_tw_x16=398`, `r4_noclamp_hoist_tw_x16=366`) -> `<=26.865<=26.87` Ir/`(N log2 N)` (`B in [5..53]`); `ntt_pwise_mont` (`6.0`), Garner `47.5<=48` / `91.0<=91`.
- **Extended `NTT2` & 2-Stage `F_0` (`F2_STAGE_ON=True`):** `NTT2_52_PRIMES=(1352820,1352670)*2^{40}+1`; Stage-1 (`p<=2^{62}`, `L_1=50`) + **`F2_KS2=1`** single Stage-2 batch (`(2^{62},2^{64}]`, `L_2=51`, `F2_CAP=198`) -> **`F_0<=2^{63.3793}` B `<2^{64}` B**.
- **Unsigned Harvey `4p`/`1p` (`k=54..56`, `kernels_pt.s`, `0` errs):** `NTT3_55` (`39.65625<=39.70`), `NTT3_56` (`44.15625<=44.20`); radix-3/5 `r3/r5_shoup_signed` (`30/67`), `R3_54` (`39.7`), `mul4_sb` (`105<=160`), `L_g=8`, `c_leaf=26,400`.

## 3. CRT Norms, `cios8`+`reg_bingcd8` (`26,400`), CRT SM, `LD64B` BW (`5.87`) & `G_T` Verification

- **CRT norms:** `C_NORM_G=8,130>=8,122`, `C_NORM_F=16,660>=16,654`. **`cios8`+`reg_bingcd8`:** `723` insns/mul; `N_odd<=512` -> `26,374<=26,400=C_SRT_G_LEAF`; `F0_67_ON`.
- **CRT SM:** 24 quad (`508`b) + 12 lin (`254`b) mod `r^2` (`DESC.Bv(508)[0]=1,685`) -> **`sm<=2^{63.864344731}` u**.
- **`LD64B` Gram BW (`bw=(256,32)`, `LA_MONT4_IR=167>=162`):** `5.8688<=5.87=C_UNIT_5`, `c_tail_z6=364>=357.34`. **`G_T` verify (`MONT5=286`):** `<=2^{11.000001001}` u.

## 4. Upgraded Stage-4 FP-DFS (`kernels_desc.s`), `+ls64 _bareiss_swap_gen`, Flow-Exact Bareiss LLL & ECM

- **Upgraded Wheel-Free Stage-4 Band-2 FP-DFS (`kernels_desc.s`, `verify_desc_fp_kernels`, `0` errs):** Eliminates Stage-2 `F_3` wheel transitions at `lv=11..0`, uses scalar ARMv8.0-A `extr` for `fc`, stores `dN0=N0-NW0` at `[sp,#504]`, pins `D2` in `x22` across `.Lde_2/.Ldk0_top/.Ldt_2`, falls through `.Ldk0_back -> .Ldt_2 -> .Ldt_3` (`untagged_non_ret=0`, eliminating `d_k1_exit`), uses 3 `+ls64 ld64b` loads in `d_body_2`, reloads `(x13,x30,x15)` in `d_body_3`, and dispatches level-0 chords via a 256-entry jump table (`O_0-H_0<=210<256` for `R<=104`). Live-emulated in `pt_verify.AU` (`no_x18_no_simd=True`, `pinned_regs_ok=True`, unbroken chained `.Lde_4->.Lde_3->.Lde_2->.Ldk0_top->.Ld_done` `chain_4to0_ir=175` from poisoned scratch regs, `0` errs): **`df_fp_cl=[19,47,51,74,53,51,49,47,45,43,41,41]`**, early-reject **`df_fpr_cl=[8,14,20,19..19]`** (`d_body_ir=[68,44,43,4,20,7]`, `d_rej_ir=[13,13,10,8,17]`), `1,960` Ir/exact-node, `leaf=8.30>=8.272`, `+18` Ir/128-hit chunk, unchanged **`SIEVE_HIT=40.0`** (`part="desc_b2"`, `+16.6%..+39.1%` worst-case 10-seed full-`3-SE` cushion).
- **Other Descent Kernels (`0` errs):** `desc_zero16` (`34/1024`), Citardauq `_desc_bound_q2_line8` (`0.21875+148/(0.7087*R)`), **exact `K=64` 6D+6D `B_1` descent (`_D1_ROW_IR=152`, `part="d1"`)** (`116/116` radii exact, `25,880` live hits `0` errs, max LHS/RHS `0.995811<=1.0` at `R=4`, DFS `12/24/31<=14/25/32`, builder `12+7A+4sqrt(A)<=8(A+1)+64`), `desc_scan8_u8` (`43/256`), `seg_mont2/5_cios` (`47/286`).
- **Generic `+ls64` Bareiss Swap (`_bareiss_swap_gen`, `0` errs) & Flow-Exact Bareiss 12D LLL:** `ld64b` 8x/`ldp` 4x/2x/1x (`6.00` Ir/limb) + Hensel division mod `2^{64L}`, live-emulated across `(4,3)..(58,53)` (`max_ir=94,261`, `0` errs). Flow conservation (`N_v(k)=1+S(k)+S(k+1)`, `swap_back_sr_updates===0`) + Hermite `gamma_1..8`:
  - Stage-2 B2 **14-stage `15/16`** (`p<=2^{64}`): **`108,829,619<=109,018,671<2^{26.70}=C_LAT_LLL`**.
  - Stage-4 B2 **11-stage `7/8`** (`9/32->7/8`, `p<2^{59}`): **`10,304,370<=2^{23.30}`** (incl. `51,190` Ir pullback/Q32 setup) + **`DFS_FIXED=13M`** = **`PAIR_SETUP=23.35M`**.
  - Boot uncapped `11/40->9/10` (`P(Abort)===0`, `E_min=753,729*c`): **`FIX_LLL=41B>=40,692,920,651`** (`28,998,985,006` under `_bareiss_swap_gen`), `H-EB3` **`C_LLL_EB=1.56B`**.
- **1-Rung T2 Suyama-12 ECM:** `tdiv20`, `ECM RAM<=601.97 MiB`.

## 5. `kernels_pt.s`: 2-Tier PT, Theorems A–B & Deterministic `E_min` `C_LAT_EXC`

59 `//@seg` segments + `2^{55}/2^{56}` NTTs (`PT_SPLIT=2^{60}`, Tier-A `(26,28,24,26)`, Tier-B `(26,30,24,28)`, `REGBYTES=891,648` B). `PT_BUILD_IR=2^{27.57}`, `PT_BUILD_IR_B=2^{25.16}` (`16/16` replays pass, `0` dev). **Thms A–B:** C1+C3+L3 -> `0` misses; `lemma_e k=0,1,2`: `[+18.186,+9.703,+0.139]>0`, `delta1=39.002 ppm<=40 ppm=D3`. **Exact-Node DP (`exact_levels.py`, `fd_bounds.py`):** `_v_g6_min()=753,729` gives `E_min=2,764*753,729=2,083,306,956` (`<=54` ramified ideals in `misc`); `15/16` Bareiss eliminates `k=2`, leaving `<=27,939` exact nodes (`1,940<=1,960` Ir) -> **`57,835,776<=58,018,111<2^{25.79}=C_LAT_EXC`**. **Mutants:** `38/38` `t5` + `11/11` `pop` caught.
