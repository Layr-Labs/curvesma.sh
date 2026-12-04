# KERNELS.md: Scalar ARMv8.7-A +ls64 Kernels (`kernels_v32.s`, `kernels_pt.s`)

All kernels live in `kernels_v32.s` and `kernels_pt.s` (`.arch armv8.7-a+ls64`, scalar GPRs `x0..x30` excl. `x18`, `simd=0`, `clang -arch arm64 -march=armv8.7-a+ls64 -Wall -Wextra -Werror -c`: `0` errs/warns). Every hot loop is parsed and live-emulated in `v32_verify.py`, `v25_verify.py`, `fd_bounds.py`, `c6_adaptive.py`, `descent_bn254_v6.py`, `pt_verify.py`, and `audit_bn_cm.py` (`0` errs, `isa_violations=0`).

## 1. Direct-Apply Band-1, All-64-Shell `EMIT8`/`EMIT9` & `+ls64` Kernels

1. **`EMIT8`/`EMIT9` Lattice Band-2 (`kernels_pt.s`, `kernels_v32.s`, `v20_lat_b2.py`, `pt_verify.py`):** In-place `8 B` `a_tab[pack_a]`, hoisted `(p1,p0)` `body_3->body_4`, `RTOWER 8` (`3`/`4` ops) & `RTOWER 9` (`4`/`5` ops), `handoff3c` (`PRICE_HAND=38`), `node_L2` (`PRICE_CAND=26`), `pt_flush_sync`. All-64-shell `EMIT8` (`E8_INNER_SHELLS=64`, `R_A_MAX=455`, `128 KiB` shells, `cap=16,375`, `T_m=4,088`, `E_0<=2^{63.0828}` B, `p_overflow=0`, `emit8_lazy_flush=2.75`, `256x e8_apply=1.251`). `4,096`-orbit `ht_pool.b85` (`p_lat=42.0, R_a=423.00<=423.58`, max 16-seed `5.9852<=5.986=C_LAT_LEAF`, `0/4,096` PT fallbacks at `0.50%`, `PT_FB_EXC=0.048>=0.04781`, `PT_BUILD_IR=2^{30.57}`).
2. **Direct-Apply `256x` Band-1 (`[2^{19},2^{42.0})`, `C_LIST_B1=6.33`):** `N_L=2^{27}`, disjoint VA, `256x b1_apply=1.251`, `C_B1_ROW=32.7`, `C_B1C_ROW=25.7` (`p_cut=37.0`), `list_p1=3.8047<=3.82` + `16x list_b1_p2=2.515625` = `6.3203<=6.33` (`P_B1_SPLIT=32.0`). `u8_scale=0.325` (`wp_errs=0`).
3. **`64x` `init8_u8`/`scan8_u8` & Broadcast:** `773/4096=0.188721=C_SCAN_G8`, `C_SCAN_ZERO=0.375` (`v32_verify.py` certified); `16x bcast_ls64=1.03125<=1.035`.

## 2. Live-Emulated `2^{53}` Barrett-Shoup (`29.55`), `2^{55}` Harvey `4p` (`39.70`), `2^{56}` Unsigned `[0,p)` (`44.20`) NTT & `NTT2`

- **Signed Barrett-Shoup Radix-4 (`k<=53`, `0` errs):** `r4_4clamp_hoist_tw_x8=29.53125<=29.55`, `r4_4clamp_hoist_tw_x4=29.8125<=29.85`, `r4_s0_x2=29.25<=29.85`, `ntt_pwise_mont=20.0`, `ntt3_crt_garner=149.0<=150.0`, `ntt2_crt_garner=80.5<=81.0`.
- **Extended `NTT2` (`model_bn254_v6.py::A3`):** `NTT2_52_PRIMES` across `b in {54..44}` (`L_f=51`, `F_0<=2^{63.9278}` B, exact 6/7-limb `CW6`/`CW` batches charged in `misc`).
- **Unsigned Harvey `4p` (`k=54,55`) & `[0,p)` (`k=56`) (`verify_ntt55_harvey4p`, `0` errs):** `bf55=39.65625<=39.70`, `bf56_rate=44.15625<=44.20`, `ntt3_crt_garner_u=133<=150`, `ntt3_crt_garner_u56=136<=150`.

## 3. CRT Norms, SRT Leaf (`35,100`), CRT SM (`Z/r^2Z`), 40-Vec `LD64B` BW LA & `_seg_mont4_cios` (`162<=167` Ir)

