# KERNELS.md: Scalar ARMv8.7-A `+ls64` Kernels (`kernels_v32.s`, `kernels_pt.s`)

All kernels live in `kernels_v32.s` and `kernels_pt.s` (`.arch armv8.7-a+ls64`, GPRs `x0..x30` excl. `x18`, `simd=0`, `clang -arch arm64 -march=armv8.7-a+ls64 -mgeneral-regs-only -Wall -Wextra -Werror -c`: `0/0`). Every hot loop is parsed and live-emulated (`0` errs, `isa_violations=0`).

## 1. Band-1, All-64-Shell `448 KiB` `EMIT8`/`EMIT9` & `+ls64` Kernels

1. **`EMIT8`/`EMIT9` Band-2 (`[2^{41},2^{65.0}]`, `kernels_pt.s`, `kernels_v32.s`, `v20_lat_b2.py`, `pt_verify.py`):**
   - In-place `8 B` `a_tab`, `RTOWER 8/9`, `handoff3` (`PRICE_HAND=32`), `node_L2` (`22`, `PRICE_CAND=23`, `bfxil`), `+ls64` FP `body_3` (`17`, PT L3 `59`), `body_4` (`75`, `FP_CL[3]=95`, pinned PT regs `x16,17,26..29` preserved), `body_5..11` (`FP_CL=[24,71,67,95,74,72,70,68,66,64,62,95]`), 2-row `ld64b` pair dispatch (`PRICE_ROW=5`, `ROWDISP=5/4/6`), `pt_flush_sync` (`14` Ir -> `e9_spill_push`).
   - **`EMIT8` (`p in [2^{41},2^{64}]`, `448 KiB`/shell, `V_lo=2^{87.90}<2^{88.0148}=V_reg`) & `EMIT9` (`(2^{64},2^{65.0}]` + overflow):** 7-stage Bareiss LLL + `M_s=3*M_gs_ell_K(24)` certifies `p_overflow=0`; `e8_owner_drain+e8_sync_apply` (`25.25<=26.0` Ir/flush); `e9_spill_push` (`17` Ir) + `e9_owner_drain` (`1.27150<=1.272` Ir/hit, `verify_dist_handoff` `0` hooks).
   - **Regenerated 4,096-orbit `ht_pool.b85` & `Ak` (`[41.0,65.0]`, `(CW=26,PB=28,CW3=24,EB=26)`, `DELTA=1.50%`):** Max 16-seed **`6.0921<=6.095=C_LAT_LEAF`** (`C_LAT_EMIT=4.835`, `0` replay errs/16 seeds, `0/4,096` fallbacks at `1.50%`, max `1.45%`, stress `1.37%` `0.06628<=0.070=PT_FB_EXC`, `PT_BUILD_IR=2^{27.09}>=2^{27.078}`, `PT_ROWS=1.014`, `PT_CANDS=1.035`, `PT_EXTRA=0.012`).
2. **Direct-Apply `256x` Band-1 (`[2^{19},2^{41})`, `C_LIST_B1=5.78`):** `N_L=2^{27}`, disjoint VA, `256x b1_apply` (`1.251`), `C_B1_ROW=32.7`, 2-row `ld64b`/`st64b` `b1c_row`/`b1c_apply` (`21.13<=21.15`), 16x `b1_row_sec` (`4.125<=4.13`), 2-lane `list_p1` (`3.2695<=3.28`) + `32x list_b1_p2` (`2.5078`) = `5.7773<=5.78` (`P_B1_SPLIT=31`, `p_cut=36`, `wp_errs=0`).
3. **`+ls64` Scan/Zero & Broadcast:** `C_SCAN_G8=773/4096`; `init4_u8` (`10/256`) + `desc_scan8_u8` (`43/256`) = `53/256<=0.208=C_SCAN_ZERO`; `16x bcast_ls64` (`1.03125<=1.035` Ir/16B).

## 2. Live-Emulated `2^{53}` (`26.87`), `2^{55}` (`39.70`), `2^{56}` (`44.20`) NTT & `NTT2`

