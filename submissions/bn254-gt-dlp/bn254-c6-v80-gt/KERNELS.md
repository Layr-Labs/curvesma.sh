# KERNELS.md: Scalar ARMv8.7-A +ls64 Kernels (`kernels_v32.s`, `kernels_pt.s`)

All kernels live in `kernels_v32.s` and `kernels_pt.s` (`.arch armv8.7-a+ls64`, GPRs `x0..x30` excl. `x18`, `simd=0`, `clang -arch arm64 -march=armv8.7-a+ls64 -mgeneral-regs-only -Wall -Wextra -Werror -c`: `0/0`). Every hot loop is live-emulated (`0` errs, `isa_violations=0`).

## 1. Band-1, All-64-Shell `EMIT8`/`EMIT9` & `+ls64` Kernels

1. **`EMIT8`/`EMIT9` Band-2 (`kernels_pt.s`, `kernels_v32.s`, `v20_lat_b2.py`, `pt_verify.py`):** In-place `8 B` `a_tab`, `RTOWER 8` (`3/4`) & `RTOWER 9` (`4/5`), `handoff3c` (`38`), `node_L2` (`26`), `pt_flush_sync`. All-64-Shell `EMIT8` (`p in [2^{42},2^{64.0}]`, `R_A_MAX=455`, `E_0<=2^{63.0828}` B): `3/4->24/25` Bareiss LLL + `M_s=3*M_gs_ell_K(24)` (`p_overflow=0`), `D(O)=p*J_fix/V_lo+98/G` (`V_lo=2^{89.70}`, `e8_denom_le_current_pop_ok=True`; `D>0.98`->`EMIT9`). 4,096-orbit `Ra=423` `ht_pool.b85`: max 16-seed `k_live=4` bound `6.1722<=6.200=C_LAT_LEAF` (`4.940+1.260`, `0` replay errs, `0/4,096` at `0.50%`, `PT_FB_EXC=0.048>=0.04777`, `PT_BUILD_IR=2^{30.57}`).
2. **Band-1 (`[2^{19},2^{42})`, `C_LIST_B1=6.33`) & Scan:** `N_L=2^{27}`, disjoint VA, `256x b1_apply` (`1.251`), `C_B1_ROW=32.7`, `C_B1C_ROW=25.7` (`p_cut=37`), `list_p1+16x list_b1_p2=6.3203<=6.33`, `u8` `wp_errs=0`, `C_SCAN_G8=773/4096`, `16x bcast_ls64` (`1.03125<=1.035`).

## 2. Live-Emulated `2^{53}` (`29.55`), `2^{55}` (`39.70`), `2^{56}` (`44.20`) NTT & `NTT2`

- Signed Barrett-Shoup Radix-4 (`k<=53`): `r4_4clamp_hoist_tw_x8` (`29.53125<=29.55`), `x4` (`29.8125`), `r4_s0_x2` (`29.25`), `ntt_pwise_mont` (`20`), `ntt3_crt_garner` (`149<=150`), `ntt2_crt_garner` (`80.5<=81`). Extended `NTT2` (`NTT2_52_PRIMES`).
- Unsigned Harvey `4p` (`k=54,55`): `r4_harvey4p_x8` (`39.65625<=39.70`), `ntt_pwise_mont_u` (`18`), `ntt3_crt_garner_u` (`133<=150`). Unsigned `[0,p)` (`k=56`): avg `44.15625<=44.20`, `ntt3_crt_garner_u56` (`136<=150`). `mul4_sb` (`105<=160`), `L_g=8`, `L_f=51` (`F_0<=2^{63.9278}` B).

## 3. CRT Norms, SRT, CRT SM, `LD64B` BW, Descent Kernels & PT

- **Norms/SRT/SM/BW/Verify:** `C_NORM_G=8,130`, `C_NORM_F=16,660`; `cios8+reg_bingcd8` `35,087<=35,100` (`F0_67_ON` 6/7-limb `f`-SRT); CRT SM mod `r^2` (`sm<=2^{66.955702683}`); `LD64B` Gram BW (`bw=(384,32)`, `_seg_mont4_cios=162<=167=LA_MONT4_IR`, `C_UNIT_5=5.87`, `c_tail_z6=364`); `G_T` verify `g^x==z` `<2^{11.000001}` u.
- **Descent & Decoupled Bareiss LLL (`0` errs):** `desc_zero16` (`10/256`), `_desc_bound_q2_line8` (`4.5+30/(0.70*sqrt(R))`, 60/60 exact), `desc_scan8_u8` (`13/64`), 4x-stride `desc_sieve_hit4` (`33/4+1.26=9.51=SIEVE_HIT`), `seg_mont2_cios` (`47<=48`), `seg_mont5_cios` (`286`). Decoupled Stage-2 per-column Bareiss LLL: B2 (`p<2^{64.0}`) **`C_LAT_LLL=2^{28.64}>=415,861,522`**, boot **`FIX_LLL=65B>=64,568,095,829`**, pair **`PAIR_SETUP=17.8M>=17,765,596`**. 1-rung T2 ECM (`525` targets, `ECM RAM<=601.97 MiB`).
- **PT (`kernels_pt.s`, 55 segs):** Theorems A–B (`Ra=423<=423.58`, `C_LAT_EXC=2^{27.30}`), `38/38` `t5` + `11/11` `pop` mutants caught, `pt_light_ok=True`.
