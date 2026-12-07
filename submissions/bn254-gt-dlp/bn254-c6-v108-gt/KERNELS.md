# KERNELS.md: Scalar ARMv8.7-A +ls64 Kernels (`kernels_v32.s`, `kernels_pt.s`)

All kernels live in `kernels_v32.s` & `kernels_pt.s` (`.arch armv8.7-a+ls64`, GPRs `x0..x30` excl. `x18`, `simd=0`, `clang -arch arm64 -march=armv8.7-a+ls64 -mgeneral-regs-only -Wall -Wextra -Werror`: `0/0`; hot loops live-emulated `0` errs, `isa_violations=0`).

## 1. Band-1, `448 KiB` `EMIT8`/`EMIT9`, Pooled 4,096-Orbit HT (`5.900`) & Scan

1. **`EMIT8`/`EMIT9` Band-2 (`kernels_pt.s`, `kernels_v32.s`, `v20_lat_b2.py`, `pt_verify.py`):** In-place `8 B` `a_tab`, `RTOWER 8/9`, `handoff3` (`32`), `node_L2` (`22`, `PRICE_CAND=23`), `+ls64` FP `body_3=17`/`body_4=75` (`FP_CL=[24,71,67,95,74,72,70,68,66,64,62,95]`), 2-row `ld64b` dispatch (`PRICE_ROW=5`), `pt_flush_sync` (`14` -> `e9_spill_push`). 64-shell `448 KiB` `EMIT8` (`57,335` slots/owner, `E_0<=2^{63.9505}` B, `4.0` empty / `25.25<=26.0` Ir/flush; `V_lo=2^{88.20}`, `D(O)>1.02` -> `EMIT9`). `EMIT9` (`DELTA=1.50%`): `e9_spill_push` (`17`) + `e9_owner_drain` (`5,148+19.17`) -> `1.27150<=1.272` Ir/hit (`0` hooks, `12,777` hits). `PT_ROWS=1.013>=1.01206`, `PT_CANDS=1.026>=1.02536`, `PT_EXTRA=0.011>=0.01054`; `ht_pool.b85` pools `ir` (`5.7675+/-0.0239`) & conservative `ceil(gauss*16)/16` (`1.8771+/-0.0197`) across 4,096 orbits (`0` live replay errs) -> **`pooled_bound=5.8996<=5.900=C_LAT_LEAF`** (`C_LAT_EMIT=4.640`, `PT_FB_EXC=0.050`, `PT_BUILD_IR=2^{27.19}`).
2. **Band-1 (`C_LIST_B1=5.78`):** `N_L=2^{27}`, disjoint VA, `256x b1_apply` (`1.251`), 2-row `ld64b`/`st64b` `b1c_row`/`b1c_apply` (`21.13<=21.15`, `p_cut=36`), 16x `b1_row_sec` (`4.125<=4.13`), `list_p1` (`3.2695`) + `32x list_b1_p2` (`2.5078`) = `5.7773<=5.78` (`P_B1_SPLIT=31`). `init4_u8` (`10/256`) + `desc_scan8_u8` (`43/256`) = `53/256<=0.208=C_SCAN_ZERO`; `16x bcast_ls64` (`1.03125<=1.035` Ir/16B).

## 2. `+ls64` Sign-Cancelled Radix-8 `sqrt(2)` Multi-Tier NTT, Norms, LA & `G_T` Verify

- **Radix-8 `sqrt(2)` NTT (`verify_ntt_r8_tiers`, `0` errs):** `w_8=s(1+J), w_8^3=s(-1+J)` (11 Shoup mults, negated twiddles cancel `+0.5p` bias). Live-emulated: `r8_clamp/noclamp_hoist_tw_x16=1,123/1,087` Ir (`26.3203/25.4766` Ir/bit). 4 proved prime tiers (`NTT_R8_TIERS_ON`): `NTT3_48_SMALL` (`(113,107,99)*15*2^{48}+1`, `26.1827<=26.20`, `B in [14..48]`); `NTT3_PRIMES`/`NTT2_52` (`26.5148<=26.52`); `NTT3_55_CLAMP` (`(69,57,54)*2^{55}+1`, `prod=2^{182.696}>2^{182.585}`, `27.8826<=27.90`, lin `91/181`); `k=56` `44.20`. `ntt_pwise_mont=6.0`, Garner `48/91`, `r3/r5_shoup_signed=30/67`, `mul4_sb=105`, `L_g=8`, `L_f=51` (`F_0<=2^{63.9278}` B).
- **Norms, SRT, SM, LA & Verify:** `C_NORM_G=8,130`, `C_NORM_F=16,660`; `cios8` (`723`) + `reg_bingcd8` (`26,374<=26,400`, `F0_67_ON`); CRT SM (`DESC.Bv(508)[0]=1,685` -> `sm<=2^{65.512745118}`); `LD64B` Gram BW (`bw=(384,24)`, `_seg_mont4_cios=162<=167`, `C_UNIT_5=5.87`); `G_T` verify `<=14,389,100` Ir `<2^{11.000001000}` u.

## 3. Descent, `+ls64` Bareiss LLL, PT Theorems & `C_LAT_EXC`

- **Descent (`0` errs):** `desc_zero16` (`34/1024`), Citardauq `_desc_bound_q2_line8` (`0.21875+148/(0.7087*R)`), `desc_scan8_u8` (`43/256`), `desc_sieve_hit8` (`5.51<=5.99`), `seg_mont2/5_cios` (`47/286`), 1-rung T2 Suyama-12 ECM (`min_iv_ratio=1.005288`, `<=601.97 MiB`).
- **`+ls64` Bareiss 12D LLL (`verify_bareiss_ls64`, `0` errs):** `_bareiss_{submul8,addmul8}_ls64` (`49*(n//8)+11*(n%8)+7`), `_bareiss_add8_ls64` (`23*(n//8)+8*(n%8)+8`, `n in {1..58}`) + small-limb kernels prove `C_LAT_LLL=2^{27.88}`, `PAIR_SETUP=8.417M`, uncapped boot `FIX_LLL=35.8B`, `H-EB3` `C_LLL_EB=1.50B`.
- **PT & Exact-Node DP:** 59 segments (`PT_BUILD_IR=2^{27.19}`); Thm A/B (`Q/T<=1.015`, `lemma_e min=+1.961`); 2-cand DP `_exact_{mac8x1,mul16x1,sq8,div1w}` -> `36,994,784<=2^{25.15}=C_LAT_EXC`; `38/38` `t5` + `11/11` `pop` mutants caught.
