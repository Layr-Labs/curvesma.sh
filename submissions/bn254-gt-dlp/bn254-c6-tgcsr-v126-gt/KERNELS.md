# KERNELS.md: Scalar ARMv8.7-A +ls64 Kernels (`kernels_v32.s`, `kernels_pt.s`)

`.arch armv8.7-a+ls64`, GPRs `x0..x30` excl. `x18`, `simd=0`; `clang -arch arm64 -march=armv8.7-a+ls64 -mgeneral-regs-only -Wall -Wextra -Werror -c`: `0/0`. Hot loops parsed & live-emulated (`0` errs, `isa_violations=0`).

## 1. Band-1, `448 KiB` `EMIT8`/`EMIT9`, 2-Tier PT & `+ls64`

1. **Band-2 (`kernels_pt.s`, `kernels_v32.s`, `v20_lat_b2.py`, `pt_verify.py`):**
   - `8 B` `a_tab`, `RTOWER 8/9`, `handoff3` (`PRICE_HAND=32`), `node_L2` (`22`, `PRICE_CAND=23`, `bfxil`), `+ls64` `body_3` (`17`, PT L3 `59`), `body_4` (`75`), `body_5..11` (`FP_CL=[24,71,67,95,74,72,70,68,66,64,62,95]`), 2-row `ld64b` (`PRICE_ROW=5`, `ROWDISP=5/4/6`), `pt_flush_sync` (`14`->`e9_spill_push`).
   - **`EMIT8` (`p in [2^{41},2^{64}]`, `R_A_MAX=330`):** `57,335` slots (`E_0<=2^{63.0288}` B); 7-stage `24/25` Bareiss LLL + `M_s=3*M_gs_ell_K(24)` certifies `p_overflow=0` (`G in {64..16376}`); `e8_owner_drain`+`e8_sync_apply` (`4.0` empty, `25.25<=26.0` Ir/flush); `D(O)=p*J_fix/V_lo+26/G` (`V_lo=2^{84.50}<V_reg`, `>1.02`->`EMIT9`).
   - **2-Tier PT (`PT_SPLIT=2^{62}`, `DELTA=2.50%`), `EMIT9` & `ht_pool.b85`:** Tier-A `(26,28,24,26)` `1.50%` (`maxA=1.28%`, `PT_BUILD_IR=2^{27.35}>=2^{27.236}`); Tier-B `(26,30,24,28)` `2.50%` (`maxB=1.74%`, `PT_BUILD_IR_B=2^{25.05}>=2^{25.023}`). `EMIT9`: `e9_spill_push` (`17`) + `e9_owner_drain` (`5,148+19.17`->**`1.27150<=1.272` Ir/hit**, `hooks_used=0`). 16-seed max **`6.0946<=6.100=C_LAT_LEAF`** (`C_LAT_EMIT=4.840`, `0/4,096` fallbacks, stress `(1.22%,1.72%)` `5/4,096` `0.04790<=0.050=PT_FB_EXC`).
2. **Band-1 (`[2^{19},2^{41})`, `C_LIST_B1=5.78`):** `N_L=2^{27}`, disjoint VA, `256x b1_apply` (`1.251`), `C_B1_ROW=32.7`, `b1c_row`/`b1c_apply` (`21.13<=21.15=C_B1C_ROW`, `p_cut=36`), `16x b1_row_sec` (`4.125<=4.13`), `list_p1` (`3.2695<=3.28`)+`32x list_b1_p2` (`2.5078`)=`5.7773<=5.78` (`P_B1_SPLIT=31`), `u8_scale=0.325`.
3. **Scan/Bcast:** `init8_u8`/`scan8_u8` (`773/4096=C_SCAN_G8`); `init4_u8` (`10/256`)+`desc_scan8_u8` (`43/256`)=`53/256<=0.208=C_SCAN_ZERO`; `16x bcast_ls64` (`1.03125<=1.035` Ir/16B).

## 2. `2^{53}` (`26.87`), `2^{55}` (`39.70`), `2^{56}` (`44.20`) NTTs & 2-Stage `F_0`

- **Signed-Shoup (`k<=53`, `kernels_v32.s`, `0` errs):** `ld64b`/`st64b` 2-stage (`398/366`, `x8=200/184`, `s0=84/13/29`)->`<=26.865<=26.87` Ir/`(N log2 N)` (`B in [5..53]`); `ntt_pwise_mont` (`6.0`), Garner `47.5<=48`/`91.0<=91`.
- **`NTT2` & 2-Stage `F_0` (`F2_STAGE_ON=True`):** `NTT2_52_PRIMES=(1352820,1352670)*2^{40}+1`; Stage-1 (`p<=2^{62}`, `L_1=50`) + `2` Stage-2 batches (`(2^{62},2^{64}]`, `L_2=51`, `F2_CAP=198`)->**`F_0<=2^{63.2924}` B `<2^{64}` B**.
- **Unsigned Harvey (`k=54..56`, `kernels_pt.s`, `0` errs):** `NTT3_55` (`39.65625<=39.70`, Garner `133<=150`), `NTT3_56` (`44.15625<=44.20`, Garner `136<=150`); radix-3/5 (`30/67`, `R3_54` `39.7, lin=250>=241`, unsigned `288/744`), `mul4_sb` (`105<=160`), `L_g=8`, `c_leaf=26,400`.

