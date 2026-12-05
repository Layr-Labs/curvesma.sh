# KERNELS.md: Scalar ARMv8.7-A +ls64 Kernels (`kernels_v32.s`, `kernels_pt.s`)

All kernels live in `kernels_v32.s` and `kernels_pt.s` (`.arch armv8.7-a+ls64`, GPRs `x0..x30` excl. `x18`, `simd=0`, `clang -arch arm64 -march=armv8.7-a+ls64 -mgeneral-regs-only -Wall -Wextra -Werror -c`: `0/0`). Every hot loop is live-emulated (`0` errs, `isa_violations=0`).

## 1. Band-1, 3-Subband Band-2 & `v80` Incremental `PT` Kernels

1. **Band-2A `[2^{41},2^{62}]` `EMIT8`/`EMIT9` + `v80` Incremental `PT` (`kernels_pt.s`, `pt_verify.py`, `pt_pop.py`):** In-place `8 B` `a_tab`, `RTOWER 8`/`9`, `handoff3c` (`38`), `node_L2` (`26`), `pt_flush_sync`, `bp_scan` 2-word `ldp` + incremental `pair_inc_init`/`pair_inc_bp` (4-row `.rept 3` copy, 4x `stp` `DIR` fill) + outward packed `pt_e3_build`. 4,096-orbit `Ra=384` `ht_pool.b85`: `0` replay errs, max `k_live=4` bound `6.0704<=6.071=C_LAT_LEAF`, `0/4,096` at `0.50%`, stress `0.396%` `7/4,096` -> `0.05353<=0.054=PT_FB_EXC`, `PT_BUILD_IR=2^{29.50}=759.25M>=756.69M` bound (`identity_deviation=0.0`). Band 2B-lo `[62,64.25]` (`k>=3`) and Band 2B-hi `[64.25,66.0]` (`k>=2`) run direct `v43b`.
2. **Band-1 `[2^{19},2^{41})` & Scan:** `N_L=2^{27}`, disjoint VA, `256x b1_apply` (`1.251`), `C_LIST_B1=6.33`, `p_cut=36`, `u8` `wp_errs=0`, `C_SCAN_G8=773/4096`, `16x bcast_ls64` (`1.03125<=1.035`).

## 2. Live-Emulated `2^{53}` (`29.55`), `r3/r5`, `2^{55}` (`39.70`), `2^{56}` (`44.20`) NTT & `q=8` Barrett

- Signed Barrett-Shoup Radix-4 (`k<=53`): `r4_4clamp_hoist_tw_x8` (`29.53125<=29.55`), `r3_shoup_bfly` (`36` insns, `328` lin, exact `3*2^{k-2}`), `r5_shoup_bfly` (`93` insns, `387.4` lin, `5*2^{k-3}`), `ntt_pwise_mont` (`20`), `ntt3_crt_garner` (`149<=150`), `ntt2_crt_garner` (`80.5<=81`).
- Unsigned Harvey `4p` (`k=54,55`): `r4_harvey4p_x8` (`39.65625<=39.70`), `ntt_pwise_mont_u` (`18`), `ntt3_crt_garner_u` (`133<=150`). Unsigned `[0,p)` (`k=56`): `44.15625<=44.20`, `ntt3_crt_garner_u56` (`136<=150`). `L_g=8`, `L_f=51` `q=8` cyclic-wraparound Barrett (`barrett_q8_wrap_errs=0/200`, `F_0<=2^{63.9250}` B).

## 3. CRT Norms, SRT, CRT SM, `LD64B` BW, Computed-Branch `q2`, 41-Insn `desc_sieve_hit8` & Live-Emulated Bareiss LLL

- **Norms/SRT/SM/BW/Verify:** `C_NORM_G=8,130`, `C_NORM_F=16,660`; `cios8+reg_bingcd8` `35,087<=35,100`; CRT SM mod `r^2` (`sm<=2^{67.588228}`); `LD64B` Gram BW (`bw=(512,24)`, `_seg_mont4_cios=162<=167=LA_MONT4_IR`, `C_UNIT_5=5.87`, `c_tail_z6=364`); `G_T` verify `g^x==z` `<2^{11.000001000}` u.
- **Descent & Schedule-Matched Bareiss LLL (`0` errs, `bareiss_kernels_ok=True`, `swap_back_sr_zero_ok=True`):** `desc_zero16` (`10/256`), computed-branch `_desc_bound_q2_line8` (`4.375+13.7/(0.709*sqrt(R))`, `desc_bound_max_ov=13.625<=13.7`, `theta_min_ratio=0.70958>=0.709` across `R<=124`), `desc_scan8_u8` (`13/64`), 8x in-place `seg_desc_sieve_hit8` (`41/8+1.26=6.385<=6.39=SIEVE_HIT`, `9/9` live emulation), `seg_mont2_cios` (`47<=48`), `seg_mont5_cios` (`286`). Four live-emulated Bareiss kernels (`_bareiss_vec_sub2x2` `109`, carry-preserving `_bareiss_div_knuth`, `_bareiss_swap_u3d1` `116`, `_bareiss_swap_u3d2` `207` Ir) prove schedule-matched Abel-summation Bareiss LLL: B2A `287.46M<=288M`, B2B-lo `317.40M<=318M`, B2B-hi `327.32M<=328M` (exact 2-stage `((3,4),(24,25))` matching `v20_lat_b2`), boot `FIX_LLL=41B>=40.693B` (exact 2-stage `((11,40),(9,10))` matching `boot_dp`), pair `PAIR_SETUP=11.8M>=11.798M` (live-executed 5-stage). Per-level `C_LAT_EXC=60M>=57.91M` (`k>=3`), `C_LAT_EXC_2B=235M>=230.13M` (`k>=2`).
- **PT (`kernels_pt.s`):** Theorems A–B (`Ra=384<=384.71`), `38/38` `t5` + `11/11` `pop` mutants caught, `pt_light_ok=True`, `part="pt"` `ok=True`.
