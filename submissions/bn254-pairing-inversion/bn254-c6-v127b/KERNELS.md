# KERNELS.md: Scalar ARMv8.7-A +ls64 Kernels (`kernels_v32.s`, `kernels_pt.s`)

All kernels live in `kernels_v32.s` and `kernels_pt.s` (`.arch armv8.7-a+ls64`, GPRs `x0..x30` excl. `x18`, `simd=0`, `clang -Wall -Wextra -Werror`: `0/0`), parsed and live-emulated (`0` errs, `isa_violations=0`).

## 1. Band-1, `512 KiB` `EMIT8`/`EMIT9` & `+ls64` Kernels

1. **`EMIT8`/`EMIT9` Band-2 (`kernels_pt.s`, `kernels_v32.s`, `v20_lat_b2.py`, `pt_verify.py`):** `8 B` `a_tab`, `RTOWER 8/9`, `handoff3` (`32`), `node_L2` (`22<=23`), `+ls64` FP `body_3` (`17`, PT L3 `59`), `body_4` (`75<=95`), `body_5..11` (`FP_CL=[24,71,67,95,74,72,70,68,66,64,62,95]`), 2-row `ld64b` (`PRICE_ROW=5`), `pt_flush_sync` (`14`). `512 KiB` `EMIT8` (`64` shells, `R_A_MAX=410`, `65,535` slots/owner, `E_0<=2^{63.9929}` B, `G in {64..32768}`, `e8_scan16_trigger=1.4375`, `e8_owner_drain+apply=110.25<=112.0`, `V_lo=2^{88.05}`, `D(O)>1.025 -> EMIT9`). `EMIT9` (`64 KiB`, `2^{60}` B slab, `1.27619<=1.277` Ir/hit, `0` hooks). Max 16-run `5.9674<=5.968=C_LAT_LEAF` (`C_LAT_EMIT=4.708`, `0/4,096` fallbacks, `PT_FB_EXC=0.074`, `PT_BUILD_IR=2^{27.08}>=2^{27.066}`).
2. **Band-1 (`[2^{19},2^{41})`, `C_LIST_B1=5.78`):** `N_L=2^{27}`, `256x b1_apply` (`1.251`), `C_B1_ROW=32.7`, 16B-desc 2-row `b1c_row` (`15.13<=15.15`, `p_cut=36`), `b1_row_sec` (`4.125<=4.13`), `list_p1+p2=5.7773<=5.78`.
3. **`+ls64` Scan/Zero/Bcast:** `init4_u8+desc_scan8_u8=53/256<=0.208=C_SCAN_ZERO`; `16x bcast_ls64=1.03125<=1.035`.

## 2. Live-Emulated NTT, CRT Norms, SRT, BW & `G_2`/Ate

- **NTT (`0` errs):** Signed-Shoup R4 (`k<=53`, `<=26.865<=26.87`, `NTT2_52`, `L_f=51`, `F_0<=2^{63.9278}` B); Harvey `4p` `NTT3_55` (`39.70`), `NTT3_56` (`44.20`); C28 `r4_c28_hoist_tw_x16` (`30.2344<=30.24`), `L_g=8, L_f=51`.
- **CRT/SRT/SM/BW/`G_2` (`0` errs):** 50b CRT (`4,316<=4,320`, `5,401<=5,410`); `+ls64` SRT (`24,209<=24,220`, `21,841<=21,850`, `19,473<=19,500`, `F0_67_ON`); CRT SM `sm<=2^{65.846017017}` u; Gram BW (`bw=(384,24)`, `_seg_mont4_cios=162<=167`, `C_UNIT_5=5.87`, `c_tail_z6=364`); `[x]Q_0<=5,422,256` Ir; Ate `<=40,297,005` Ir.

## 3. Descent Kernels, Bareiss LLL, 1-Rung T2 ECM & `kernels_pt.s`

- **Descent & Table-Free 12D Sphere FP (`exact_levels.py`, `0` errs, `0` PT tables, `R in [44..103]`):** `desc_zero16` (`34/1024`), `DB_F8` (`0.171875+140/(0.7087*R)`), `desc_scan8_u8` (`43/256`), `seg_mont2/5_cios` (`47/286`). 4D-owner/8D-payload FP (`S=2R+1<=207`): `desc_fp_leaf4` (`5.50`) + `0.25` flush + `desc_fp_apply8` (`2.50`) = `8.25=SIEVE_HIT`; `desc_fp_line<=20` (`32`), `desc_fp_node<=18`/`12` (`FP_DESC_NODES=(32,28..48)`, `1.05x`, `H-FP-D1 <=0.9337/0.9812`, `H-FP-D2` 6 trees in `default` `max=1.0244<=1.05`, 12 trees in `boot_evidence` `max=1.0122<=1.05`).
- **Bareiss 12D LLL & T2 ECM:** B2 `C_LAT_LLL=2^{27.78}>=230,031,892`; boot uncapped `FIX_LLL=41B>=39.97B` (`P(Abort)===0`, conservative `p_gate_lll=0.50` `2x` pure-integer Sylvester+RAM-box retry factor); pair `PAIR_SETUP_BY_LB[55..63]=7.766M..10.602M` (`+120k` Ir/prime explicitly charged in canonical ellipsoid bootstrap; live 9-stage `Q16` Bareiss Gram-LLL `max=2.622M=0.2583x` of `10.151M`). 1-rung T2 Suyama-12 ECM verified on all 534 Multi-LB DAG & canonical ellipsoid bootstrap targets (`tdiv20`, `RAM<=601.97 MiB`).
- **`kernels_pt.s` (Stage-1/2 PT):** 59 `//@seg` segments (`CW=26,PB=28,CW3=24,EB=26`, `DELTA=1.50%`, `lemma_e min=+1.961>0`, `Q/T<=1.015`, exact-node DP `32,229,101<=2^{24.95}=C_LAT_EXC`, `38/38` `t5` + `11/11` `pop` mutants, `0/4,096` fail, stress `1.33%` `0.07335<=0.074`).
