# KERNELS.md: Scalar ARMv8.7-A +ls64 Kernels (`kernels_v32.s`, `kernels_pt.s`)

All kernels live in `kernels_v32.s` and `kernels_pt.s` (`.arch armv8.7-a+ls64`, GPRs `x0..x30` excl. `x18`, `simd=0`, `clang -arch arm64 -march=armv8.7-a+ls64 -mgeneral-regs-only -Wall -Wextra -Werror -c`: `0/0`). Every hot loop is live-emulated (`0` errs, `isa_violations=0`).

## 1. Band-1, 3-Subband Band-2 & `v80` Incremental `PT` Kernels

1. **Band-2A `[2^{41},2^{62}]` `EMIT8`/`EMIT9` + `v80` Incremental `PT` (`kernels_pt.s`, `pt_verify.py`, `pt_pop.py`):** In-place `8 B` `a_tab`, `RTOWER 8`/`9`, `handoff3c` (`38`), `node_L2` (`26`), `pt_flush_sync`, `bp_scan` 2-word `ldp` + incremental `pair_inc_init`/`pair_inc_bp` (4-row `.rept 3` copy, 4x `stp` `DIR` fill) + outward packed `pt_e3_build`. 4,096-orbit `Ra=384` `ht_pool.b85`: `0` replay errs, max `k_live=4` bound `6.0704<=6.071=C_LAT_LEAF`, `0/4,096` at `0.50%`, stress `0.396%` `7/4,096` -> `0.05353<=0.054=PT_FB_EXC`, `PT_BUILD_IR=2^{29.50}=759.25M>=756.69M` bound (`identity_deviation=0.0`). Band 2B-lo `[62,64.25]` (`k>=3`) and Band 2B-hi `[64.25,66.0]` (`k>=2`) run direct `v43b`.
2. **Band-1 `[2^{19},2^{41})` & Scan:** `N_L=2^{27}`, disjoint VA, `256x b1_apply` (`1.251`), `C_LIST_B1=6.33`, `p_cut=36`, `u8` `wp_errs=0`, `C_SCAN_G8=773/4096`, `16x bcast_ls64` (`1.03125<=1.035`).

## 2. Live-Emulated `2^{53}` (`29.55`), `r3/r5`, `2^{55}` (`39.70`), `2^{56}` (`44.20`) NTT & `q=8` Barrett

- Signed Barrett-Shoup Radix-4 (`k<=53`): `r4_4clamp_hoist_tw_x8` (`29.53125<=29.55`), `r3_shoup_bfly` (`36` insns, `328` lin, exact `3*2^{k-2}`), `r5_shoup_bfly` (`93` insns, `387.4` lin, `5*2^{k-3}`), `ntt_pwise_mont` (`20`), `ntt3_crt_garner` (`149<=150`), `ntt2_crt_garner` (`80.5<=81`).
- Unsigned Harvey `4p` (`k=54,55`): `r4_harvey4p_x8` (`39.65625<=39.70`), `ntt_pwise_mont_u` (`18`), `ntt3_crt_garner_u` (`133<=150`). Unsigned `[0,p)` (`k=56`): `44.15625<=44.20`, `ntt3_crt_garner_u56` (`136<=150`). `L_g=8`, `L_f=51` `q=8` cyclic-wraparound Barrett (`barrett_q8_wrap_errs=0/200`, `F_0<=2^{63.9250}` B).

## 3. CRT Norms, SRT, CRT SM, `LD64B` BW, 41-Insn `desc_sieve_hit8` & 5-Stage Bareiss LLL

- **Norms/SRT/SM/BW/Verify:** `C_NORM_G=8,130`, `C_NORM_F=16,660`; `cios8+reg_bingcd8` `35,087<=35,100`; CRT SM mod `r^2` (`sm<=2^{67.588228}`); `LD64B` Gram BW (`bw=(512,24)`, `_seg_mont4_cios=162<=167=LA_MONT4_IR`, `C_UNIT_5=5.87`, `c_tail_z6=364`); `G_T` verify `g^x==z` `<2^{11.000001}` u.
- **Descent & 5-Stage Exact Bareiss LLL (`0` errs):** `desc_zero16` (`10/256`), `_desc_bound_q2_line8` (`4.5+30/(0.70*sqrt(R))`), `desc_scan8_u8` (`13/64`), 8x in-place `seg_desc_sieve_hit8` (`41/8+1.26=6.385<=6.39=SIEVE_HIT`, `9/9` live emulation), `seg_mont2_cios` (`47<=48`), `seg_mont5_cios` (`286`). 5-stage unconditional Bareiss LLL: B2A `C_LAT_LLL=290M>=288.96M`, B2B-lo `300M>=299.81M`, B2B-hi `310M>=308.82M`, boot `FIX_LLL=62B>=61.60B`, pair `PAIR_SETUP=17.8M>=17.78M`. Per-level `C_LAT_EXC=60M>=57.91M` (`k>=3`), `C_LAT_EXC_2B=235M>=230.13M` (`k>=2`).
- **PT (`kernels_pt.s`):** Theorems A–B (`Ra=384<=384.71`), `38/38` `t5` + `11/11` `pop` mutants caught, `pt_light_ok=True`, `part="pt"` `ok=True`.
