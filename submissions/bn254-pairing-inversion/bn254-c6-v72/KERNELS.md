# KERNELS.md: Scalar ARMv8.7-A +ls64 Kernels (`kernels_v32.s`, `kernels_pt.s`)

All kernels live in `kernels_v32.s` and `kernels_pt.s` (`.arch armv8.7-a+ls64`, scalar GPRs `x0..x30` excl. `x18`, `simd=0`, `clang -arch arm64 -march=armv8.7-a+ls64 -Wall -Wextra -c`: `0` errors/warnings). Every hot loop is parsed and live-emulated in `v32_verify.py`, `v25_verify.py`, `fd_bounds.py`, `c6_adaptive.py`, `descent_bn254_v6.py`, `pt_verify.py`, and `audit_bn_cm.py` (`0` errors, `isa_violations=0`).

## 1. Direct-Apply Band-1, All-64-Shell `EMIT8`/`EMIT9` & `+ls64` Kernels

1. **`EMIT8`/`EMIT9` Lattice Band-2 (`kernels_pt.s`, `kernels_v32.s`, `v20_lat_b2.py`, `pt_verify.py`):**
   - In-place `8 B` `a_tab[pack_a]` (`[slot_a+0]=&a_tab[pack_a]!=0`, `ptrs[]` deleted), hoisted `(p1,p0)` `body_3->body_4`, `RTOWER 8` (`EMIT8`: `3`/`4` ops, 0 `tbnz`) & `RTOWER 9` (`EMIT9`: `4`/`5` ops w/`tbnz #15`), `handoff3c` (`PRICE_HAND=38`), `node_L2` (`PRICE_CAND=26`), `pt_flush_sync`.
   - **All-64-Shell `EMIT8` (`p in [2^{41},2^{63.5}]`, `E8_INNER_SHELLS=64`, `stor_bound.R_A_MAX=415`):** Every shell holds `128 KiB` (`cap=16,375`, `T_m=4,088`; `E_0<=2^{62.6479}` B incl. `0.75` EiB `DUMMY_ARENA` & `8*N_sc` flush pointers). Exact integer LLL (`3/4 -> 24/25`) + zero-float GS DP `M_m=3*M_gs_ell_K(24)` certifies `p_overflow=0`. `emit8_lazy_flush` (`ld64b` + indirect `ldr`, `2.75` ops/bucket) flushes active buckets (`>=4,088`) via `e8_sync_apply` + `256x e8_apply` (`1.251`), amortized in `v20_lat_b2.py::e8_orbit_flush_ir` over the explicit current-geometry lower bound `I=2^{88.35}/p` (`E8_LOG2_V_LO=88.35 <= log2_V - 0.05 = 88.3679` and `<=(512/729)*Vol(E_{12}(391.0))/(12*p)=2^{88.4928}/p`, verified live in `e8_denom_le_current_pop_ok=True`; orbits with `D(I)>0.98` switch to `EMIT9`).
   - **`EMIT9` fallback & fresh strictly conservative `4,096`-orbit `ht_pool.b85` (`p_lat=41.0, lx2=63.5, R_a=391.00<=391.41`, `3/4 -> 24/25` Bareiss LLL):** `E9FLUSH`(2)+`pt_flush_sync`(13) (`<=0.008`) calls `lat_sync_apply` (`128x lat_apply` `1.268`). `4,096`-orbit `ht_pool.b85`: max `k_live=4` pooled bound across all 16 `HT_SEED_BASE` `6.2951<=6.296=C_LAT_LEAF` (`C_LAT_EMIT=5.036`, `C_LAT_APPLY=1.260`, `0/4,096` PT fallbacks at `0.50%`, `PT_FB_EXC=0.049>=0.04806`, `PT_ROWS=1.011>=1.01045`, `PT_CANDS=1.032>=1.03147`, `PT_EXTRA=0.0065>=0.00629`, `PT_BUILD_IR=2^{30.52}>=2^{30.515}`).
2. **Direct-Apply `256x` Band-1 (`[2^{19},2^{41.0})`, `C_LIST_B1=6.33`):** `N_L=2^{27}`, disjoint VA (`b1_disjoint_va_ok=True`), `256x b1_apply` (`1.251=C_HIT_LO`), `C_B1_ROW=32.7`, unsectored Band-1c (`p_cut=37.0`, `C_B1C_ROW=25.7`), half-range `x4` `list_p1` (`3.8047<=3.82`) + `16x list_b1_p2` (`2.515625`) = `6.3203<=6.33` (`P_B1_SPLIT=32.0`). `u8_scale=0.325` (`u8_thr_max=127<=128`, `u8_init_min=1>=0`, `u8_max_val=170<=255`, `wp_errs=0`).
3. **`64x` Constant-Byte `init8_u8`/`scan8_u8` & Broadcast:** `773/4096=0.188721=C_SCAN_G8`; `16x bcast_ls64` (`1.03125<=1.035` Ir/16B).

