# KERNELS.md: Scalar ARMv8.7-A +ls64 Kernels (`kernels_v32.s`, `kernels_pt.s`)

All kernels live in `kernels_v32.s` and `kernels_pt.s` (`.arch armv8.7-a+ls64`, GPRs `x0..x30` excl. `x18`, `simd=0`, `clang -Wall -Wextra -Werror`: `0/0`). Every hot loop is parsed and live-emulated (`0` errs, `isa_violations=0`).

## 1. Band-1, All-64-Shell `448 KiB` `EMIT8`/`EMIT9` & `+ls64` Kernels

1. **`EMIT8`/`EMIT9` Band-2 (`kernels_pt.s`, `kernels_v32.s`, `v20_lat_b2.py`, `pt_verify.py`):**
   - `8 B` `a_tab`, `RTOWER 8/9`, `handoff3` (`PRICE_HAND=32`, `10/2/14`, `FR_L3PIN`), `node_L2` (`22`, `PRICE_CAND=23`, `bfxil`), `+ls64` FP `body_3` (`17`, PT L3 `59`), `body_4` (`75`, `FP_CL[3]=95`, pinned regs `x16,17,26..29` preserved), `body_5..11` (`FP_CL=[24,71,67,95,74,72,70,68,66,64,62,95]`), 2-row `ld64b` pair dispatch (`PRICE_ROW=5`, `ROWDISP=5/4/6`), `pt_flush_sync` (`14` -> `e9_spill_push`).
   - **All-64-Shell `448 KiB` `EMIT8` (`p in [2^{41},2^{63.5}]`, `E8_INNER_SHELLS=64`, `R_A_MAX=410`):** `448 KiB`/shell (`57,335` slots, `E_0<=2^{63.9505}` B). 7-stage Bareiss LLL + `M_s=3*M_gs_ell_K(24)` certifies `p_overflow=0` for `G in {64..16376}`; `C[a]` runs `e8_owner_drain`+`e8_sync_apply` (`4.0` empty; `25.25<=26.0` WC 7-hit tail). `D(O)=p*J_fix/V_lo+26/G` (`V_lo=2^{88.20}<V_reg`, `D(O)>1.02` -> `EMIT9`).
   - **`EMIT9` & `ht_pool.b85` (`CW=26,PB=28,CW3=24,EB=26`, `DELTA=1.50%`):** `e9_spill_push` (`17`, `64 KiB` stride) + `e9_owner_drain` (`apply_page` `5,148` + `19.17` -> **`1.27150<=1.272` Ir/hit**, `0` hooks, `12,777` hits). Max 16-seed **`5.9325<=5.933=C_LAT_LEAF`** (`C_LAT_EMIT=4.673`, `0` errs, `0/4,096` fallbacks, `PT_FB_EXC=0.050>=0.04981`, `PT_BUILD_IR=2^{27.19}>=2^{27.188}`).
2. **Direct-Apply `256x` Band-1 (`[2^{19},2^{41})`, `C_LIST_B1=5.78`):** `N_L=2^{27}`, disjoint VA, `256x b1_apply` (`1.251`), `C_B1_ROW=32.7`, 16B-desc `[J_start,(entry_off<<32)|tail_off]` 2-row `ld64b`/`st64b` + `ldp`-tail `b1c_row`/`b1c_apply`/`b1c_big` (`18` Ir/2 rows, `15.13<=15.15=C_B1C_ROW`, `p_cut=36`; `<8`-hit jump `b1c_t{r}`; `>=2048`-hit `b1c_big<=1.254`), 16x `b1_row_sec` (`4.125<=4.13`), `list_p1` (`3.2695<=3.28`) + `32x list_b1_p2` (`2.5078`) = `5.7773<=5.78` (`P_B1_SPLIT=31`). `u8_scale=0.325` (`thr_max=127, init_min=1, max_val=170, wp_errs=0`).
3. **`+ls64` Scan/Zero/Bcast:** `init8_u8`/`scan8_u8` `773/4096=0.188721`; `init4_u8` (`10/256`) + `desc_scan8_u8` (`43/256`) = `53/256<=0.208=C_SCAN_ZERO`; `16x bcast_ls64` (`1.03125<=1.035` Ir/16B).

## 2. Live-Emulated `2^{53}` (`26.87`), `2^{55}` (`30.24`/`39.70`), `2^{56}` (`44.20`) NTT & `NTT2`

