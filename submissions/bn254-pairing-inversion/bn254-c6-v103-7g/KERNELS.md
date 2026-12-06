# KERNELS.md: Scalar ARMv8.7-A +ls64 Kernels (`kernels_v32.s`, `kernels_pt.s`)

`.arch armv8.7-a+ls64`, GPRs `x0..x30` excl. `x18`, `simd=0`, `clang -arch arm64 -march=armv8.7-a+ls64 -mgeneral-regs-only -Wall -Wextra -Werror -c`: `0/0`. Every hot loop live-emulated (`0` errs, `isa_violations=0`).

## 1. Band-1, `448 KiB` `EMIT8`/`EMIT9` & `+ls64` Kernels

1. **Band-2 (`kernels_pt.s`, `kernels_v32.s`, `v20_lat_b2.py`, `pt_verify.py`):** `8 B` `a_tab`, `RTOWER 8/9`, `handoff3` (`PRICE_HAND=32`), `node_L2` (`22`, `bfxil`), `+ls64` FP `body_3` (`17`, PT L3 `59`), `body_4` (`75`, pinned regs preserved), `body_5..11` (`FP_CL=[24,71,67,95,74,72,70,68,66,64,62,95]`), 2-row `ld64b` (`PRICE_ROW=5`, `ROWDISP=5/4/6`), `pt_flush_sync` (`14`). 64-shell `448 KiB` `EMIT8` (`57,335` slots, `p_overflow=0`, `e8_owner_drain+e8_sync_apply` `4.0`/`25.25<=26.0`, `V_lo=2^{88.20}`). `EMIT9`: `e9_spill_push` (`17`) + `e9_owner_drain` (`1.27150<=1.272`/hit, `12,777` hits). `ht_pool.b85`: 16-seed max `5.9325<=5.933=C_LAT_LEAF` (`C_LAT_EMIT=4.673`, `0/4,096` fail `1.50%`, `PT_FB_EXC=0.050`, `PT_BUILD_IR=2^{27.19}`).
2. **Band-1 `[2^{19},2^{41})` (`C_LIST_B1=5.78`):** `256x b1_apply` (`1.251`), `C_B1_ROW=32.7`, `ld64b` `b1c_row` (`21.13<=21.15`, `p_cut=36`), `16x b1_row_sec` (`4.125<=4.13`), 2-lane `list_p1` (`3.2695`) + `32x list_b1_p2` (`2.5078`) = `5.7773<=5.78`. `u8_scale=0.325` (`wp_errs=0`).
3. **`+ls64` Scan/Bcast:** `init8_u8`/`scan8_u8` (`773/4096`); `init4_u8` (`10/256`) + `desc_scan8_u8` (`43/256`) = `53/256<=0.208=C_SCAN_ZERO`; `16x bcast_ls64` (`1.03125<=1.035`).

## 2. Live-Emulated `2^{53}` (`28.27`), `2^{55}` (`39.70`), `2^{56}` (`44.20`) NTT & `NTT2`

- **Signed-Shoup Radix-4 (`k<=53`, `kernels_v32.s`, `0` errs):** Negated `-w2,-w3` (`r4_4clamp_hoist_tw_x16=418`, `r4_noclamp_hoist_tw_x16=386`, `r4_s0_signed_x4=84`, `r2_s0_fwd/inv_ls64=13/29`) -> `<=28.265625<=28.27` Ir/`N log2 N`. `+ls64` 5-op `ntt_pwise_mont` (`6.0`), Garner `ntt2/3_crt_garner` (`47.5<=48` / `91.0<=91`).
- **`NTT2` (`AD`):** `NTT2_52_PRIMES=(1352820,1352670)*2^{40}+1` (`6.2p<2^{63}`, `L_f=51`, `F_0<=2^{63.9278}` B).
- **Unsigned `4p`/`[0,p)` (`k=54..56`, `kernels_pt.s`, `0` errs):** `NTT3_55=(116,69,57)*2^{55}+1` (`39.65625<=39.70`, `pwise=18`, `crt=133<=150`); `NTT3_56=(87,58,27)*2^{56}+1` (`53.15625` + 2x `4p` -> `44.15625<=44.20`, `crt=136<=150`).
- **Signed Radix-3/5 (`0` errs):** `R3_51/R5_51/R3_54`; `r3_shoup_signed=30` (`NTT2/3` `108/181`), `r5_shoup_signed=67` (`129/212`), unsigned `r3/r5_shoup_bfly` (`288/744`). `mul4_sb` (`105<=160`).

