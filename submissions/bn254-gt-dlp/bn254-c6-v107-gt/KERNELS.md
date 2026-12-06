# KERNELS.md: Scalar ARMv8.7-A +ls64 Kernels (`kernels_v32.s`, `kernels_pt.s`)

All kernels live in `kernels_v32.s` and `kernels_pt.s` (`.arch armv8.7-a+ls64`, GPRs `x0..x30` excl. `x18`, `simd=0`, `clang -arch arm64 -march=armv8.7-a+ls64 -mgeneral-regs-only -Wall -Wextra -Werror`: `0/0`). Hot loops are parsed & live-emulated (`0` errs, `isa_violations=0`).

## 1. Band-1, All-64-Shell `448 KiB` `EMIT8`/`EMIT9` & `+ls64` Kernels

1. **`EMIT8`/`EMIT9` Band-2 (`kernels_pt.s`, `kernels_v32.s`, `v20_lat_b2.py`, `pt_verify.py`):** In-place `8 B` `a_tab`, `RTOWER 8/9`, `handoff3` (`PRICE_HAND=32`), `node_L2` (`22`, `PRICE_CAND=23`, `bfxil`), `+ls64` FP `body_3=17`/`body_4=75` (`FP_CL=[24,71,67,95,74,72,70,68,66,64,62,95]`, pinned PT regs preserved), 2-row `ld64b` pair dispatch (`PRICE_ROW=5`, `ROWDISP=5/4/6`), `pt_flush_sync` (`14` Ir -> `e9_spill_push`). All-64-shell `448 KiB` `EMIT8` (`E8_INNER_SHELLS=64`, `R_A_MAX=410`, `57,335` slots/owner, `E_0<=2^{63.9505}` B, `e8_owner_drain+e8_sync_apply` `4.0` empty / `25.25<=26.0` Ir/flush; `V_lo=2^{88.20}`, `D(O)>1.02` -> `EMIT9`). `EMIT9` (`(CW=26,PB=28,CW3=24,EB=26)`, `DELTA=1.50%`): `e9_spill_push` (`17`) + `e9_owner_drain` (`5,148` + `19.17`) -> `1.27150<=1.272` Ir/hit (`verify_dist_handoff`: `0` hooks, `12,777` hits). Max 16-seed `5.9325<=5.933=C_LAT_LEAF` (`C_LAT_EMIT=4.673`, `0/4,096` fallbacks, `PT_FB_EXC=0.050`, `PT_BUILD_IR=2^{27.19}`).
2. **Band-1 (`[2^{19},2^{41})`, `C_LIST_B1=5.78`):** `N_L=2^{27}`, disjoint VA, `256x b1_apply` (`1.251`), `C_B1_ROW=32.7`, 2-row `ld64b`/`st64b` `b1c_row`/`b1c_apply` (`21.13<=21.15`, `p_cut=36`), 16x `b1_row_sec` (`4.125<=4.13`), 2-lane `list_p1` (`3.2695<=3.28`) + `32x list_b1_p2` (`2.5078`) = `5.7773<=5.78` (`P_B1_SPLIT=31`). `u8_scale=0.325` (`wp_errs=0`).
3. **Scan/Zero/Broadcast:** `init8_u8`/`scan8_u8` (`773/4096=0.188721`), `init4_u8` (`10/256`) + `desc_scan8_u8` (`43/256`) = `53/256<=0.208=C_SCAN_ZERO`; `16x bcast_ls64` (`1.03125<=1.035` Ir/16B).

## 2. Live-Emulated `+ls64` Sign-Cancelled Radix-8 `sqrt(2)` NTT, Multi-Tier Primes & `NTT2`

