# KERNELS.md: Scalar ARMv8.7-A `+ls64` (`-mgeneral-regs-only`, `simd=0`)

`-march=armv8.7-a+ls64 -mgeneral-regs-only`: `simd=0`, no NEON/SVE/DC ZVA/fp64/C/`x18`. Disclosed `exploratory-v1` `1`-Ir atomics: `STADDB`/`LDADD` (FEAT_LSE), `LD64B`/`ST64B` (FEAT_LS64, 8 even GPRs `t<=22`, `Xn%64==0`, NC). All 3 `.s` files (`kernels_v32.s`, `kernels_v58.s`, `kernels_pt.s`) compile w/0 warnings (`clang -O3 -arch arm64 -march=armv8.7-a+ls64 -mgeneral-regs-only -Wall -Wextra -c`) & are live-emulated (0 errs; `part="kernels"`/`"pt"`/`"hx"`).

## 1. Band-1, Band-2 (`b4->b3` Inc), `64x256 KiB` `EMIT8`/`EMIT9` & Scan (`kernels_v32.s`)

- **List Build & `bcast_ls64`:** `list_b1_p1_emit` `4.2656<=4.266`, `list_b1_apply_s2` `1.251` -> `5.517<=6.79`; `list_b2_p2_emit` `32.45<=33.6` (`4.266+1.16*32.45=41.91<=43.25`); `bcast_ls64` `1.03125<=1.035` Ir/16B; `b1_row_sec_emit` `30.89<=31.0`.
- **B1 `[2^{19},2^{43.50})`:** `b1_apply_256x` `1.251<=1.28`; `b1c_chord_emit` (`[36.5,43.50)`) `2.3975<=2.50` Ir/pt, `7.3696<=7.45` Ir/res (`C_B1C_ROW=25.7`).
- **64/64 `256 KiB` `EMIT8`/`EMIT9` + `b4->b3` (`[2^{43.50},2^{63.50}]`):** `R_A_MAX=465`, `64/64` `256 KiB` (`cp=32,759, T_m=8,184`, `0x30000/~0x3FFFF`, `p_overflow=0` `[2^{43},2^{62.5}]`, `80.1%` `EMIT8`); `emit8_lazy_flush_ls64` `1.6719<=1.75` + `emit8_epoch_flush`; `body_4->body_3` incremental `(c1,c0)` recurrence (`FP_CL[2]=70`, `FP_CL[3]=104`, `b43_inc_ok=True`, `PT_OLD_HAND=39`, `l3_counted=69`); `EMIT9` bit-15 `<=0.008` + `lat_apply_128x` `<=1.268`; `C_LAT_LEAF=5.760` (`4.503+1.257`).
- **Scan (`scale=1/3`):** `scan8_u8_zero16_ls64` (`773/4096=C_SCAN_G8`, `u8_max=173<=255`).

## 2. `P_min=19` `L_g=8` `g`-SRT (`sos8_sqr_v2`), Hybrid NTT, `NTT2` & Hensel-CRT SM

- **S1 (`stage1_bitlen_gate_g`, `SRT_G_KREJ=60.0`):** `B_1-60<=3*w_raw`, `14,327<=15,000` Ir.
- **S2 (`L_g=8`, `STAGEB_G_SP=2,026`, `497,392` B):** `sos8_sqr_v2_body` (`627` ops) + `reg_bingcd8` -> `34,223<=34,250=C_SRT_G_LEAF`.
- **Hybrid NTT (`kernels_v58.s`, `fd_bounds.py::verify_v58_ntt`) & `NTT2` (`model_bn254_v6.py::A3`):** `N<=2^{53}` Barrett-Shoup (`30.5`, `s53_handoff_ops=5`); `N>2^{53}` Lazy-Harvey `7p/8p` (`35.1`: `l8=122, l7=130, ls0=21, lr3=32, lq1=37, lr2=17`, `c_ntt3<=35.1, c_r3<=320`); `NTT2` on `NTT2_52_PRIMES` (`b in {54..44}`, `N*(2^b-1)^2<p_1 p_2`, `+512*N` for `N>2^{26}`), `L_f=51` `F_0` (`<=2^{63.8689}` B, `B_f=2^{63.50}`).
- **Hensel-Split CRT SM (`_verify_sm_hensel_crt_r2`, `sm_hensel_crt_r2_ok=True`):** 8-limb Montgomery mod `r^2 < 2^{508}` on 24 quadratics + 12 linear `g`-factors + CRT eval (`~70.1M` Ir), billed `SM_HENSEL_CRT_IR=80,000,000` Ir/rel -> `sm<=2^{65.403675}` u.

## 3. `+ls64` 2-Vec Normal-Equations BW LA (`G = D_R A^T D_L A`) & Pairing Output/Verify

