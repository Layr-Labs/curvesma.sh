# KERNELS.md: Scalar ARMv8.7-A +ls64 Kernels (`kernels_v32.s`, `kernels_pt.s`)

All kernels in `kernels_v32.s` & `kernels_pt.s` (`.arch armv8.7-a+ls64`, GPRs excl. `x18`, `simd=0`, `clang`: `0/0`, live-emulated `0` errs, `isa_violations=0`).

## 1. Band-1, All-64-Shell `EMIT8`/`EMIT9` & `+ls64` Kernels

1. **`EMIT8`/`EMIT9` Band-2 (`kernels_pt.s`, `kernels_v32.s`, `v20_lat_b2.py`, `pt_verify.py`):** In-place `8 B` `a_tab[pack_a]`, hoisted `(p1,p0)`, `RTOWER 8` (`3/4` ops, 0 `tbnz`), `RTOWER 9` (`4/5` ops), `handoff3c` (`38`), `node_L2` (`26`), `pt_flush_sync`.
   - **All-64-Shell `EMIT8` (`p in [2^{41},2^{63.5}]`, `E8_INNER_SHELLS=64`, `R_A_MAX=410`):** `128 KiB`/shell (`cap=16,375`, `E_0<=2^{62.5986}` B). `24/25`-reduced lattice + `M_s=3*M_gs_ell_K(24)` certifies `p_overflow=0` for `G in {120,248,504,1016,2040,4088}`. Deterministic `C_flush(O)<=J_fix(O,G)+(98/G)*N_emit(O)`; `D(O)=p*J_fix/V_lo+98/G` (`V_lo=2^{88.25}<V_reg<V_{E_{12,trunc}}`, `e8_denom_le_current_pop_ok=True`; `D(O)>0.98` -> `EMIT9`).
   - **`EMIT9` & 4,096-orbit `ht_pool.b85` (`p_lat=41, lx2=63.5, R_a=389<=389.44`):** `E9FLUSH`(2)+`pt_flush_sync`(13) (`<=0.008`) -> `lat_sync_apply` (`1.268`). Max 16-seed bound `6.3158<=6.318=C_LAT_LEAF` (`5.058+1.260`, `0` replay errs/16 seeds, `0/4,096` PT fallbacks at `0.50%`, `PT_FB_EXC=0.064>=0.06325`, `PT_BUILD_IR=2^{30.50}`).
2. **Direct-Apply `256x` Band-1 (`[2^{19},2^{41})`, `C_LIST_B1=6.33`):** `N_L=2^{27}`, disjoint VA, `256x b1_apply` (`1.251`), `C_B1_ROW=32.7`, `C_B1C_ROW=25.7` (`p_cut=36`), `list_p1` (`3.8047<=3.82`) + `16x list_b1_p2` (`2.515625`) = `6.3203<=6.33` (`P_B1_SPLIT=32`); `u8_thr_max=127`, `u8_init_min=1`, `u8_max_val=170`, `wp_errs=0`.
3. **`64x` `init8_u8`/`scan8_u8` & Broadcast:** `773/4096=0.188721=C_SCAN_G8`; `16x bcast_ls64` (`1.03125<=1.035` Ir/16B).

## 2. Live-Emulated `2^{53}` (`29.55`), `2^{55}` (`39.70`), `2^{56}` (`44.20`) NTT & `NTT2`

- **Signed Barrett-Shoup Radix-4 (`k<=53`, `kernels_v32.s`, `0` errs):** `r4_4clamp_hoist_tw_x8` (`29.53125<=29.55`), `x4` (`29.8125<=29.85`), `r4_s0_x2` (`29.25<=29.85`), `ntt_pwise_mont` (`20`), `ntt3_crt_garner` (`149<=150`), `ntt2_crt_garner` (`80.5<=81`). **Extended `NTT2`:** `NTT2_52_PRIMES` for `b in {54..44}` (`L_f=51`, `F_0<=2^{63.9278}` B).
- **Unsigned Harvey `4p` (`k=54,55`) & `[0,p)` (`k=56`, `kernels_pt.s`, `0` errs):** `NTT3_55_PRIMES` (`prod=2^{183.7994}`, `39.65625<=39.70`, `18`, `133<=150`); `NTT3_56_PRIMES` (`prod=2^{185.0558}`, avg `44.15625<=44.20`, `136<=150`). `mul4_sb` (`105<=160`); `L_g=8`, `L_f=51` (`F_NODE_SP=33,267,214,297,347,988`).

## 3. CRT Norms, `cios8`+`reg_bingcd8` (`35,100`), CRT SM, `LD64B` BW (`5.87`) & `G_2`/Ate