- **`+ls64` Sign-Cancelled Radix-8 `sqrt(2)` (`kernels_v32.s`, `fd_bounds.py::verify_ntt_r8_tiers`, `0` errs):** `w_8=s(1+J), w_8^3=s(-1+J)` (`s=1/sqrt(2) mod p`) cuts DFT-8 to 11 Shoup mults; negated twiddles `(-w_4,-w_6,-w_5,-w_7,-s)` cancel `+0.5p` `smulh` bias. Live-emulated (`0` errs): `r8_clamp_hoist_tw_x16=1,123` (`26.3203` Ir/bit) & `r8_noclamp_hoist_tw_x16=1,087` (`25.4766` Ir/bit, `x30=sp+192`).
- **Four Proved Prime Tiers (`NTT_R8_TIERS_ON=True`):** (1) `NTT3_48_SMALL` (`(113,107,99)*15*2^{48}+1`, `prod=2^{175.91}>2^{175}`): `1cl+2nc` r8 `<=14.87p<19.33p` -> `26.1827<=26.20` (`B in [14..48]`); (2) `NTT3_PRIMES`/`NTT2_52` (`B>=14`): all-clamp r8 `<=5.75p<6.20p` -> `26.5148<=26.52` (`B<14` r4 `26.87/29.85/30.5`); (3) `NTT3_55_CLAMP` (`(69,57,54)*2^{55}+1`, `3*2^{55}|(p-1)`, `prod=2^{182.696}>2^{182.585}`): all-clamp r4 `<=3.49p` & r3 `<=3.67p<3.71p` -> **`27.8826<=27.90`**, lin `91/181` (replacing `39.7`, `150/250`); (4) `k=56` (`(87,58,27)*2^{56}+1`): `44.156<=44.20`, lin `150`. `ntt_pwise_mont=6.0`, Garner `48/91`, `r3/r5_shoup_signed=30/67`, `mul4_sb=105`, `L_g=8`, `L_f=51` (`F_0<=2^{63.9278}` B, `c_leaf=26,400`).

## 3. CRT Norms, `cios8`+`reg_bingcd8`, CRT SM, `LD64B` BW & `G_T` Verify

- `C_NORM_G=8,130>=8,122`, `C_NORM_F=16,660>=16,654`; `cios8` (`723`) + `+ls64` `reg_bingcd8` (`u'+v'=(u+v)/2`, `N_odd<=512`) -> `26,374<=26,400=C_SRT_G_LEAF`; `F0_67_ON`.
- CRT SM mod `r^2`: 24 quad (`508`b) + 12 lin (`254`b), `DESC.Bv(508)[0]=1,685` -> `sm<=2^{65.512745118}` u.
- `LD64B` Gram BW (`bw=(384,24)`, `_seg_mont4_cios=162<=167=LA_MONT4_IR`): `C_UNIT_5=5.87`, `c_tail_z6=364`.
- `G_T` verify (`MONT5=286`): `g^x==z` `<=14,389,100` Ir `<<40,297,005` Ir `<2^{11.000001000}` u (`z==1 -> x=0` `O(1)`).

## 4. Descent Kernels, General-Limb `+ls64` Bareiss LLL, PT Theorems & `C_LAT_EXC`

- **Descent (`0` errs):** `desc_zero16` (`34/1024`), Citardauq `_desc_bound_q2_line8` + 12D chord length (`0.21875+148/(0.7087*R)`), `desc_scan8_u8` (`43/256`), `desc_sieve_hit8` (`5.51<=5.99=SIEVE_HIT`), `seg_mont2/5_cios` (`47/286`), 1-rung T2 Suyama-12 ECM (`525` targets, `min_iv_ratio=1.005288`, `tdiv20`, `<=601.97 MiB`).
- **Multi-Stage & General-Limb `+ls64` Bareiss 12D LLL (`kernels_v32.s`, `kernels_pt.s`, `fd_bounds.py::verify_bareiss_ls64`, `0` errs):** `_bareiss_{submul8,addmul8}_ls64` (`49*(n//8)+11*(n%8)+7` Ir) & `_bareiss_add8_ls64` (`23*(n//8)+8*(n%8)+8` Ir, verified `n in {1..58}` incl. max borrow/carry) + Abel-LP small-limb kernels (`_bareiss_vec_sub2x2`, `_div_u3d2/u2d1_inv`, `_swap_u*`) prove: B2 7-stage **`C_LAT_LLL=2^{27.88}>=245,431,747`**; pair 8-stage **`PAIR_SETUP=8.417M>=8,416,539`**; boot uncapped `11/40->9/10` **`FIX_LLL=35.8B>=35,743,665,310`** (`2^{35.06}`, `P(Abort)===0`) and `H-EB3` **`C_LLL_EB=1.50B>=1,494,443,425`**.
- **PT & Exact-Node DP (`kernels_pt.s`, `exact_levels.py`, `fd_bounds.py`):** 59 segments (`REGBYTES=891,648` B, `PT_BUILD_IR=2^{27.19}`); Thm A (zero missed), Thm B (`Q/T<=1.015`, `lemma_e min=+1.961`); 2-cand DP `_exact_{mac8x1,mul16x1,sq8,div1w}` (`52/65/164/180/332`) -> `36,994,784<=2^{25.15}=C_LAT_EXC`; `38/38` `t5` + `11/11` `pop` mutants caught.