## 2. Live-Emulated `2^{53}` Barrett-Shoup (`29.55`), `2^{55}` Harvey `4p` (`39.70`), `2^{56}` Unsigned `[0,p)` (`44.20`) NTT & Extended `NTT2`

- **Signed Barrett-Shoup Radix-4 NTT (`k<=53`, `kernels_v32.s`, `v32_verify.py`, `0` errs):** `r4_4clamp_hoist_tw_x8` (`210` -> `29.53125<=29.55`), `r4_4clamp_hoist_tw_x4` (`106` -> `29.8125<=29.85`), `r4_s0_x2` (`52` -> `29.25<=29.85`), `ntt_pwise_mont` (`20.0`), `ntt3_crt_garner` (`77` -> `149.0<=150.0`), `ntt2_crt_garner` (`73/2=36.5` -> `80.5<=81.0`).
- **Extended `NTT2` (`model_bn254_v6.py::A3`):** Uses `NTT2_52_PRIMES` across `b in {54,52,50,48,46,44}` whenever `I<=2^{40}` and `I*(2^b-1)^2<p_1 p_2` (`L_f=51`, `F_0<=2^{63.9278}` B).
- **Unsigned Harvey `4p` Radix-4 NTT (`k=54,55`, `kernels_pt.s`, `fd_bounds.py::verify_ntt55_harvey4p`, `0` errs):** `NTT3_55_PRIMES=(116*2^{55}+1,69*2^{55}+1,57*2^{55}+1)` (`4p_i<2^{64}`, `prod=2^{183.7994}>2^{183}`): `r4_harvey4p_x8` (`282` -> **`39.65625<=39.70`**), `ntt_pwise_mont_u` (`18.0`), `ntt3_crt_garner_u` (`73` -> `133.0<=150.0`, `0` errs).
- **Unsigned `[0,p)` Radix-4 NTT (`k=56`, `kernels_pt.s`, `fd_bounds.py::verify_ntt55_harvey4p`, `0` errs):** `NTT3_56_PRIMES=(87*2^{56}+1,58*2^{56}+1,27*2^{56}+1)` (`2p_i<2^{64}`, `4p_2,4p_3<2^{64}`, `prod=2^{185.0558}>2^{184}`): `p_1` uses `[0,p)` `r4_harvey1p_x8` (`378` -> `53.15625`), `p_2,p_3` reuse `r4_harvey4p_x8` -> 3-prime avg **`bf56_rate=44.15625<=44.20`**; `ntt3_crt_garner_u56` (`76` -> `136.0<=150.0`, `0` errs).
- `mul4_sb` (`105<=160`); `L_g=8` on `B[j]` (`496 KiB <= 32 MiB`), `L_f=51` on `F_0` (`<=2^{63.9278}` B, `F_NODE_SP=33,267,214,297,347,988`).

## 3. CRT Norms, Register `cios8` + `reg_bingcd8` SRT Leaf (`35,100`), CRT SM (`Z/r^2Z`), `LD64B` BW LA (`5.87`) & `G_2`/Ate

- **CRT norms:** `C_NORM_G=8,130>=8,122`, `C_NORM_F=16,660>=16,654`.
- **Register-Resident Unsigned 8-Limb CIOS + `reg_bingcd8` (`kernels_v32.s`, `v32_verify.py::F0`, `0` errs):** `cios8` (`703+20=723` insns/mul) + `reg_bingcd8` -> **`35,087<=35,100=C_SRT_G_LEAF`**, 7-limb `f`-SRT at `AE=32,768`.
- **Exact CRT Degree-2/1 Schirokauer Maps (`verify_crt_sm_r2`, `crt_sm_r2_ok=True`):** 24 quadratic CRT factors (`epsilon_f=r^2-1`, `508` b) + 12 linear CRT factors (`epsilon_g=r-1`, `254` b) over 8-limb `Z/r^2Z` priced via proved `DESC.Bv(508)[0]=1,685` Ir (`6*1685+400=10,510` Ir/quad-mul, `2` muls/bit, `+10^6` Ir CRT eval/extraction) -> `2.675e8` Ir/rel, **`sm<=2^{65.596036665}` u**.
- **`LD64B` `Z[omega]` Cauchy-Binet Gram BW LA (`bw=(384,32)`, `TAB_R_CAP=1.00`, `MONT5=286` for `D_alpha`):** slope `2,817/(15*32)=5.8688<=5.87=C_UNIT_5`, `c_tail_z6=364.0>=357.34` (`0/200` errs).
- **`G_2` Output & Optimal Ate (`MONT5=286`):** `[x]Q_0<=5,422,256` Ir (`<< 2^{11.761903}` u); Ate `e(P_0,Q)==z<=40,297,005` Ir (`< 2^{11.000001}` u).

