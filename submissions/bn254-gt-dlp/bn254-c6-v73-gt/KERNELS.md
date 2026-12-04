# KERNELS.md: Scalar ARMv8.7-A +ls64 Kernels (`kernels_v32.s`, `kernels_pt.s`)

All kernels live in `kernels_v32.s` and `kernels_pt.s` (`.arch armv8.7-a+ls64`, scalar GPRs `x0..x30` excl. `x18`, `simd=0`, `clang -arch arm64 -march=armv8.7-a+ls64 -Wall -Wextra -Werror -c`: `0` errors/warnings). Every hot loop is parsed and live-emulated in `v32_verify.py`, `v25_verify.py`, `fd_bounds.py`, `c6_adaptive.py`, `descent_bn254_v6.py`, `pt_verify.py`, and `audit_bn_cm.py` (`0` errors, `isa_violations=0`).

## 1. Direct-Apply Band-1, All-64-Shell `EMIT8`/`EMIT9` & `+ls64` Kernels

1. **`EMIT8`/`EMIT9` Lattice Band-2 (`kernels_pt.s`, `kernels_v32.s`, `v20_lat_b2.py`, `pt_verify.py`):**
   - In-place `8 B` `a_tab[pack_a]` (`[slot_a+0]=&a_tab[pack_a]!=0`, `ptrs[]` deleted), hoisted `(p1,p0)` `body_3->body_4`, `RTOWER 8` (`EMIT8`: `3`/`4` ops, 0 `tbnz`) & `RTOWER 9` (`EMIT9`: `4`/`5` ops w/`tbnz #15`), `handoff3c` (`PRICE_HAND=38`), `node_L2` (`PRICE_CAND=26`), `pt_flush_sync`.
   - **All-64-Shell `EMIT8` (`p in [2^{42},2^{64}]`, `E8_INNER_SHELLS=64`, `stor_bound.R_A_MAX=455`):** Every shell holds `128 KiB` (`cap=16,375`, `T_m=4,088`; `E_0<=2^{63.0828}` B). Exact integer LLL (`3/4 -> 24/25`) + zero-float GS DP `M_m=3*M_gs_ell_K(24)` certifies `p_overflow=0`. `emit8_lazy_flush` (`ld64b` + indirect `ldr`, `2.75` ops/bucket) flushes active buckets (`>=4,088`) via `e8_sync_apply` + `256x e8_apply` (`1.251`).
   - **`EMIT9` fallback & `4,096`-orbit `ht_pool.b85` (`p_lat=42.0, R_a=423.00<=423.58`):** Max `k_live=4` pooled bound across all 16 `HT_SEED_BASE` `5.9852<=5.986=C_LAT_LEAF` (`C_LAT_EMIT=4.726`, `C_LAT_APPLY=1.260`, `0/4,096` PT fallbacks at `0.50%`, `PT_FB_EXC=0.048>=0.04781`, `PT_BUILD_IR=2^{30.57}>=2^{30.564}`).
2. **Direct-Apply `256x` Band-1 (`[2^{19},2^{42.0})`, `C_LIST_B1=6.33`):** `N_L=2^{27}`, disjoint VA (`b1_disjoint_va_ok=True`), `256x b1_apply` (`1.251=C_HIT_LO`), `C_B1_ROW=32.7`, unsectored Band-1c (`p_cut=37.0`, `C_B1C_ROW=25.7`), half-range `x4` `list_p1` (`3.8047<=3.82`) + `16x list_b1_p2` (`2.515625`) = `6.3203<=6.33` (`P_B1_SPLIT=32.0`). `u8_scale=0.325` (`u8_thr_max=127<=128`, `u8_init_min=1>=0`, `u8_max_val=170<=255`, `wp_errs=0`).
3. **`64x` Constant-Byte `init8_u8`/`scan8_u8` & Broadcast:** `773/4096=0.188721=C_SCAN_G8`, **`C_SCAN_ZERO=0.375`** (`v32_verify.py` certified); `16x bcast_ls64` (`1.03125<=1.035` Ir/16B).

