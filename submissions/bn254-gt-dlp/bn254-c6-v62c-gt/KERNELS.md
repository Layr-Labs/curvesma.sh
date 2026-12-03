# KERNELS.md: Scalar ARMv8.7-A `+ls64` (`-mgeneral-regs-only`, `simd=0`)

`-march=armv8.7-a+ls64 -mgeneral-regs-only`: `simd=0`, no NEON/SVE/DC ZVA/fp64/C/`x18`. Disclosed `exploratory-v1` `1`-Ir atomics: `STADDB`/`LDADD` (FEAT_LSE), `LD64B`/`ST64B` (FEAT_LS64, 8 even GPRs `t<=22`, `Xn%64==0`, NC). All 3 `.s` files (`kernels_v32.s`, `kernels_v58.s`, `kernels_pt.s`) compile w/0 warnings (`clang -O3 -arch arm64 -march=armv8.7-a+ls64 -mgeneral-regs-only -Wall -Wextra -c`) & are live-emulated (0 errs; `part="kernels"`/`"pt"`/`"hx"`).

## 1. Band-1, Band-2, `EMIT8`/`EMIT9` & Scan (`kernels_v32.s`)

- **List Build & `bcast_ls64`:** `list_b1_p1_emit` `4.2656<=4.266`, `list_b1_apply_s2` `1.251` -> `5.517<=6.79`; `list_b2_p2_emit` `32.45<=33.6` (`4.266+1.16*32.45=41.91<=43.25`); `bcast_ls64` `1.03125<=1.035` Ir/16B; `b1_row_sec_emit` `30.89<=31.0`.
- **Direct-Apply B1 `[2^{19},2^{44.00})`:** `b1_apply_256x` `1.251<=1.28`; `b1c_chord_emit` (`[37.5,44.00)`) `2.3975<=2.50` Ir/pt, `7.3696<=7.45` Ir/res (`C_B1C_ROW=25.7`).
- **64/64-Shell `EMIT8` & `EMIT9` (`[2^{44.00},2^{64.00}]`):** `R_A_MAX=515` -> all `64/64` `128 KiB` shells (`T_m=4,088`, `0` outer 64 KiB, `p_overflow=0` on `[2^{44},2^{61.5}]`); `emit8_lazy_flush_ls64` `1.6719<=1.75` Ir/bucket (flush `80.96<=96.0` in `misc`) + `emit8_epoch_flush`; `EMIT9` bit-15 `<=0.008` + `lat_apply_128x` `<=1.268`; `C_LAT_LEAF=5.742` (`4.485+1.257`).
- **Scan & `ExactScore2D` (`scale=1/3`):** `scan8_u8_zero16_ls64` (`773/4096=C_SCAN_G8`, `u8_max=173<=255`).

## 2. `P_min=19` `L_g=8` `g`-SRT (`sos8_sqr_v2`), Hybrid NTT (`kernels_v58.s`) & `L_f=51` `F_0`

- **S1 (`stage1_bitlen_gate_g`, `SRT_G_KREJ=60.0`):** `B_1-60<=3*w_raw`, `14,327<=15,000` Ir.
- **S2 (`L_g=8`, `STAGEB_G_SP=2,026`, `497,392` B):** `sos8_sqr_v2_body` (`627` ops) + `reg_bingcd8` -> **`34,223<=34,250=C_SRT_G_LEAF`**.
- **Hybrid Length-Dispatch NTT (`kernels_v58.s`, `fd_bounds.py::verify_v58_ntt`):** `N<=2^{53}` Signed Barrett-Shoup (`30.5`, `s53_handoff_ops=5`, exact `(1<<53)+1` bitlen); `N>2^{53}` Lazy-Harvey `7p/8p` (`35.1`: `l8=122, l7=130, ls0=21, lr3=32, lq1=37, lr2=17`, `c_ntt3<=35.1, c_r3<=320`), `L_f=51` `F_0` (`<=2^{63.9278}` B, `B_f=2^{64.00}`).

## 3. `+ls64` 2-Vec BW LA & `G_T` Exponentiation Verification

- **`z6_spmv_ls64_2vec` (`bw=(768,32)`, `TAB_R_CAP=1.0`, `0` `x18`):** `L=0` guard (3 ops), 10-entry blocks (`5.30` Ir/entry/vec), `rem 1..9`, preserves `x19..x30`+`sp`: `L=100` `5.5058<=5.51=C_UNIT_5`, tail `470.26<=480.0=c_tail_z6` (+`30` Ir/row two-sided diag `D_L,D_R` + `2*DS=56` Ir/row 1-nnz/col permuted `X'` in `1.0x` reserved retry).
- **`G_T` Exponentiation Verification (`MONT5=286`):** `m_2=983, s_2=647, a_2=50, i_2=104,726, m_6=8,614, m_{12}=28,325, i_6=119,213, i_{12}=155,152` Ir. Square-and-multiply `g^x == z` in `F_{p^{12}}` (`<=254` squarings + `<=254` multiplications `<1.5e7` Ir `<2^{11.000001}` u in `verify`).

## 4. Descent, 48D Certified Integral Order `O_48` Boot `L^2` & 1-Rung T2 Suyama-12 ECM

