# KERNELS.md: Scalar ARMv8.7-A +ls64 Kernels (`kernels_v32.s`, `kernels_pt.s`)

All kernels live in `kernels_v32.s` and `kernels_pt.s` (`.arch armv8.7-a+ls64`, GPRs `x0..x30` excl. `x18`, `simd=0`, `clang -arch arm64 -march=armv8.7-a+ls64 -mgeneral-regs-only -Wall -Wextra -Werror -c`: `0/0`). Every hot loop is parsed and live-emulated (`0` errs, `isa_violations=0`).

## 1. Band-1, All-64-Shell `448 KiB` `EMIT8`/`EMIT9` & `+ls64` Kernels

1. **`EMIT8`/`EMIT9` Band-2 (`kernels_pt.s`, `kernels_v32.s`, `v20_lat_b2.py`, `pt_verify.py`):** In-place `8 B` `a_tab`, `RTOWER 8/9`, `handoff3` (`PRICE_HAND=32`, `10/2/14`, orbit-init `FR_L3PIN`), `node_L2` (`22`, `PRICE_CAND=23`, `bfxil`), `+ls64` FP `body_3` (`17`, PT L3 `59`), `body_4` (`75`, `FP_CL[3]=95`, pinned PT regs `x16,17,26..29` preserved), `body_5..11` (`FP_CL=[24,71,67,95,74,72,70,68,66,64,62,95]`), 2-row `ld64b` pair dispatch (`PRICE_ROW=5`, `ROWDISP=5/4/6`), `pt_flush_sync` (`14` Ir -> `e9_spill_push`).
   - **All-64-Shell `448 KiB` `EMIT8` (`p in [2^{41},2^{63.5}]`):** `57,335` slots/shell (`E_0<=2^{63.9505}` B). 7-stage Bareiss LLL + `M_s=3*M_gs_ell_K(24)` certifies `p_overflow=0` for `G in {64..16376}`; each `C[a]` runs `e8_owner_drain+e8_sync_apply` in private VA (`4.0` Ir empty; `25.25<=26.0` Ir/flush worst-case 7-hit tail, `STORAGE.md` §2). `D(O)=p*J_fix/V_lo+26/G` (`V_lo=2^{88.20}<V_reg`, `D(O)>1.02` -> `EMIT9`).
   - **`EMIT9` & `ht_pool.b85` (`(CW=26,PB=28,CW3=24,EB=26)`, `DELTA=1.50%`):** `e9_spill_push` (`17` Ir) + `e9_owner_drain` (`1.27150<=1.272` Ir/hit, `verify_dist_handoff` `hooks_used=0`, `12,777` hits). Max 16-seed `5.9325<=5.933=C_LAT_LEAF` (`C_LAT_EMIT=4.673`, `0` errs, `0/4,096` fallbacks, `PT_FB_EXC=0.050>=0.04981`, `PT_BUILD_IR=2^{27.19}>=2^{27.188}`).
2. **Direct-Apply `256x` Band-1 (`[2^{19},2^{41})`, `C_LIST_B1=5.78`):** `N_L=2^{27}`, disjoint VA, `256x b1_apply` (`1.251`), `C_B1_ROW=32.7`, 2-row `ld64b`/`st64b` `b1c_row`/`b1c_apply` (`21.13<=21.15=C_B1C_ROW`, `p_cut=36`), 16x `b1_row_sec` (`4.125<=4.13`), 2-lane `list_p1` (`3.2695<=3.28`) + `32x list_b1_p2` (`2.5078`) = `5.7773<=5.78` (`P_B1_SPLIT=31`). `u8_scale=0.325` (`wp_errs=0`).
3. **`+ls64` Scan/Zero & Broadcast:** `init8_u8`/`scan8_u8` `773/4096=0.188721=C_SCAN_G8`; `init4_u8` (`10/256`) + `desc_scan8_u8` (`43/256`) = `53/256<=0.208=C_SCAN_ZERO`; `16x bcast_ls64` (`1.03125<=1.035` Ir/16B).

## 2. Live-Emulated `+ls64` Sign-Cancelled R8 4-Tier NTT (`26.20/26.52/27.90/44.20`) & `NTT2`

- **`+ls64` Sign-Cancelled Radix-8 `sqrt(2)` 4-Tier NTT (`kernels_v32.s`, `verify_ntt_r8_tiers`, `0` errs):** `r8_clamp_hoist_tw_x16=1,123`, `r8_noclamp_hoist_tw_x16=1,087` paired with `+ls64` 2-stage radix-4 (`398/366/200/184`): `26.1827<=26.20` (`k<=48`, `1695/1605/1485*2^{48}+1`), `26.5148<=26.52` (`k<=53`), `27.8826<=27.90` (`k=54,55`, `69/57/54*2^{55}+1`), `44.15625<=44.20` (`k=56`, `87/58/27*2^{56}+1`), unsigned linear caps `150/250`, signed `ntt_pwise_mont` (`6.0`), Garner CRT (`47.5<=48`/`91.0<=91`), radix-3/5 `r3_shoup_signed` (`30`) & `r5_shoup_signed` (`67`). `NTT2_52_PRIMES=(1352820,1352670)*2^{40}+1`, `mul4_sb` (`105<=160`), `L_g=8`, `L_f=51` (`F_0<=2^{63.9278}` B, `c_leaf=26,400`).