- **2-Stage Signed-Shoup Radix-4 (`k<=53`, `kernels_v32.s`, `0` errs):** `ld64b`/`st64b` (`x16=398/366`, `x8=200/184`, `s0_x4=84`, `r2_s0=13/29`) -> `<=26.865<=26.87` Ir/`(N log2 N)` for `B in [5..53]`. `ntt_pwise_mont` (`6.0`), `ntt2/3_crt_garner` (`47.5<=48` / `91.0<=91`).
- **Extended `NTT2` (`AD`):** `NTT2_52_PRIMES=(1352820,1352670)*2^{40}+1` for `b in {54..44}` (`L_f=51`, `F_0<=2^{63.9278}` B).
- **Unsigned Harvey `4p` (`k=54,55`) & `[0,p)` (`k=56`, `kernels_pt.s`):** `NTT3_55=(116,69,57)*2^{55}+1` (`39.65625<=39.70`, `ntt_pwise_mont_u=18`, `crt=133<=150`); `NTT3_56=(87,58,27)*2^{56}+1` (`44.15625<=44.20`, `crt=136<=150`).
- **Signed Radix-3/5 (`0` errs):** `R3_51/R5_51` (`26.87`, `181/212`), `R3_54` (`39.7, 250>=241`); `r3/r5_shoup_signed` (`30/67`), unsigned `288/744`.
- **`+ls64` Centered C28 `r4_c28_hoist_tw_x16` (`30.24`) & `U`-Bit Packing (`U in [56..84]`, `0` errs):** On `T_55_354=(54,57,69)*2^{55}+1` (`M=2^{63}/p>=3.710`, `prod=2^{182.70}`), subtracting `p` in `K_S1C28`/`K_S2U28` maintains `|y|<=2.755p<2.80p<2^{63}` (`ir=430`, `9*430/128=30.2344<=30.24`; `P2_54` runs `26.87`). For `U in [56..63]`, `_ntt3_pack_u63` (`<=25` Ir/ch) + `_ntt3_unpack_u63` (`<=26` Ir/ch) cost `O=52*D*G+96*D`; for `U in [65..84]`, `_ntt3_pack_u` (`61`) + `_ntt3_unpack_u` (`<=28`) cost `O=90*D*G+96*D`.
- `mul4_sb` (`105<=160`); `L_g=8` (`496 KiB`), `L_f=51` (`F_NODE_SP=33,267,214,297,347,988`, `c_leaf=24,220/21,850/19,500`).

## 3. CRT Norms, `_srt_mont_red8`+`_srt_bingcd8`, CRT SM, `LD64B` BW (`5.87`) & `G_2`/Ate

- **50-Bit Split-Prime `+ls64` CRT Norms (`kernels_v32.s`, `c6_adaptive.py`, `0` errs):** `q_i=2^{50}-c_i` (`prod_10=500b>470.58b`, `prod_8=400b>395.53b`; totally complex `K_h => N_g,N_f>0`). `|a_k|<=510, |b_k|<=1022 => 6*1022*2^{50}<0.75*2^{63}` fits in signed `int64` with zero `umulh` (`K_D50`), 6-Ir REDC (`K_M50`), fused 128-bit REDC + `_crt_garner_50`: **`C_NORM_G=4,320>=4,316`**, **`C_NORM_F=5,410>=5,401`**.
- **`_exact_sq8`+`_srt_mont_red8` & `_srt_bingcd8` (`0` errs):** `482` Ir/sq (`9*482=4,338`). `_srt_bingcd8` (`27` odd-odd, `10` even, `16` io; `u'+v'=(u+v)/2 => N_odd<=B, N_odd+N_even<=2B`, WC `27B+10B+16`, live extremal `18,439/16,135/13,831`) -> **`24,209<=24,220=C_SRT_G_LEAF`**, **`21,841<=21,850=C_SRT_F7_LEAF`**, **`19,473<=19,500=C_SRT_F6_LEAF`**; `F0_67_ON`.
- **CRT SM (`verify_crt_sm_r2`):** 24 quad + 12 lin mod `r^2`; `DESC.Bv(508)[0]=1,685` -> `sm<=2^{65.512745118}` u.
- **`LD64B` Gram BW (`bw=(384,24)`, `_seg_mont4_cios=162<=167`):** `5.8688<=5.87=C_UNIT_5`, `c_tail_z6=364>=357.34`.
- **`G_2` & Ate (`MONT5=286`):** `[x]Q_0<=5,422,256` Ir; Ate `<=40,297,005` Ir.