- **`+ls64` 2-Stage Alternating Negated-Twiddle Signed-Shoup Radix-4 (`k<=53`, `0` errs):** `r4_4clamp_hoist_tw_x16=398`, `r4_noclamp_hoist_tw_x16=366`, `x8=200/184`, `r4_s0_signed_x4=84`, `r2_s0_fwd/inv_ls64=13/29` -> `<=26.865<=26.87` Ir/`(N log2 N)` across `B in [5..53]`. `ntt_pwise_mont` (`6.0`), Garner CRT (`47.5<=48` / `91.0<=91`).
- **Extended `NTT2` & Unsigned Harvey `2^{54}..2^{56}` (`0` errs):** `NTT2_52_PRIMES` for `b in {54..44}`; `NTT3_55_PRIMES` (`39.65625<=39.70`, `lin=150`); `NTT3_56_PRIMES` (`44.15625<=44.20`, `lin=150`); signed radix-3/5 `30/67` (`lin=108/181`, `129/212`; `R3_54` `lin=250>=241`).
- `mul4_sb` (`105<=160`); `L_g=8` (`496 KiB`), 4-node sharded `L_f=52` (`E=50`/node, `F_i<=2^{63.4060}` B, `F_NODE_SP=66,534,428,537,979,936`, `c_leaf=26,400`, `+256` Ir/cofactor combine).

## 3. CRT Norms, `cios8`+`reg_bingcd8` (`26,400`), CRT SM & `LD64B` BW (`5.87`)

- **CRT norms:** `C_NORM_G=8,130>=8,122`, `C_NORM_F=16,660>=16,654`.
- **`cios8`+`reg_bingcd8` (`0` errs):** `723` insns/mul; `+ls64` `reg_bingcd8_io/done` (`12/1`) + exact odd-odd `u'+v'=(u+v)/2` (`N_odd<=512`) -> **`26,374<=26,400=C_SRT_G_LEAF`**; 6/7-limb `f`-SRT (`F0_67_ON`).
- **CRT SM (`verify_crt_sm_r2`):** 24 quad (`508`b) + 12 lin (`254`b) mod `r^2`; **`sm<=2^{66.667394901}` u**.
- **`LD64B` Gram BW (`bw=(384,24)`, `LA_MONT4_IR=167>=162` `_seg_mont4_cios`):** `5.8688<=5.87=C_UNIT_5`, `c_tail_z6=364>=357.34`.

## 4. Descent Kernels, Multi-Stage Bareiss LLL, 6D+6D Sieve & 1-Rung T2 ECM

- **Kernels (`0` errs):** `desc_zero16` (`34/1024`), Citardauq `_desc_bound_q2_line8` (`0.21875+148/(0.7087*R)`, exact 12D half-ball chord `>=0.70871*r`), `desc_scan8_u8` (`43/256`), `desc_sieve_hit8` (`5.51<=6.165<=6.17=SIEVE_HIT`), `6D+6D` `K=64` prefix-bucket sieve (`verify_desc_b1_6d6d`, `25,880` hits), `seg_mont2/5_cios` (`47/286`), `seg_cios/bingcd/modinv_gen`.
- **Multi-Stage Bareiss 12D LLL (`kernels_pt.s`, `fd_bounds.py`):** Exact Abel-summation LP (`swap_back_sr_updates==0`), `+ls64` `_bareiss_vec_sub2x2_{1..12}`, Möller-Granlund `_bareiss_div_u3d2_inv` (`49`), `_bareiss_div_u2d1_inv` (`20`), Hensel swaps (`80..236`): B2 7-stage **`C_LAT_LLL=2^{27.88}`**, boot uncapped **`FIX_LLL=41B>=40,692,920,651`** (`H-EB3` `E[lll_ir]<=1.56B`), pair 8-stage **`PAIR_SETUP=8.417M>=8,416,539`**.
- **1-Rung T2 Suyama-12 ECM:** `1,096` targets / `939,726` intervals (`min_iv_ratio=1.005368`), `tdiv20`, `ECM RAM<=601.97 MiB`.

## 5. `kernels_pt.s`: Patch-Stencil Tables, Theorems A–B & `C_LAT_EXC`

59 `//@seg` segments + `2^{55}/2^{56}` NTTs (`(CW=26,PB=28,CW3=24,EB=26)`, `PRICE_HAND=32, PRICE_CAND=23, PRICE_ROW=5, empty=28`, `REGBYTES=891,648` B). **`PT_BUILD_IR=2^{27.09}>=2^{27.078}`** (`0` dev). **Theorem A:** C1+C3+level-3 -> zero missed points. **Theorem B:** F1+F2 (`lemma_e min=+1.961>0`) -> `Q/T<=1.015`. **Exact-Node 2-Candidate DP (`exact_levels.py`, `0` errs):** Live `+ls64` `_exact_mac8x1/mul16x1/sq8/div1w` (`52/65/164/180/332`, `y=1,960>=1,940`) -> **`C_LAT_EXC=2^{25.15}`**. **Mutants:** `38/38` `t5` + `11/11` `pop` caught; `0/4,096` fail `1.50%`, stress `1.37%` (`0.06628<=0.070`), `pt_light_ok=True`.