- **CRT norms:** `C_NORM_G=8,130>=8,122`, `C_NORM_F=16,660>=16,654`. **`cios8`+`reg_bingcd8`:** `723` insns/mul -> `35,087<=35,100=C_SRT_G_LEAF`; 6/7-limb `f`-SRT (`F0_67_ON`, `CW+CW6` in `misc`).
- **CRT SM (`verify_crt_sm_r2`):** 24 quad (`508`b) + 12 lin (`254`b) mod `r^2`; `DESC.Bv(508)[0]=1,685` Ir -> **`sm<=2^{65.538607633}` u**.
- **`LD64B` Gram BW (`bw=(384,32)`, `TAB_R_CAP=1.00`, `_seg_mont4_cios=162<=167=LA_MONT4_IR`, 24/24 tests):** `5.8688<=5.87=C_UNIT_5`, `c_tail_z6=364>=357.34`. **`G_2` & Ate (`MONT5=286`):** `[x]Q_0<=5,422,256` Ir; Ate `<=40,297,005` Ir.

## 4. Descent Kernels, Pure-Int 12D `L^2`-LLL (`l2_12d`) + Exact Bareiss Fallback & 1-Rung T2 ECM

- **Descent Kernels (`kernels_v32.s`, `kernels_pt.s`, `0` errs):** `desc_zero16` (`10/256`), `_desc_bound_q2_line8` (`4.5+30/(0.70*sqrt(R))`, `60/60` tests, `max_ov=26.5<=30`, `theta_3^{12}/theta_3^{11}>=0.70958>=0.70`), `desc_scan8_u8` (`13/64`), `desc_sieve_hit` (`9+1.26=10.26=SIEVE_HIT`), `seg_mont2_cios` (`47<=48`), `seg_mont5_cios` (`286`), `seg_cios_gen`, `seg_bingcd_gen`, `seg_modinv_gen`.
- **Pure-Int 12D `L^2`-LLL (`fd_bounds.py::verify_v76_l2_12d`) + Live-Emulated `_l2_mac2_sh96` & `_l2_div2_sh96` (`kernels_pt.s`, `0` errs):** Fixed-point pure-int `L^2` w/ hard caps, exact Lovász+SR post-check (`|mu|<=0.52`, Lovász `>=num/den`), and deterministic exact Bareiss 12D fallback (`E6_LO=(173221..2780144)`: B2 `<=1.662e9`, boot `<=397.93B<=402B`, pair `<=20.30M`; 0 floats, 0 drops):
  - **2-limb ARMv8.7-A kernels (`kernels_pt.s`):** `_l2_mac2_sh96` (`<=26` Ir, `0` errs: signed 128x128 `>>96` MAC) and `_l2_div2_sh96` (`<=209` Ir, `0` errs: radix-`2^{32}` `clz`/`udiv` rounded `(s<<96+d//2)//d`).
  - **Pair-Setup (`p<=2^{59}`, 2D-Gauss + `l2_12d(301/400, P=96, F=8)`):** Caps `(600,1050,6800,24000)`, `8,192/8,192` zero fallbacks (`16/16` live default, `64/64` kernels); cap Ir `2,920,000` + 99.9% CP Bareiss fallback `17,110` = **`2,937,110<=3,000,000=PAIR_SETUP`**.
  - **Band-2 (`p<2^{63.5}`, 2D-Gauss + `l2_12d(241/250, P=96, F=8)`):** Caps `(800,1000,8800,30000)`, `4,096/4,096` real `ht_pool` orbits zero fallbacks (`16/16` live default, `64/64` kernels); cap Ir `3,630,000` + 99.9% CP Bareiss fallback `2,802,010` = **`6,432,010<=6,800,000=C_LAT_LLL`**.
  - **Boot (`p_BN254`, 2-stage `l2_12d`: `11/40,P=448 -> 9/10,P=128`):** S1 caps `(4000,12000,64000,240000)` limbs `(5,9,9,9,2,7)`, S2 caps `(600,700,7000,25000)` limbs `(3,6,6,3,1,2)`, `2,048/2,048` live BN254 boot lattices zero fallbacks (`4/4` live default, `16/16` kernels); conservative `mul_L`/`div_L` cap Ir `1.005e9` + 99.9% CP Bareiss fallback `1.355e9` = **`2,359,827,172<=2,600,000,000=FIX_LLL`**.
- **1-Rung T2 Suyama-12 ECM:** `525` targets / `563,461` intervals (`min_iv_ratio=1.005288`), `tdiv20`, `ECM RAM<=601.97 MiB`.

## 5. `kernels_pt.s`: Patch-Stencil Tables, Theorems A–B & `C_LAT_EXC`

55 `//@seg` + `2^{55}/2^{56}` NTTs + `_l2_mac2_sh96`/`_l2_div2_sh96`. Thm A (C1+C3+X -> 0 missed), Thm B (`lemma_e min=+1.961>0`, `Q/T<=1.005`, `exact_level_work_ir=162,651,294<=2^{27.30}=C_LAT_EXC`), `38/38` `t5` + `11/11` `pop` mutants caught, `0/4,096` at `0.50%`, `pt_light_ok=True`.