## 3. CRT Norms, `cios8`+`reg_bingcd8` (`26,400`), CRT SM, `LD64B` BW (`5.87`) & `G_T` Verify

- **CRT norms:** `C_NORM_G=8,130>=8,122`, `C_NORM_F=16,660>=16,654`.
- **`cios8`+`reg_bingcd8` (`0` errs):** `723` insns/mul; `reg_bingcd8_io/done` (`12/1`) + odd-odd `u'+v'=(u+v)/2` (`N_odd<=512`, `N_odd+N_even<=1024`) -> `26,374<=26,400=C_SRT_G_LEAF`; `F0_67_ON`.
- **CRT SM (`verify_crt_sm_r2`):** 24 quad (`508`b) + 12 lin (`254`b) mod `r^2`; `DESC.Bv(508)[0]=1,685` Ir -> `sm<=2^{65.512745118}` u.
- **`LD64B` Gram BW (`bw=(384,24)`, `_seg_mont4_cios=162<=167`):** `5.8688<=5.87=C_UNIT_5`, `c_tail_z6=364>=357.34`.
- **`G_T` Verify (`MONT5=286`):** `g^x=z` in `G_T` `<2^{11.000001000}` u (`<=40,297,005` Ir).

## 4. Descent Kernels, `+ls64` 2x8 Bareiss 12D LLL (`FIX_LLL=31.9B`) & 1-Rung T2 ECM

- **Descent kernels (`0` errs):** `desc_zero16` (`34/1024`), Citardauq root-interval `_desc_bound_q2_line8` (4-step Newton `isqrt(B0^2-4AC1)`, monotonic rounding, `DB_F4` fill -> static WC `<=0.21875*L+147.03<=0.21875*L+148.0`, live `max_ov=134.594<=148.0`, exact 12D half-ball chord `>=0.70871*r` for `r in [2..117]` -> `0.21875+148/(0.7087*R)` Ir/cell), `desc_scan8_u8` (`43/256`), `desc_sieve_hit8` (`5.51<=5.99=SIEVE_HIT`), `seg_mont2/5_cios` (`47/286`).
- **100% Alignment-Legal `+ls64` Bareiss 12D LLL (`kernels_v32.s`, `kernels_pt.s`, `fd_bounds.py::verify_bareiss_ls64`, `0` errs across `n in {1,2,7,8,9,16,24,58}`):**
  - `bareiss_submul8_ls64` & `bareiss_addmul8_ls64`: 64B-aligned `ld64b` on `d` (`x26`), 8B-aligned `ldp`/`stp` on `u` (`x25`) -> `47*(n//8)+11*(n%8)+7` Ir.
  - `bareiss_add8_ls64`: 64B-aligned `ld64b`/`st64b` on both limb-0 operands -> `17*(n//8)+8*(n%8)+8` Ir.
  - **`bareiss_addmul2x8_ls64` (`K_BM2X4`):** Fused 2-limb multiplier `(x12,x13)` with 64B-aligned `ld64b` on `d` (`x26`, limb 0) and 8B-aligned `ldp`/`stp` on `u` (`x25`), returning `(x0,x1)` 128b carry with zero overflow even at `q0=q1=u=d=2^{64}-1` -> **`85*(n//8)+17*(n%8)+9` Ir** (`42.5` Ir/8 limb-products), accelerating schoolbook `_mul2x8`, 2-limb Hensel exact division `_hens2x8`, and 64B-aligned lower-triangle paired squaring `_sq2x8`.
  - Combined with exact Abel-summation LP (`swap_back_sr_updates==0`) and small-limb fast paths: B2 7-stage **`C_LAT_LLL=2^{27.87}>=245,179,145`**; boot uncapped **`FIX_LLL=31.9B>=31,891,722,879`** (`P(Abort)===0`; `H-EB3` `E[lll_ir]<=0.85B`, `N=12,288` MT19937 runs `mean_ub=714.65M, max_ub=749.91M`, `[0,31.9B]` `delta=1e-9` surrogate envelope `844.94M<=0.85B`); pair 8-stage **`PAIR_SETUP=8.417M>=8,416,539`**.
- **1-Rung T2 Suyama-12 ECM:** `525` targets / `563,461` intervals (`min_iv_ratio=1.005288`), `tdiv20`, `ECM RAM<=601.97 MiB`.

## 5. `kernels_pt.s`: Patch-Stencil Tables, Theorems A–B & `C_LAT_EXC`

59 `//@seg` segments (`(CW=26,PB=28,CW3=24,EB=26)`, `PRICE_HAND=32, PRICE_CAND=23, PRICE_ROW=5, empty=28`; `ROWDISP=5/4/6`, `REGBYTES=891,648` B); `PT_BUILD_IR=2^{27.19}>=2^{27.188}` (`0` dev). **Theorems A–B:** C1+C3+level-3 -> zero missed points; F1+F2 (`lemma_e min=+1.961>0`) -> `Q/T<=1.015`. **Exact-Node 2-Candidate Reduction & Live `+ls64` Kernels (`0` errs):** `_exact_mac8x1` (`52`), `_exact_mul16x1` (`65`), `_exact_sq8` (`164`), `_exact_div1w` (`180/332`) -> `1,940<=1,960=y` Ir/node -> `36,994,784<=2^{25.15}=C_LAT_EXC`. **Mutants:** `38/38` `t5` + `11/11` `pop` caught; `0/4,096` fail `1.50%`, stress `1.28%` (`0.04981<=0.050`).