## 2. Live-Emulated `2^{53}` Barrett-Shoup (`29.55`), `2^{55}` Harvey `4p` (`39.70`), `2^{56}` Unsigned `[0,p)` (`44.20`) NTT & Extended `NTT2`

- **Signed Barrett-Shoup Radix-4 NTT (`k<=53`, `kernels_v32.s`, `v32_verify.py`, `0` errs):** `r4_4clamp_hoist_tw_x8` (`29.53125<=29.55`), `r4_4clamp_hoist_tw_x4` (`29.8125<=29.85`), `r4_s0_x2` (`29.25<=29.85`), `ntt_pwise_mont` (`20.0`), `ntt3_crt_garner` (`149.0<=150.0`), `ntt2_crt_garner` (`80.5<=81.0`).
- **Extended `NTT2` (`model_bn254_v6.py::A3`):** `NTT2_52_PRIMES` across `b in {54,52,50,48,46,44}` whenever `I<=2^{40}` and `I*(2^b-1)^2<p_1 p_2` (`L_f=51`, `F_0<=2^{63.9278}` B, exact 6-limb `CW6` for `<=384`b buckets and 7-limb `CW` above `384`b, both tail batches charged in `misc`).
- **Unsigned Harvey `4p` (`k=54,55`) & `[0,p)` (`k=56`) Radix-4 NTT (`kernels_pt.s`, `fd_bounds.py::verify_ntt55_harvey4p`, `0` errs):** `bf55=39.65625<=39.70`, `bf56_rate=44.15625<=44.20`, `ntt3_crt_garner_u` (`133<=150`), `ntt3_crt_garner_u56` (`136<=150`).

## 3. CRT Norms, Register `cios8` + `reg_bingcd8` SRT Leaf (`35,100`), CRT SM (`Z/r^2Z`), 40-Vec `LD64B` BW LA & `_seg_mont4_cios` (`162<=167` Ir)

- **CRT norms:** `C_NORM_G=8,130>=8,122`, `C_NORM_F=16,660>=16,654`.
- **Register-Resident Unsigned 8-Limb CIOS + `reg_bingcd8` (`kernels_v32.s`, `0` errs):** `35,087<=35,100=C_SRT_G_LEAF`, `6/7`-limb `f`-SRT at `AE=32,768`.
- **Exact CRT Degree-2/1 Schirokauer Maps (`verify_crt_sm_r2`, `crt_sm_r2_ok=True`):** 24 quadratic CRT factors + 12 linear CRT factors over 8-limb `Z/r^2Z` (`DESC.Bv(508)[0]=1,685` Ir) -> **`sm<=2^{66.955702683}` u**.
- **40-Vec `LD64B` `Z[omega]` Cauchy-Binet Gram BW LA (`bw=(640,40)`, `TAB_R_CAP=1.00`, `LA_MONT4_IR=167`):** slope `5.8688<=5.87=C_UNIT_5`, `c_tail_z6=364.0>=357.34`, and **new 4-limb CIOS Montgomery multiplication mod `r < 2^{254}` (`5*r < 2^{256}`) `_seg_mont4_cios` (`kernels_pt.s`, `fd_bounds.py::verify_v70_bound_and_mont4`, `24/24` exact tests PASS, `0` errs, `162 <= 167 = LA_MONT4_IR` Ir)** replacing `MONT5=286` in `D_alpha` -> **`la<=2^{72.021648105}` u**.
- **`G_T` Verification (`MONT5=286`):** 254-bit square-and-multiply `g^x==z` in `F_{p^{12}}` (`<=14,394,100` Ir `< 2^{11.000001}` u; output JSON `{"x":"<64 lowercase hex>"}`).

## 4. Descent Arithmetic, `_desc_bound_q2_line8` (`4.5+30/(0.70*sqrt(R))`), 48D `O_48` L2-LLL & 1-Rung T2 ECM

