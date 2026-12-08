# KERNELS.md: Scalar ARMv8.7-A +ls64 Kernels (`kernels_v32.s`, `kernels_pt.s`)

All kernels live in `kernels_v32.s` and `kernels_pt.s` (`.arch armv8.7-a+ls64`, GPRs `x0..x30` excl. `x18`, `simd=0`, `clang -arch arm64 -march=armv8.7-a+ls64 -Wall -Wextra -c`: `0/0`). Every hot loop is parsed and live-emulated (`0` errs, `isa_violations=0`).

## 1. Band-1, `448 KiB` `EMIT8`/`EMIT9`, 2-Tier PT & `+ls64` Kernels

1. **Band-2 (`kernels_pt.s`, `kernels_v32.s`, `v20_lat_b2.py`, `pt_verify.py`):**
   - `8 B` `a_tab`, `RTOWER 8/9`, `handoff3` (`PRICE_HAND=32`), `node_L2` (`22`, `PRICE_CAND=23`, `bfxil`), `+ls64` FP `body_3` (`17`, PT L3 `59`), `body_4` (`75`, pinned regs preserved), `body_5..11` (`FP_CL=[24,71,67,95,74,72,70,68,66,64,62,95]`), 2-row `ld64b` dispatch (`PRICE_ROW=5`, `ROWDISP=5/4/6`), `pt_flush_sync` (`14` Ir -> `e9_spill_push`).
   - **64-Shell `448 KiB` `EMIT8` (`p in [2^{41},2^{64}]`, `R_A_MAX=330`):** `57,335` slots (`E_0<=2^{63.0288}` B); 7-stage `24/25` Bareiss LLL + `M_s=3*M_gs_ell_K(24)` certifies `p_overflow=0` (`G in {64..16376}`); `e8_owner_drain`+`e8_sync_apply` (`4.0` empty, `25.25<=26.0` Ir/flush); `D(O)=p*J_fix/V_lo+26/G` (`V_lo=2^{84.50}<V_reg`, `>1.02` -> `EMIT9`).
   - **2-Tier PT (`PT_SPLIT=2^{62}`, `DELTA=2.50%`), `EMIT9` & `ht_pool.b85`:** Tier-A (`p<2^{62}`): `(26,28,24,26)` gate `1.50%` (`maxA=1.28%`, `PT_BUILD_IR=2^{27.35}>=2^{27.236}`). Tier-B (`[2^{62},2^{64}]`): `(26,30,24,28)` gate `2.50%` (`maxB=1.74%`, `PT_BUILD_IR_B=2^{25.05}>=2^{25.023}`). `EMIT9` `e9_spill_push` (`17` Ir) + `e9_owner_drain` (`apply_page` `5,148` + `19.17` amortized -> **`1.27150<=1.272` Ir/hit**, `hooks_used=0`). 16-run/4,096-orbit **`pooled_bound<=6.0946<=6.100=C_LAT_LEAF`** across all 16 `ht_run=1..16` (`ht_run=5`: `pooled_bound=6.0693`, live replay `0` errs, `C_LAT_EMIT=4.840`, `0/4,096` fallbacks, stress `(1.22%,1.72%)` `5/4,096` `0.04790<=0.050=PT_FB_EXC`).
2. **Band-1 (`[2^{19},2^{41})`, `C_LIST_B1=5.78`):** `N_L=2^{27}`, disjoint VA, `256x b1_apply` (`1.251`), `C_B1_ROW=32.7`, 2-row `ld64b`/`st64b` `b1c_row`/`b1c_apply` (`21.13<=21.15=C_B1C_ROW`, `p_cut=36`), `16x b1_row_sec` (`4.125<=4.13`), 2-lane `list_p1` (`3.2695<=3.28`) + `32x list_b1_p2` (`2.5078`) = `5.7773<=5.78` (`P_B1_SPLIT=31`). `u8_scale=0.325` (`wp_errs=0`).
3. **Scan & Broadcast:** `init8_u8`/`scan8_u8` (`773/4096=C_SCAN_G8`); `init4_u8` (`10/256`) + `desc_scan8_u8` (`43/256`) = `53/256<=0.208=C_SCAN_ZERO`; `16x bcast_ls64` (`1.03125<=1.035` Ir/16B).

## 2. Live-Emulated `2^{53}` (`26.87`), `2^{55}` (`39.70`), `2^{56}` (`44.20`) NTT & 2-Stage `F_0`

- **Signed-Shoup Radix-4 (`k<=53`, `kernels_v32.s`, `0` errs):** `ld64b`/`st64b` 2-stage butterfly (`r4_4clamp_hoist_tw_x16=398`, `r4_noclamp_hoist_tw_x16=366`, `x8=200/184`, `s0=84/13/29`) -> `<=26.865<=26.87` Ir/`(N log2 N)` for `B in [5..53]`; `ntt_pwise_mont` (`6.0`), Garner `ntt2/3_crt_garner` (`47.5<=48` / `91.0<=91`).
- **Extended `NTT2` & 2-Stage `F_0` (`F2_STAGE_ON=True`):** `NTT2_52_PRIMES=(1352820,1352670)*2^{40}+1`; Stage-1 (`p<=2^{62}`, `L_1=50`) + `2` Stage-2 batches (`(2^{62},2^{64}]`, `L_2=51`, `F2_CAP=198`) -> **`F_0<=2^{63.2924}` B `<2^{64}` B**.
- **Unsigned Harvey `4p`/`1p` (`k=54..56`, `kernels_pt.s`, `0` errs):** `NTT3_55` (`39.65625<=39.70`, Garner `133<=150`), `NTT3_56` (`44.15625<=44.20`, Garner `136<=150`); radix-3/5 `r3_shoup_signed` (`30`, lin `108/181`), `r5_shoup_signed` (`67`, lin `129/212`), `R3_54` (`39.7, lin=250>=241`), unsigned `r3/r5` (`288/744`). `mul4_sb` (`105<=160`), `L_g=8`, `c_leaf=26,400`.

