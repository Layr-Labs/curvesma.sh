# KERNELS.md: Scalar ARMv8.7-A +ls64 Kernels (`kernels_v32.s`, `kernels_pt.s`)

All kernels live in `kernels_v32.s` and `kernels_pt.s` (`.arch armv8.7-a+ls64`, GPRs `x0..x30` excl. `x18`, `simd=0`, `clang -arch arm64 -march=armv8.7-a+ls64 -mgeneral-regs-only -Wall -Wextra -Werror -c`: `0/0`).

## 1. Band-1, `EMIT8`/`EMIT9`, 2-Tier PT & `+ls64` Kernels
- **Band-2 (`v20_lat_b2.py`, `pt_verify.py`):** `8 B` `a_tab`, `handoff3` (`PRICE_HAND=32`), `node_L2` (`22`, `PRICE_CAND=23`), `+ls64` FP `body_3` (`17`, PT L3 `59`), `body_4` (`75`), `FP_CL=[24,71,67,95,74,72,70,68,66,64,62,95]`, 64-shell `1,088 KiB` `EMIT8` (`139,255` slots/owner, `E_0<=2^{63.9131}` B, `e8_owner_drain` `4.0` empty / `25.25<=26.0` Ir/flush), `EMIT9` (`1.26921<=1.272` Ir/hit, `hooks_used=0`), 2-tier PT (`PT_SPLIT=2^{60}`, `DELTA=2.50%`, `D3=40` ppm, `PT_BUILD_IR=2^{27.57}/2^{25.16}`, `pooled_bound=6.1754<=6.195=C_LAT_LEAF`, stress `8/4,096` `0.06471<=0.065`).
- **Band-1 (`[2^{19},2^{40})`):** `N_L=2^{27}`, `C_LIST_B1=5.78` (`list_p1=3.2695`, `list_b1_p2=2.5078`), `C_B1C_ROW=21.15`, `C_B1_ROW_RUN=4.13`, `C_SCAN_ZERO=0.208` (`init4=10/256`, `desc_scan8=43/256`), `bcast_ls64` (`1.03125<=1.035` Ir/16B).

## 2. Live-Emul NTTs, CRT Norms, `TG-CSR` BW & Verification
- **NTTs (`0` errs):** Signed-Shoup radix-4 `k<=53` (`<=26.865<=26.87`, `ntt2/3_crt_garner` `47.5/91.0`); `F2_KS2=1` `F_0<=2^{63.3793}` B; Harvey `4p/1p` `NTT3_55<=39.70`, `NTT3_56<=44.20` (Garner `133/136<=150`), `r3/r5` (`30/67`, unsigned `288/744`).
- **CRT Norms & SM:** `C_NORM_G=8,130`, `C_NORM_F=16,660`, `cios8+reg_bingcd8` `26,374<=26,400=C_SRT_G_LEAF`; CRT SM `24` quad + `12` lin (`DESC.Bv(508)[0]=1,685`) -> `sm<=2^{63.864344731}`.
- **`TG-CSR` Gram BW (`bw=(256,32)`, `LA_MONT4_IR=167>=162`, `_tgcsr_ext32_loop`):** 32-vec `ld64b`/`st64b` (`|b|=4`: `18.46875<=18.50`; `|b| in [5,255]`: `22.43750<=22.45`), `C_UNIT_5=5.87`, `c_tail_z6=364`, `K5_CAP=13.50`, `mem_1own<=2^{59.3504}` B. `G_T` verify (`MONT5=286`): `<=2^{11.000001000}` u.

## 3. Descent Kernels, `_bareiss_swap_gen` & Bareiss LLL
- **Descent:** `desc_zero16` (`34/1024`), `_desc_bound_q2_line8`, Monge-DP `K=24` exact-trace D1 (`_D1_ROW_IR=92`, `lhs/rhs<=0.8115`, `max_stor<=2^{79.99}` B), uncapped Stage-4 Band-2 Q32/Q38 FP DFS (`FP_CL=[24..95]`, `1,960` Ir/exact-node, `leaf=9.0>=8.272`, bulk `SIEVE_HIT=43.0` + exact dual-certified Rank-6 tail reserve in `exact_levels.py`), `seg_mont2/5_cios` (`47/286`).
- **Generic `+ls64` `_bareiss_swap_gen`:** `6.00` Ir/limb (8-limb), `max_ir=94,261`, `0` errs.
- **Flow-Exact Multi-Stage Bareiss 12D LLL:** Stage-2 `15/16` (`C_LAT_LLL=2^{26.70}>109,018,671>=108,829,619`); Stage-4 pair `5/19->23/25` (`15,344,534+10.0M<=25,350,000=PAIR_SETUP`); boot uncapped `11/40->9/10` (`FIX_LLL=29B>=28,998,985,006`, `H-EB3<=1.42B`).
- **Det. `E_min` DP (`C_LAT_EXC=2^{25.79}`):** `min x^T G_6 x=753,729`, `E_min=2,083,306,956`, `<=27,939` exact nodes/orbit -> `57,836,226<=58,018,111<2^{25.79}`. `38/38` `t5` + `11/11` `pop` mutants caught.
