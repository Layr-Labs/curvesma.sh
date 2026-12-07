# KERNELS.md: Scalar ARMv8.7-A +ls64 Kernels (`kernels_v32.s`, `kernels_pt.s`)

All kernels live in `kernels_v32.s` and `kernels_pt.s` (`.arch armv8.7-a+ls64`, GPRs `x0..x30` excl. `x18`, `simd=0`, `clang -Wall -Wextra -Werror`: `0/0`). Every hot loop is parsed and live-emulated (`0` errs, `isa_violations=0`).

## 1. Band-1, All-64-Shell `512 KiB` `EMIT8`/`EMIT9` & `+ls64` Kernels

1. **`EMIT8`/`EMIT9` Band-2 (`kernels_pt.s`, `kernels_v32.s`, `v20_lat_b2.py`, `pt_verify.py`):**
   - `8 B` `a_tab`, `RTOWER 8/9`, `handoff3` (`PRICE_HAND=32`), `node_L2` (`22`, `PRICE_CAND=23`, `bfxil`), `+ls64` FP `body_3` (`17`, PT L3 `59`), `body_4` (`75`, `FP_CL[3]=95`, pinned regs preserved), `body_5..11` (`FP_CL=[24,71,67,95,74,72,70,68,66,64,62,95]`), 2-row `ld64b` pair dispatch (`PRICE_ROW=5`, `ROWDISP=5/4/6`), `pt_flush_sync` (`14` -> `e9_spill_push`).
   - **All-64-Shell `512 KiB` `EMIT8` (`p in [2^{41},2^{64.0}]`, `E8_INNER_SHELLS=64`, `R_A_MAX=410`):** `512 KiB`-aligned `P_a` (`65,535` slots/owner, `E_0<=2^{63.9929}` B), triggers `G in {64..32768}`, `e8_scan16_trigger` (`1.4375` Ir/empty), `e8_owner_drain+e8_sync_apply` (`110.25<=112.0` Ir/flush). `D(O)=p*J_fix/V_lo+112/G` (`V_lo=2^{88.05}`, `D(O)>1.025` -> `EMIT9`).
   - **`EMIT9` & `ht_pool.b85` (`CW=26,PB=28,CW3=24,EB=26`, `DELTA=1.50%`):** `e9_spill_push` (`17`, `64 KiB` stride, `2^{60}` B slab) + `e9_owner_drain` (`1.27619<=1.277` Ir/hit, `0` hooks). Max 16-seed **`5.9674<=5.968=C_LAT_LEAF`** (`C_LAT_EMIT=4.708`, `0/4,096` fallbacks, `PT_FB_EXC=0.074`, `PT_BUILD_IR=2^{27.19}`).
2. **Direct-Apply `256x` Band-1 (`[2^{19},2^{41})`, `C_LIST_B1=5.78`):** `N_L=2^{27}`, disjoint VA, `256x b1_apply` (`1.251`), `C_B1_ROW=32.7`, 16B-desc 2-row `b1c_row` (`15.13<=15.15=C_B1C_ROW`, `p_cut=36`), 16x `b1_row_sec` (`4.125<=4.13`), `list_p1` (`3.2695`) + `32x list_b1_p2` (`2.5078`) = `5.7773<=5.78`.
3. **`+ls64` Scan/Zero/Bcast:** `init4_u8` (`10/256`) + `desc_scan8_u8` (`43/256`) = `53/256<=0.208=C_SCAN_ZERO`; `16x bcast_ls64` (`1.03125<=1.035`).

## 2. Live-Emulated `2^{53}` (`26.87`), `2^{55}` (`30.24`/`39.70`), `2^{56}` (`44.20`) NTT & `NTT2`

- **2-Stage Signed-Shoup Radix-4 (`k<=53`, `0` errs):** `ld64b`/`st64b` (`x16=398/366`, `x8=200/184`, `s0_x4=84`, `r2_s0=13/29`) -> `<=26.865<=26.87` Ir/`(N log2 N)`. `ntt_pwise_mont` (`6.0`), `ntt2/3_crt_garner` (`48`/`91`).
- **Extended `NTT2`:** `NTT2_52_PRIMES=(1352820,1352670)*2^{40}+1` (`L_f=51`, `F_0<=2^{63.9278}` B).
- **Unsigned Harvey `4p` (`k=54,55`) & `[0,p)` (`k=56`, `kernels_pt.s`):** `NTT3_55` (`39.70`, `crt=150`); `NTT3_56` (`44.20`, `crt=150`); `R3_51/R5_51` (`26.87`), `R3_54` (`39.7, 250`).
- **`+ls64` Centered C28 `r4_c28_hoist_tw_x16` (`30.24`) & `U`-Bit Packing (`U in [56..84]`, `0` errs):** `T_55_354=(54,57,69)*2^{55}+1` (`ir=430`, `30.2344<=30.24`). `_ntt3_pack/unpack_u63` (`25/26`), `_ntt3_pack/unpack_u` (`61/28`). `L_g=8`, `L_f=51`, `c_leaf=24,220/21,850/19,500`.