## 3. CRT Norms, `cios8`+`reg_bingcd8`, CRT SM, `TG-CSR` (`5.87 / 18.50 / 22.45`) & `G_T` Verify

- **CRT & `cios8`:** `C_NORM_G=8,130>=8,122`, `C_NORM_F=16,660>=16,654`; `cios8` (`723`)+`reg_bingcd8` (`N_odd<=512`)->`26,374<=26,400=C_SRT_G_LEAF`; `F0_67_ON`. **CRT SM:** 24 quad (508b) + 12 lin (254b) mod `r^2` (`1,685` Ir)->**`sm<=2^{63.492370830}` u**.
- **`TG-CSR` `LD64B` Gram BW (`bw=(256,32)`, `LA_MONT4_IR=167>=162`, `_tgcsr_ext32_loop`):** $\{1,\omega_6,\omega_6-1\}$ terms: `5.8688<=5.87=C_UNIT_5` ($|b|\in\{1,2,3\}$) and live-emulated AAPCS64 `_tgcsr_ext32_loop(entries_ptr,n_entries,LO,MB)` (`HI=LO+1024`, `x19..x30`/`sp` saved, `ldp x14,x16,[sp]`, `0` errs, no `x18`, `0` unemulated caller insns): $|b|=4$ ($4(r-1)<2^{256}$) **`591/32=18.46875<=18.50=C_M4_TG`** (`N=1`; `17.92188` `N=8`), $|b|\in[5,255]$ **`718/32=22.43750<=22.45=C_SCALE_TG`** (`N=1`; `21.91797` `N=8`), empty `2` Ir (`358.842<=364.0=c_tail_z6`), `K5_CAP=10.1` (`2^{33}` max `8.9294`). **`G_T` verify (`MONT5=286`):** `<=2^{11.000001000}` u.

## 4. Descent, Flow-Exact `+ls64` Bareiss LLL & 1-Rung T2 ECM

- **Descent & Pulled-Back Exact-Q32 12D FP-DFS Band-2 (`0` errs):** `desc_zero16` (`34/1024`), Citardauq `_desc_bound_q2_line8` (`0.21875+148/(0.7087*R)`), `K=64` 6D+6D `B_1` (`verify_desc_b1_6d6d`, `116/116`, `25,880` hits, `max_stor<=2^{76.14}` B), `desc_scan8_u8` (`43/256`), **zero-PT pulled-back `(B_q h_p)·t=0 (mod p)` exact `body_2+k0_body` recurrence Q32 12D FP-DFS** (`PT_BUILD=0`: `v20_lat_b2.py` `Q,G,Ak,Al` [`rec_dominates_direct_errs=0`, `q32_missed_true_hits=0`, `u40_overflow_errs=0`], live `seg_top_2..seg_k0_skip` emulation [`24` trials (`8` `fast=2`), `asm_chord_errs=0`, `<=71+24*n_{k1}`, `asm_ir_errs=0`], `FP_CL` incl. empty chords + dual level-0 divided by `CELLS[R]/p`, `PAIR_SETUP=8.80M` + `SIEVE_HIT=46.0` under `H5-B2`; `25x6=150` HT across `12` `B_q` incl. `4` `plan59`-usable x `12` `(R,J)`: `max_pw_clamp_plus_3se=44.019<=46.0`, `traffic_weighted_pw_clamp_plus_3se=38.541<=46.0`), `seg_mont2/5_cios` (`47/286`).
- **Flow-Exact Bareiss 12D LLL (`+ls64 _bareiss_swap_gen`):** `swap_back_sr_updates==0`, `D[12]`, `_v_g6_min()`, `_bareiss_chk_sr_d1/d2` `9/12`, `_bareiss_vec_sub2x2_{1..12}`, `bsg_wc_allz`, `_u3d2_inv=49`, `_u2d1_inv=20`, Hensel `80..236`: B2 `24/25` WC **`C_LAT_LLL=2^{27.34}>=169,886,974>=169,303,054`**; boot WC **`FIX_LLL=41B>=28,998,985,006`** (scalar `40,692,920,651<=41B`, `H-EB3` `E[lll_ir]<=1.56B`); pair 8-stage **`PAIR_SETUP=8,800,000=5,618,115+31,885+3,150,000`** (`2,800+26,994=29,794<=31,885` pullback+Q32 setup WC). **ECM:** `936` / `963,733` intervals (`min_iv_ratio=1.005403`).

## 5. `kernels_pt.s`: 2-Tier PT, Thms A–B & `C_LAT_EXC`

59 `//@seg` + `2^{55}/2^{56}` NTTs (`REGBYTES=891,648` B): `PT_BUILD_IR=2^{27.35}>=2^{27.236}`, `PT_BUILD_IR_B=2^{25.05}>=2^{25.023}`. **Thms A–B:** C1+C3+L3->0 misses; F1+F2 (`[+22.742,+12.157,+0.584]>0`)->`Q/T<=1.015`. **Exact-Node DP (`exact_levels.py`, `fd_bounds.py`):** `<=17,849` exact nodes at `1,940<=1,960`->**`36,994,334<=37,230,973=2^{25.15}=C_LAT_EXC`**. **Mutants:** `38/38` `t5`+`11/11` `pop`; `pt_light_ok=pt_full_ok=True`.