## 4. Descent Kernels, Multi-Stage Bareiss LLL & 1-Rung T2 ECM

- **Kernels (`0` errs):** `desc_zero16` (`34/1024`), 8x `DB_F8` Citardauq `_desc_bound_q2_line8` (3-step Newton `isqrt`, monotonic rounding -> WC `<=0.171875*L+134.9<=0.171875*L+140.0`, live `134.609<=140.0`; 12D half-ball chord `>=0.70871*r` for `r in [2..117]` -> `0.171875+140/(0.7087*R)` Ir/cell on `R<20`), `desc_scan8_u8` (`43/256`), `desc_sieve_hit8` (`5.51<=5.99=SIEVE_HIT`), `seg_mont2/5_cios` (`47/286`), `seg_cios/bingcd/modinv_gen`.
- **Multi-Stage Bareiss 12D LLL (`kernels_pt.s`, `kernels_v32.s`, `fd_bounds.py`, `descent_bn254_v6.py`):** Abel-summation LP (`swap_back_sr_updates==0`, `_bareiss_chk_sr_d1/d2` `9/12`) + `+ls64` `_bareiss_vec_sub2x2_{1..12}` (`10..86`), `_bareiss_lsub_d1_4/d4/d8` (`11/34/67`), `_bareiss_mul8` (`273`), `_bareiss_div_knuth`, Möller-Granlund `_bareiss_div_u3d2_inv`/`u2d1_inv` (`48/20`), Hensel swaps `_bareiss_swap_u2d1/u3d1/u3d1g2/u3d2f1/u3d2/u4d2` (`80/116/126/154/177/228`): B2 7-stage **`C_LAT_LLL=2^{27.77}>=228,565,731`**; boot uncapped **`FIX_LLL=41B>=39,973,153,212`** (`P(Abort)===0`, `E[lll_ir]<=1.56B` under `H-EB3`); pair 8-stage **`PAIR_SETUP=8.323M>=8,322,133`**. Band-D1 `6D+6D` prefix-slice descent (`R>=20`) reuses live-emulated `list_p1`/`list_b1_p2`/`b1_line`/`b1c_row`/`b1c_apply`/`b1c_big` (`0` new kernels).
- **1-Rung T2 Suyama-12 ECM:** All DAG & 3-gate boot targets verified (`min_iv_ratio>=1.0052`), `tdiv20`, `ECM RAM<=601.97 MiB`.

## 5. `kernels_pt.s`: Patch-Stencil Tables, Theorems A–B & `C_LAT_EXC`

59 `//@seg` segments + `2^{55}/2^{56}` NTTs (`CW=26,PB=28,CW3=24,EB=26`, `PRICE_HAND=32, PRICE_CAND=23, PRICE_ROW=5, empty=28`; `ROWDISP=5/4/6`, `REGBYTES=891,648` B). Incremental `pt_pair` + `pt_e3_cell`/`pt_e3_build` -> **`PT_BUILD_IR=2^{27.19}>=2^{27.188}`** (`0` dev). **Thm A:** C1+C3+L3 -> zero missed points. **Thm B:** F1+F2 (`lemma_e min=+1.961>0`) -> `Q/T<=1.015`. **Exact-Node 2-Candidate Reduction & Live Kernels (`exact_levels.py`, `fd_bounds.py`, `0` errs):** When `B[k+1]>=T*B[k]` and `J<=2^{38}`, `(S,r)=divmod(-a,B[k+1])` restricts `2^{38}c^2<=J*p` to `D in {S,S+1}` (plus `D=S-1 -> rem=0` iff `r=0, J=2^{38}, B[k+1]=T*B[k]`). Live `+ls64` `_exact_mac8x1` (`52`), `_exact_mul16x1` (`65`), `_exact_sq8` (`164`), 2x `_exact_div1w` (`135` at `n=8`, `231` at `n=16`, multi-addback hit) bound each exact node at `1,693` -> `17,849*1,693+20,306*99+450=32,229,101<=32,411,444=2^{24.95}=C_LAT_EXC`. **Mutants:** `38/38` `t5` + `11/11` `pop` caught; `0/4,096` fail `1.50%`, stress `1.28%` (`0.04981<=0.050`), `pt_light_ok=True`.