## 3. CRT Norms, `cios8`+`reg_bingcd8` (`26,400`), CRT SM, `LD64B` BW (`5.87`) & `G_T` Verification

- **CRT norms:** `C_NORM_G=8,130>=8,122`, `C_NORM_F=16,660>=16,654`. **`cios8`+`reg_bingcd8`:** `723` insns/mul; `u'+v'=(u+v)/2` (`N_odd<=512`) -> `26,374<=26,400=C_SRT_G_LEAF`; `F0_67_ON`.
- **CRT SM:** 24 quad (`508`b) + 12 lin (`254`b) mod `r^2` (`DESC.Bv(508)[0]=1,685`) -> **`sm<=2^{63.492370830}` u**.
- **`LD64B` Gram BW (`bw=(256,32)`, `LA_MONT4_IR=167>=162`):** `5.8688<=5.87=C_UNIT_5`, `c_tail_z6=364>=357.34`. **`G_T` verify (`MONT5=286`):** `<=2^{11.000001000}` u.

## 4. Descent Kernels, Multi-Stage Bareiss LLL & 1-Rung T2 ECM

- **Descent kernels (`0` errs):** `desc_zero16` (`34/1024`), Citardauq `_desc_bound_q2_line8` (`0.21875+148/(0.7087*R)`, exact 12D half-ball chord `>=0.70871*R`), **exact `K=64` 6D+6D `B_1` descent sieving (`fd_bounds.py::verify_desc_b1_6d6d`)** with bit-exact 36-bit Kronecker 5D/6D lattice counts `(c6, T6, T5)` charging conservative `448` Ir/row 5D setup and reusing `C_LIST_B1=5.78`/`C_B1C_ROW=21.15`/`C_HIT_LO=1.251` (`414` live hits checked in `default`, `116/116` radii exact & `25,880` live hits in `part="kernels"`, `0` errs, `max_stor<=2^{76.14}` B, `<=289,727<2^{27}` list nodes), `desc_scan8_u8` (`43/256`), `desc_sieve_hit8` (`5.51<=6.150=C_LAT_LEAF+PT_FB_EXC=SIEVE_HIT`), `seg_mont2/5_cios` (`47/286`).
- **Multi-Stage Bareiss 12D LLL:** Exact Abel-summation LP (`swap_back_sr_updates==0`, `_bareiss_chk_sr_d1/d2` `9/12`, `+ls64` `_bareiss_vec_sub2x2_{1..12}`, `_bareiss_div_u3d2_inv=49`, `_u2d1_inv=20`, Hensel swaps `80..236`): B2 7-stage `24/25` (`p<=2^{64}`) deterministic WC **`C_LAT_LLL=2^{27.89}=248,735,445>=247,620,586`**; boot uncapped **`FIX_LLL=41B>=40,692,920,651`** (`P(Abort)===0`, `H-EB3` `E[lll_ir]<=1.56B`, `4,096` runs `mean=1.0561B, max=1.108733B`); pair 8-stage **`PAIR_SETUP=8.417M>=8,416,539`**.
- **1-Rung T2 Suyama-12 ECM:** `1,001` targets / `1,031,477` intervals (`min_iv_ratio=1.005403`), `tdiv20`, `ECM RAM<=601.97 MiB`.

## 5. `kernels_pt.s`: 2-Tier PT, Theorems A–B & Deterministic `C_LAT_EXC`

59 `//@seg` segments + `2^{55}/2^{56}` NTTs (`PT_SPLIT=2^{62}`, Tier-A `(26,28,24,26)`, Tier-B `(26,30,24,28)`, `PRICE_HAND=32, CAND=23, ROW=5, empty=28`, `REGBYTES=891,648` B). Incremental `pt_pair`+`pt_e3_build` -> **`PT_BUILD_IR=2^{27.35}>=2^{27.236}`**, **`PT_BUILD_IR_B=2^{25.05}>=2^{25.023}`** (`0` dev). **Thms A–B:** C1+C3+L3 -> 0 misses; F1+F2 (`lemma_e k=0,1,2`: `[+22.742,+12.157,+0.584]>0`) -> `Q/T<=1.015`. **Deterministic Exact-Node DP (`exact_levels.py`, `fd_bounds.py`, `0` errs):** For `p^2<=2^{128}`, `R_a=313.44<R_A_MAX=330<389.00`, `24/25` Bareiss (`P=71/100`), `<=17,849` exact nodes/orbit at `1,940<=1,960=y` Ir (`_exact_mac8x1=52`, `_mul16x1=65`, `_sq8=164`, `_div1w=180/332`) -> **`36,994,334<=37,230,973=2^{25.15}=C_LAT_EXC`**. **Mutants:** `38/38` `t5` + `11/11` `pop` caught; `0/4,096` fail `(1.50%,2.50%)`, stress `(1.22%,1.72%)` `5/4,096` (`0.04790<=0.050`), `pt_light_ok=pt_full_ok=True`.