- **CRT norms:** `C_NORM_G=8,130>=8,122`, `C_NORM_F=16,660>=16,654`; `cios8`+`reg_bingcd8` (`35,087<=35,100=C_SRT_G_LEAF`, `6/7`-limb `f`-SRT at `AE=32,768`).
- **Exact CRT Deg-2/1 SM (`crt_sm_r2_ok=True`):** 24 quad + 12 lin over 8-limb `Z/r^2Z` (`Bv(508)[0]=1,685` Ir) -> **`sm<=2^{66.955702683}` u**.
- **40-Vec `LD64B` Cauchy-Binet Gram BW LA (`bw=(640,40)`, `LA_MONT4_IR=167`):** `C_UNIT_5=5.87>=5.8688`, `c_tail_z6=364.0>=357.34`, 4-limb CIOS `_seg_mont4_cios` (`24/24` tests PASS, `162<=167` Ir) -> **`la<=2^{72.021648105}` u**.
- **`G_T` Verification (`MONT5=286`):** `g^x==z` in `F_{p^{12}}` (`<=14,394,100` Ir `< 2^{11.000001}` u; JSON `{"x":"<64 lowercase hex>"}`).

## 4. Descent Arithmetic, Exact `R`-Radius `_desc_bound_q2_line8` (`4.5+30/(0.70*R)`), `O(k)`-Cached 48D `O_48` L2-LLL & 1-Rung T2 ECM

- **Assembled descent kernels (`0` errs):** `desc_zero16` (`10/256`), `desc_scan8_u8` (`13/64`), `desc_sieve_hit` (`9+1.26=10.26<=10.6`), `seg_mont2_cios` (`47<=48`), `seg_mont5_cios` (`286`), `seg_cios_gen`, `seg_bingcd_gen`, `seg_modinv_gen`, and **`_desc_bound_q2_line8` (`verify_v70_bound_and_mont4`, `128/128` tests `L=1..128` + `R=73,117` symmetric sweeps PASS, `0` errs):**
  - `adds xzr, x6, x6; adc x9, x9, x9; add x6, x6, x7; add x7, x7, x8` (`4.375<=4.5` Ir/cell, `max_ov=26.50<=30.0` Ir/line).
  - **64b Operand-Range Proof (`desc_bound_q2_range63_ok=True`):** `0<=q(x),thr<2^{63} => q(x)-(thr+1) in [-2^{63},2^{63}-1]`, Carry `=== 1` iff `q(x)<=thr` (live-tested at `R=73` `L=147`, `R=117` `L=235,237`, and `2^{62}`). On every Euclidean ball `R<=117` (`R^2<=13,689`), `0<=q(x)<=2*R^2+2*R+1=27,613<<2^{63}`.
  - Exact Kronecker-poly half-ball ratio `((C12(R)-1)//2)/(((C11(R)+1)//2)*R) >= 0.70870 >= 0.70` across ALL `R=20..117` (`R^2=400..13,689`), certifying **`bound_cell_ir(R) = 4.5 + 30.0/(0.70*R)`**.
- **Bareiss 12D LLL (`C_LAT_LLL=2^{30.64}`, `PAIR_SETUP=20.3M`) & Bit-Exact `O(k)`-Cached 48D `O_48` L2-LLL (`PC=160k, SRC=360k, GSO_J=1.3M, GSO_DOT=22M`, limbs `(5,9,12,7,4)`, `FIX_LLL=32e9>=30,483,760,000` Ir, `ok=True`)**.
- **1-Rung T2 Suyama-12 ECM (`TORSION=12, ECM_T2_PAD=0.05, SEPARATION=0.60, MR_ROUNDS=110`):** `tdiv20`, `ECM RAM<=601.97 MiB`.

## 5. `kernels_pt.s`: Patch-Stencil Tables (Levels 2..0), Theorems A & B & Exact Ellipsoid-DP `C_LAT_EXC`

`kernels_pt.s` (55 `//@seg` PT segments + `2^{55}`/`2^{56}` NTTs + `_desc_bound_q2_line8` + `_seg_mont4_cios`). Prices: `PRICE_HAND=38`, `PRICE_CAND=26`, row `6`, empty `32`; `RTOWER 8`/`9`, `E9FLUSH`(2)+`pt_flush_sync`(13). Thm A/B + ellipsoid DP (`lemma_e min=+3.126>0`, `exact_level_work_ir=162,651,294<=2^{27.30}`, `38/38` mutants, `0/4,096` fail `0.50%`, `PT_FB_EXC=0.048>=0.04781`).