## 3. CRT Norms, `_srt_mont_red8`+`_srt_bingcd8`, CRT SM, `LD64B` BW (`5.87`) & `G_2`/Ate

- **50-Bit Split-Prime `+ls64` CRT Norms (`0` errs):** `C_NORM_G=4,320>=4,316`, `C_NORM_F=5,410>=5,401`.
- **`_exact_sq8`+`_srt_mont_red8` & `_srt_bingcd8` (`0` errs):** `24,209<=24,220`, `21,841<=21,850`, `19,473<=19,500`; `F0_67_ON`.
- **CRT SM (`verify_crt_sm_r2`):** `DESC.Bv(508)[0]=1,685` -> `sm<=2^{65.512745118}` u.
- **`LD64B` Gram BW (`bw=(384,24)`, `_seg_mont4_cios=162<=167`):** `C_UNIT_5=5.87`, `c_tail_z6=364`.
- **`G_2` & Ate (`MONT5=286`):** `[x]Q_0<=5,422,256` Ir; Ate `<=40,297,005` Ir.

## 4. Descent Kernels, Multi-Stage Bareiss LLL & 1-Rung T2 ECM

- **Kernels (`0` errs):** `desc_zero16` (`34/1024`), 8x `DB_F8` Citardauq `_desc_bound_q2_line8` (`0.171875+140/(0.7087*R)`), `desc_scan8_u8` (`43/256`), `seg_mont2/5_cios` (`47/286`).
- **Table-Free Stage-4 12D Euclidean Sphere Fincke-Pohst Kernels (`exact_levels.py::verify_desc_fp_emu`, `0` errs, `0` PT tables, `0` Stage-1/2 transfer, full `R in [44..103]`):** 4D-owner/8D-payload mixed-radix addressing (`S=2R+1<=207`): `desc_fp_leaf4` (`5.50`) + `0.25` flush + `desc_fp_apply8` (`2.50`) = **`8.25=SIEVE_HIT`** Ir/leaf; `desc_fp_line<=20` (charged `32`), `desc_fp_node<=18` accepted / `<=12` rejected `q_>rm` (charged `FP_DESC_NODES=(32,28..48)`, `1.05x` envelope; `H-FP-D1` verified individually per-`k` `<=0.9306` & per-`(k,bin)` `<=0.9520` across 64 `L_q` lattices; `H-FP-D2` verified on `12` zero-float trees spanning `[44..103]`, `445,181` leaves, `196` rejected `q_>rm` charged full `FP_DESC_NODES[k]`, `obs_ov_with_rej/dl_ov max=1.0122<=1.05`, exact sphere zero-miss).
- **Multi-Stage `+ls64` Bareiss 12D LLL:** B2 7-stage **`C_LAT_LLL=2^{27.78}>=230,031,892`**; boot uncapped **`FIX_LLL=41B>=39,973,153,212`** (`P(Abort)===0`; `H-EB3` mean `C_LLL_EB=1.56B` backed by `4,096` live runs); pair 8-stage **`PAIR_SETUP_BY_LB[55..63]=7,766,000..10,602,000`** (`8,343,000` @59b; `10,602,000` @63b, incl. `20,000` GS setup).
- **1-Rung T2 Suyama-12 ECM:** All 504 Multi-LB DAG & 9-gate boot ECM targets verified, `tdiv20`, `ECM RAM<=601.97 MiB`.

## 5. `kernels_pt.s`: Stage-1/2 Patch-Stencil Tables, Theorems A–B & `C_LAT_EXC`

59 `//@seg` segments + `2^{55}/2^{56}` NTTs (`CW=26,PB=28,CW3=24,EB=26`, `PRICE_HAND=32, PRICE_CAND=23, PRICE_ROW=5, empty=28`, `PT_BUILD_IR=2^{27.19}>=2^{27.066}`). **Thm A/B:** C1+C3+L3 -> zero missed points; F1+F2 (`lemma_e min=+1.961>0`) -> `Q/T<=1.015`. **Exact-Node 2-Candidate Reduction:** `1,693` Ir/node -> `32,229,101<=2^{24.95}=C_LAT_EXC`. **Mutants:** `38/38` `t5` + `11/11` `pop`; `0/4,096` fail `1.50%`, stress `1.33%` (`0.07335<=0.074`).