- **`z6_spmv_ls64_2vec` (`bw=(64,8)`, `TAB_R_CAP=1.0`, `0` `x18`):** `L=0` guard (3 ops), 10-entry blocks (`5.30` Ir/entry/vec), `rem 1..9`, preserves `x19..x30`+`sp`: `L=100` `5.5058<=5.51=C_UNIT_5`, tail `470.26<=480.0=c_tail_z6`. Applied directly to unmodified post-merge CSR `M_sw` and CSC `M_sw^T` (zero `L_rec` Schur complement); dense `S_sw`, `S_sw^T`, `D_L`, `D_R` use live `seg_mont5_cios` (`286+34=320` Ir); dense 64-bit `X` (`64 x D`) mul-add priced at `48` Ir/entry (`26` actual scalar AArch64 ops: 5x `mul` + 5x `umulh` + 12x `adds/adcs` + 4x `ldr`, 6-limb accum, single mod-`r` reduction).
- **Pairing Output & Verify (`MONT5=286`):** Scalar mul `[x]Q_0 in G_2` (`<=5,422,256` Ir `<<2^{11.761903}` u in `output`) and optimal Ate pairing `e(P_0,[x]Q_0)==z` (`<=40,297,005` Ir `<2^{11.000001}` u in `verify`).

## 4. Descent (`4`-Op `EMIT8`), Pure-Int `48D O_48` `L^2` Boot & 1-Rung T2 ECM

Live-verified (`c6_adaptive.py`, `L<=20`, 0 errs): `desc_zero16` (`18/256`), `desc_scan8_u8` (`22/64`), 4-op `EMIT8` `desc_sieve_hit` (`4+1.257+0.21=5.467<=5.60=SIEVE_HIT`), `seg_mont2_cios` (`47<=48`), `seg_mont5_cios` (`286`), `seg_cios_gen`, `seg_bingcd_gen`, `seg_modinv_gen`.
Pure-integer hard-capped 3-stage `48D O_48` `L^2` (`l2_int_48d`, `prec=96`, caps `(40000,320000,85000)`, limbs `[8,12,12,8,6]`, `8/8` guards): `univ_boot_wc_ir_int=162,597,555,778<=165,000,000,000=FIX_LLL` (`<=2^{37.25}`, `boot_dp_fix_ir=174,948,889,152` Ir billed in full). 1-rung T2 Suyama-12 ECM: `232` targets, `tdiv20` (`82,025` primes), RAM `<=573.84 MiB`.

## 5. `kernels_pt.s`: Patch-Stencil (Levels 2..0), Theorems A & B

55 `//@seg` (`.altmacro`), live E2E (`pt_l3_next`, `lat_sync_apply`, `level3_pt`/`level3_fallback`).
**5.1 Prices:** Row `6`, cand `27`, hand-off `38`, empty `33`; builders 37, global 9; `PT_OLD_HAND=39` (`l3_counted=69`).
**5.2 Tables:** `node_L2` (`27`), `pt_handoff3` (`38`), 24B rows (`NULLSLOT=128`), period-9 `RTOWER`, `verify_in_place_atab_flush` (`4,088/4,089/4,090`).
**5.3 Thm A:** (1) C1: `|x_k|<=CV[k]-1`, `|C_k-2^32 c_k|<=K_k-1`. (2) `en_k(l_k)<=2^38 E_k/T` -> levels `11..3` accept `x`, `rem3>=2^38(T-sum_{j>=3}E_j)/T`. (3) `dm(j)<=l_2` & C3 -> `j in J3`. (4) `rem1=rem3-en_2(l_2)<=top3-s(j)<=top`. (5) `en_1(dmin(y))<=en_1(l_1)<=rem1<=top` -> row `y` exists w/`W(y)>D_0`, `lo(y)<=x_0-t_0<=hi(y)` (`>=1` margin). []
**5.4 Thm B:** C1: `|x_j|<=CV'[j]`, `|C_k-2^32 c_k|<=G_k=sum_{j>k}CV'[j]` (`k=0,1,2`). (a) `sum_{k>=2}E_k=(T/2^38)(2^38-rem1+sum_{k>=2}g_k)`, bounded by IH (`fd_bounds.py` `KAPPA=0.71`: `D1<=3.8938e-5<PT_D1/2^64`, Lemma E `min(k<=2)>0` for `p<2^{64},448.0<=R_a`, ellipsoid DP `_edp` `gb=2048` -> `exact_nodes<=17,722, fp_above<=20,101, I=9,216>=2*4,352, exact_level_work_ir=165,315,951<=2^{27.31}=C_LAT_EXC`) & `eta2<=1.00113<1.003`. (b) `(top-rem1)/2^38<=sigma3`. (c) `a_1 dmin(y)^2/2^64<=e1/2^38+lm_1`, `a_0 W(y)^2/2^64<=(top-e1)/2^38+lm_0`. (d) `(E_1+E_0)/T<=top/2^38+ex` => `Q/T<=1+D1+eta2+sigma3+ex`. []
