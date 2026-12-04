# KERNELS.md: Scalar ARMv8.7-A +ls64 Kernels (`kernels_v32.s`, `kernels_pt.s`)

All kernels live in `kernels_v32.s` and `kernels_pt.s` (`.arch armv8.7-a+ls64`, scalar GPRs `x0..x30` excl. `x18`, `simd=0`, `clang -arch arm64 -march=armv8.7-a+ls64 -Wall -Wextra -Werror -c`: `0` errs/warns). Every hot loop is parsed and live-emulated (`0` errs, `isa_violations=0`).

## 1. Band-1, All-64-Shell `EMIT8`/`EMIT9`, NTTs & 4-Chunk `F_0`

- **Lattice B2 `[2^{42},2^{65.5}]`:** In-place `8 B` `a_tab[pack_a]`, `RTOWER 8`/`9`, `handoff3c` (`38`), `node_L2` (`26`), `pt_flush_sync`; all-64-shell `EMIT8` (`E8_INNER_SHELLS=64`, `R_A_MAX=455`, `128 KiB` shells, `cap=16,375`, `T_m=4,088`, `E_0<=2^{63.0828}` B, `p_overflow=0`, `emit8_lazy_flush=2.75`, `256x e8_apply=1.251`). `4,096`-orbit `ht_pool.b85` (`R_a=416.00<=416.11`, max 16-seed `6.2321<=6.235=C_LAT_LEAF`, `C_LAT_EMIT=4.975`, `0/4,096` PT fallbacks at `0.50%`, `PT_FB_EXC=0.056>=0.05575`, `PT_BUILD_IR=2^{30.36}`).
- **Band-1 `[2^{19},2^{42.0})` & Scan:** `N_L=2^{27}`, disjoint VA, `256x b1_apply=1.251`, `C_B1_ROW=32.7`, `C_B1C_ROW=25.7` (`p_cut=37.0`), `list_p1=3.8047<=3.82` + `16x list_b1_p2=2.515625` = `6.3203<=6.33=C_LIST_B1`; `init8_u8`/`scan8_u8=0.188721`, `C_SCAN_ZERO=0.375`, `16x bcast_ls64=1.03125<=1.035`.
- **NTTs & 4-Chunk `F_0` (`L_f=51`, `0` errs):** Signed Barrett-Shoup `k<=53` (`r4_x8=29.53125<=29.55`, `ntt3_crt_garner=149<=150`, `ntt2_crt_garner=80.5<=81`); `NTT2_52_PRIMES` across `b in {54..44}` with 4-chunk root $P=P_1P_2P_3P_4\bmod Q$ (`F_NODE_CHUNKS=4`, `F_0<=2^{63.8689}` B `<2^{64}` B, `2.21x` cheaper than `AF()` root charge); unsigned Harvey `4p` (`bf55=39.65625<=39.70`, `bf56=44.15625<=44.20`, `garner_u=133/136<=150`).

## 2. CRT Norms/SM, SRT, BW LA (`_seg_mont4_cios`) & Descent Kernels

- **CRT norms, SRT & SM:** `C_NORM_G=8,130`, `C_NORM_F=16,660`; `cios8`+`reg_bingcd8` (`35,087<=35,100=C_SRT_G_LEAF`, `6/7`-limb `f`-SRT `AE=32,768`); CRT deg-2/1 SM mod `r^2` (`1,685` Ir) -> **`sm<=2^{68.080121361}` u**.
- **40-Vec `LD64B` BW LA (`bw=(768,40)`) & Verify:** `C_UNIT_5=5.87`, `c_tail_z6=364.0`, `_seg_mont4_cios` (`24/24` PASS, `162<=167=LA_MONT4_IR`) -> **`la<=2^{75.215171911}` u**; `G_T` verify `g^x==z` (`MONT5=286`, `<=14,394,100` Ir `<2^{11.000001}` u).
- **Descent kernels (`0` errs):** `desc_zero16` (`10/256`), `desc_scan8_u8` (`13/64`), **`seg_desc_sieve_hit8` (`46/8=5.75+1.26=7.01<=7.015=SIEVE_HIT`, `0` errs)**, `seg_mont2_cios` (`47<=48`), `seg_mont5_cios` (`286`), `_desc_bound_q2_line8` (`4.375<=4.5`, `max_ov=26.5<=30`, `0<=q(x)<=45,301<<2^{63}`, exact `R=2..150` Kronecker ratio `>=0.7087>=0.70` -> `4.5+30/(0.70*R)`).
- **66-bit Bareiss LLL & `O_48` L2-LLL:** `q<=floor(2^{65.5})` (`A8=isqrt(1<<131)`, limbs `[8,12,8,4]`, 2-stage `(3/4,24/25)` `30.7318<=30.74=log2(C_LAT_LLL)`); `PAIR_SETUP=20.3M>=20,297,092`; `O(k)`-cached `O_48` L2-LLL (`FIX_LLL=32e9>=30,483,760,000`); 1-rung T2 ECM (`tdiv20`, `RAM<=601.97 MiB`).
- **`kernels_pt.s`:** 55 `//@seg` PT segments + `2^{55}`/`2^{56}` NTTs + `_desc_bound_q2_line8` + `_seg_mont4_cios`; honest 66-bit ellipsoid DP (`fd_bounds.e()` `1<<131, Ra=416.5, delta=24/25`, `min(J[:3])=+0.230>0`, `exact_level_work_ir=162,651,294<=2^{27.30}`, `38/38` mutants, `0/4,096` fail `0.50%`, `PT_FB_EXC=0.056>=0.05575`).