## 3. CRT Norms, `cios8`+`reg_bingcd8` (`26,400`), CRT SM, `LD64B` BW (`5.87`) & `G_2`/Ate

- **Norms:** `C_NORM_G=8,130>=8,122`, `C_NORM_F=16,660>=16,654`.
- **`cios8`+`reg_bingcd8` (`0` errs):** `723`/mul; `+ls64` `reg_bingcd8_io/done` (`12/1`) + `u'+v'=(u+v)/2` (`N_odd<=512`, `N_odd+N_even<=1024`, tight at `(2^{512}-1,2^{511})`) -> `HT=18,958` -> **`26,374<=26,400=C_SRT_G_LEAF`**; `F0_67_ON`.
- **CRT SM:** 24 quad + 12 lin mod `r^2` (`Bv(508)=1,685` -> `sm<=2^{65.512745118}` u). **Gram BW:** `bw=(384,24)`, `_seg_mont4_cios=162<=167`, `C_UNIT_5=5.87`, `c_tail_z6=364`. **`G_2`/Ate:** `[x]Q_0<=5,422,256`, Ate `<=40,297,005` Ir.

## 4. Descent Kernels, Multi-Stage Bareiss LLL & 1-Rung T2 ECM

- **Descent (`0` errs):** `desc_zero16` (`34/1024`), `_desc_bound_q2_line8` (`4.375+13.7/(0.709*sqrt(R))`), `desc_scan8_u8` (`43/256`), `desc_sieve_hit8` (`5.51<=5.99`), `seg_mont2/5_cios` (`47/286`).
- **Multi-Stage Bareiss LLL (`kernels_pt.s`, `fd_bounds.py`, `descent_bn254_v6.py`):** Exact Abel LP (`_bareiss_chk_sr_d1/d2=9/12`), `+ls64` `_bareiss_vec_sub2x2_{1..12}` (`10..86`), `_bareiss_div_knuth`, Möller-Granlund `_bareiss_div_u3d2_inv=49`/`u2d1_inv=20`, `_bareiss_swap_u2d1/u3d1/u3d1g2/u3d2f1/u3d2/u4d2=80/116/126/159/180/236`: B2 matching 7-stage **`C_LAT_LLL=2^{27.88}>=246,045,166`** (identical to `ht_orbit`); boot uncapped **`FIX_LLL=41B>=40,692,920,651`** (`P(Abort)===0`; `E[lll_ir]<=1.56B` under `H-EB3`); pair matching 8-stage **`PAIR_SETUP=8.417M>=8,416,539`**.
- **T2 ECM:** `525` targets / `563,461` intervals (`min_iv_ratio=1.005288`), `tdiv20`, `<=601.97 MiB`.

## 5. `kernels_pt.s`: PT Tables, Theorems A–B & `C_LAT_EXC`

59 `//@seg`s + `2^{55}/2^{56}` NTTs (`(CW=26,PB=28,CW3=24,EB=26)`, `REGBYTES=891,648` B, `PT_BUILD_IR=2^{27.19}>=2^{27.188}`). **Thm A:** C1+C3+L3 -> 0 misses. **Thm B:** F1+F2 (`lemma_e>=+1.961>0`) -> `Q/T<=1.015`. **Exact-Node 2-Cand Reduction (`exact_levels.py`, `fd_bounds.py`, `kernels_pt.s`, `0` errs):** For `B[k+1]>=T*B[k], J<=2^{38}`, `(S,r)=divmod(-a,B[k+1])` restricts `2^{38}c^2<=J*p` to `D in {S,S+1}` (plus `D=S-1 -> rem=0` iff `r=0, J=2^{38}, B[k+1]=T*B[k]`). Live `+ls64` `_exact_mac8x1=52`, `_exact_mul16x1=65`, `_exact_sq8=164`, `_exact_div1w=180/332` -> `1,940<=1,960=y` -> `36,994,784<=2^{25.15}=C_LAT_EXC`. **Mutants:** `38/38` `t5` + `11/11` `pop` caught; `pt_light_ok=True`.