Live-emulated (`c6_adaptive.py`, `L<=20`, 0 errs): `desc_zero16` (`18/256`), `desc_scan8_u8` (`22/64`), `desc_sieve_hit` (`9` ops, `10.557<=10.6`), `seg_mont2_cios` (`47<=48`), `seg_mont5_cios` (`286`), `seg_cios_gen` (`<=22L^2+32L+21`), `seg_bingcd_gen` (`<=2nb(23L+23)+4L+10`), `seg_modinv_gen` (`<=2nb(48L+41)+10L+10`).
Pure-int 3-stage `L^2` 48D certified integral order `O_48` boot (`1/2->3/4->99/100`, `prec=96`) enforces zero-overshoot caps `(40000,320000,85000)` + limb guards `limbs=[8,12,12,8,6]` [512/768/768/512/384b] (`0/256` hits, max `268/550/570/326/230` b). `verify_l2_48d_wc_bound` (`8/8` adversarial guard tests, `pt_pop.COST` `x1.25` ctrl) proves unconditional **`univ_boot_wc_ir_int=162,597,555,778 Ir<=268,435,456,000 Ir=FIX_LLL`** (`2^{37.25}<=2^{37.97}` Ir, `1.651x` headroom; `boot_dp_fix_ir=FIX_LLL+D3+144*(NORMS+D4)+D6=278,384,345,152 Ir`), w/live-certified `Z18` ring closure & exact trace-det (`okf_idx_ok=okf_ring_ok=okf_disc_ok=True`: all `1,176` `b_i b_j in O_48`, `det(Tr_{K_f/Q}(b_i b_j))=2^{144} 3^{36} 19^{16}`, proving `O_48 subset O_{K_f}` is locally maximal & unramified at all `q>19`) & `2^8`-scaled Minkowski Gram gate `G48_int=round(256*T_2)` (live Durand-Kerner 48-root `max|256*T_2-G48|=0.494<0.5` + Cholesky `1.02*G48-256*T_2>0`, `min_piv=97.65>1.0`, `t2_chol_102_ok=True`, proving `v^T G48 v<2^{84}` => `T_2<1.02*2^{76}` => AM-GM `|N_{K_f}(gamma)|<2^{1690.65}<2^{1691}=2^{AU}<<CRT_M/2=2^{1769}`, also hard-checked `N<2^{1691}` in `sample()`, 30-prime CRT norm).
1-rung T2 Suyama-12 ECM (`TORSION=12, ECM_T2_PAD=0.05, SEPARATION=0.60, W<=B1, MR_ROUNDS=110`, CRT TV `<=6/N+sum 6/p_i`): `verify_1rung_monotonicity` (`186` targets/`216,206` intervals within `H-ECM`), iso (`51/53,61/63,43/45`), `tdiv20` (`82,025` primes), RAM `<=573.84 MiB`.

## 5. `kernels_pt.s`: Patch-Stencil (Levels 2..0), Theorems A & B

55 `//@seg` (`.altmacro`), live E2E (`pt_l3_next`, `lat_sync_apply`, `level3_pt`/`level3_fallback`).
**5.1 Prices:** `handoff3a` 10, `3b` 2, `3c` 21, `node_L2` 26, `row_disp` 6, `null_nl` 6, `null_last` 1, `l3_exit` 2 -> Row `6`, cand `27`, hand-off `38`, empty `33`; builders 37, global 9.
**5.2 Tables:** `node_L2` keeps `E3CUR` in `x10` (`27`); `m=11..3` `pt_handoff3` (`38`), `m=2..0` `entry_m2..0`. 24B rows (`NULLSLOT=128`); period-9 `RTOWER`; `verify_in_place_atab_flush` (`4,088/4,089/4,090`).
**5.3 Thm A:** (1) C1: `|x_k|<=CV[k]-1`, `|C_k-2^32 c_k|<=K_k-1`. (2) `en_k(l_k)<=2^38 E_k/T` -> levels `11..3` accept `x`, `rem3>=2^38(T-sum_{j>=3}E_j)/T` (`part="hx"`). (3) `dm(j)<=l_2` & C3 -> `j in J3`. (4) `rem1=rem3-en_2(l_2)<=top3-s(j)<=top`. (5) `en_1(dmin(y))<=en_1(l_1)<=rem1<=top` -> row `y` exists w/`W(y)>D_0`, `lo(y)<=x_0-t_0<=hi(y)` (`>=1` margin). []
**5.4 Thm B:** C1: `|x_j|<=CV'[j]`, `|C_k-2^32 c_k|<=G_k=sum_{j>k}CV'[j]` (`k=0,1,2`). (a) `sum_{k>=2}E_k=(T/2^38)(2^38-rem1+sum_{k>=2}g_k)`, bounded by IH (`k=3..11`, `fd_bounds.py` `KAPPA=24/25-1/4=0.71`: `D1<=3.8938e-5<PT_D1/2^64`, Lemma E `min(k<=2)=+4.694>0` for `p<2^{64},R_a>=485.0`, `exact_level_work_ir=3,421,809,309<=2^{31.68}=C_LAT_EXC`) & `eta2=2^-18(1+(K_2+G_2)/2^13)sqrt(a_2+)1.003+2^-37` (`<=1.00113<1.003`). (b) `(top-rem1)/2^38<=sigma3`. (c) `a_1 dmin(y)^2/2^64<=e1/2^38+lm_1`, `a_0 W(y)^2/2^64<=(top-e1)/2^38+lm_0`. (d) `(E_1+E_0)/T<=top/2^38+ex` => `Q/T<=1+D1+eta2+sigma3+ex`. []