## 4. Descent Arithmetic, LS64 Kernels, Sylvester-Inertia Bareiss LLL & 1-Rung T2 ECM

- **Assembled descent kernels (`kernels_v32.s`, `0` errs):** `desc_zero16` (`10/256`), `desc_scan8_u8` (`13/64`), verbatim `v65`/`v68`/`v69` 9-op `tbnz` `desc_sieve_hit` (`9+1.26=10.26=SIEVE_HIT`), `seg_mont2_cios` (`47<=48`), `seg_mont5_cios` (`286`), `seg_cios_gen`, `seg_bingcd_gen`, `seg_modinv_gen`.
- **Sylvester-Inertia 2-Stage Bareiss 12D LLL (`fd_bounds.py::verify_g6_sylvester_eigs`, `ok=True`):** Exact `LDL^T` certificate `E6_LO=(173221,733621,890041,1193404,1935612,2780144)` (width `1`), matching every LLL stage sequence verbatim:
  - Lattice B2 (`p<2^{63.5}`, `3/4->24/25`, matches `v20_lat_b2.py` & `pt_verify.py`): **`C_LAT_LLL=2^{30.63}>=1,654,673,040`**.
  - Boot & `sq220` (`11/40->9/10`, matches `boot_dp.py` & `boot_dp.b85`): **`FIX_LLL=402B>=397,926,092,368`**, `sq220=4,334,170,434`.
  - Pair setup (`p<=2^{59}`, `1/2->3/4`): **`PAIR_SETUP=20.3M>=20,297,092`**.
- **1-Rung T2 Suyama-12 ECM (`TORSION=12, ECM_T2_PAD=0.05, SEPARATION=0.60, MR_ROUNDS=110`):** `525` targets / `563,461` intervals (`min_iv_ratio=1.005288`), `tdiv20`, `ECM RAM<=601.97 MiB`.

## 5. `kernels_pt.s`: Patch-Stencil Tables (Levels 2..0), Theorems A & B & Exact Ellipsoid-DP `C_LAT_EXC`

`kernels_pt.s` (55 `//@seg` segments + `2^{55}`/`2^{56}` NTTs) links `pt_l3_next` & `lat_sync_apply`. Prices: `PRICE_HAND=38`, `PRICE_CAND=26`, row `6`, empty `32`; `RTOWER 8`/`9` (`3/4`, `4/5` ops) + `E9FLUSH`(2)+`pt_flush_sync`(13) (`verify_in_place_atab_flush` live-verified).
- **Theorem A:** C1+C3+level-3 property X guarantee zero missed `x in E` with outward rounding. []
- **Theorem B & Exact Ellipsoid-DP `C_LAT_EXC`:** Downward induction + F1 (`Q>=1000*753729`) + F2 (`r_j>=(71/100)^j L_0` in `fd_bounds.py` at `Lg=63.5, R_a>=385.0`: `lemma_e min=+1.961>0`) + Minkowski sum give `Q/T<=1.005`. Exact integer ellipsoid DP (`d_k>=k/2`, `I=9,000>=2*4,352`) proves **`exact_nodes_per_orbit_max=17,849`** and **`exact_level_work_ir=162,651,294<=2^{27.30}=C_LAT_EXC`**. []
- **Mutants & fallback:** `part="pt"` checks `38/38` `t5` mutants + `11/11` `pop` mutants (`all_caught=True`); `pt_pop.py` at strictly conservative `Lg=63.5, R_a=391.00<=391.41` has `0/4,096` fail `0.50%` (max `eps=0.428%`), stress `0.414%` (`O=207`) has `5/4,096` (`Poisson 0.04806<=0.049=PT_FB_EXC`), population bounds `1.01045<=1.011`, `1.03147<=1.032`, `0.00629<=0.0065`, build bound `2^{30.515}<=2^{30.52}=PT_BUILD_IR`; `pt_light_ok` enforces live `0`-mismatch replay.