- **Assembled descent kernels (`kernels_v32.s`, `kernels_pt.s`, `0` errs):** `desc_zero16` (`10/256`), `desc_scan8_u8` (`13/64`), verbatim 9-op `tbnz` `desc_sieve_hit` (`9+1.26=10.26<=10.6=SIEVE_HIT`), `seg_mont2_cios` (`47<=48`), `seg_mont5_cios` (`286`), `seg_cios_gen`, `seg_bingcd_gen`, `seg_modinv_gen`, and **new unconditional 8-cell quadratic-difference line-bound kernel `_desc_bound_q2_line8` (`kernels_pt.s`, `fd_bounds.py::verify_v70_bound_and_mont4`, `128/128` exact tests `L=1..128` PASS, `0` errs):**
  - Evaluates exact quadratic residue test along every `x_0` sieve line via `adds xzr, x6, x6; adc x9, x9, x9; add x6, x6, x7; add x7, x7, x8` (`4.375 <= 4.5` Ir/cell, exact `0..7` tail, zero fast-path/fallback, `max(steps+3 - 4.5*L) = 26.50 <= 30.0` Ir/line).
  - **Exact 64-bit Non-Wrapping Operand-Range Proof (`desc_bound_q2_range63_ok=True`):** Whenever `0 <= q(x) < 2^{63}` and `0 <= thr < 2^{63}`, the shifted accumulator satisfies `q(x) - (thr + 1) in [-2^{63}, 2^{63}-1]`, so `adds xzr, x6, x6` sets Carry (`bit 63`) `=== 1` iff `q(x) <= thr` with zero 64-bit wraparound (live-tested up to `2^{62}` in `fd_bounds.py`). On every production 12D descent ball `R <= 117`, `A=1, B=0, 0<=C<=117, |x|<=11` gives `0 <= q(x) <= 238 << 2^{63}`.
  - Exact integer theta-series ratio `theta_3(q)^{11}/theta_3(q)^{12}` verified `min = 0.70958 >= 0.70` across `R = 9..117` (average line length `>= 0.70*sqrt(R)`), certifying **`bound_cell_ir(R) = 4.5 + 30.0/(0.70*sqrt(R))`** (`8.46..18.79` Ir/cell vs `_BC0 = 24.0` Ir).
- **Sylvester-Inertia 2-Stage Bareiss 12D LLL (`C_LAT_LLL=2^{30.64}`, `PAIR_SETUP=20.3M`) & Enforced 48D `O_48` L2-LLL (`boot_dp.py::verify_o48_order_and_l2`, `PC=160,000, SRC=360,000`, limbs `(5,9,12,7,4)`, `FIX_LLL=170e9 >= 165,792,560,000` Ir, `ok=True`)**.
- **1-Rung T2 Suyama-12 ECM (`TORSION=12, ECM_T2_PAD=0.05, SEPARATION=0.60, MR_ROUNDS=110`):** `tdiv20`, `ECM RAM<=601.97 MiB`.

## 5. `kernels_pt.s`: Patch-Stencil Tables (Levels 2..0), Theorems A & B & Exact Ellipsoid-DP `C_LAT_EXC`

`kernels_pt.s` (55 `//@seg` PT segments + `2^{55}`/`2^{56}` NTTs + `_desc_bound_q2_line8` + `_seg_mont4_cios`) links `pt_l3_next` & `lat_sync_apply`. Prices: `PRICE_HAND=38`, `PRICE_CAND=26`, row `6`, empty `32`; `RTOWER 8`/`9` (`3/4`, `4/5` ops) + `E9FLUSH`(2)+`pt_flush_sync`(13) (`verify_in_place_atab_flush` live-verified). Theorem A + Theorem B + exact integer ellipsoid DP (`lemma_e min=+3.126>0`, `exact_nodes_per_orbit_max=17,849`, `exact_level_work_ir=162,651,294<=2^{27.30}=C_LAT_EXC`, `38/38` mutants caught, `0/4,096` fail `0.50%`, `PT_FB_EXC=0.048>=0.04781`).
