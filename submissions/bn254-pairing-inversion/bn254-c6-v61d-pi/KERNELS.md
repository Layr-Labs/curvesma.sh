# KERNELS.md: Scalar ARMv8.7-A +ls64 Kernels (`kernels_v32.s`, `kernels_v58.s`, `kernels_pt.s`)

`/usr/bin/clang -O3 -arch arm64 -march=armv8.7-a+ls64 -mgeneral-regs-only -Wall -Wextra -c` (`0` warn/err, `simd=0`, no NEON/SVE/DC ZVA/fp64/`x18`/C). Disclosed `1`-Ir `exploratory-v1` ISA atomics: `STADDB`/`LDADD` (`FEAT_LSE`) & `LD64B`/`ST64B` (`FEAT_LS64`, even `t<=22`, `Xn not in Xt..Xt+7`, `Xn%64==0`, Normal Non-Cacheable).

## 1. Band-1, Band-1c Lists, 64/64-Shell `+ls64` `EMIT8`/`EMIT9` & `+ls64` Kernels

1. **All-64-Shell `+ls64` `EMIT8` (`emit8_lazy_flush_ls64`) + `RTOWER` + `256x e8_apply`/`128x lat_apply`:**
   One Shell-1 row `[2^{48},2^{48}+CB1)` per `C[a]` collapses `B_TAB`/`a_tab` (`8 B`, cursor `slot_a+0x40`). `kernels_pt.s` compiles `RTOWER 8` (`EMIT8`: 3/4 ops, 0 `tbnz`) & `RTOWER 9` (`EMIT9`: 4/5 ops w/`tbnz #15`), sharing `pt_frame_init`, `handoff3c` (`38`), `node_L2` (`27`).
   - **`EMIT8` (`[2^{44.0},2^{61.5}]`):** `64/64` `128 KiB` shells (`T_m=4,088`; `E_0<=2^{63.759909}` B, `1.0` EiB `DUMMY_ARENA`). `M_m=3*M_gs_ell_K(24)` proves `p_overflow=0` (`C_LAT_LLL=2^{30.83}`, Sturm Cauchy-Interlacing Bareiss `3/4->24/25`, `KAPPA=0.71`, downward Sturm floor `6,595,719.05`, `<=1,900,857,152` Ir for `p<2^{64}`). `emit8_lazy_flush_ls64` (`1.6719<=1.75` Ir/bucket), `bl e8_sync_apply` (`256x e8_apply<=1.251`) + `emit8_epoch_flush` (`emit8_ls64_e2e_ok=True`, `80.96<=96.0` Ir/flush in `misc`). `EMIT9` (`<=0.008` + `128x lat_apply<=1.268`). `4,096`-orb `ht_pool.b85` (`R_a=498.5, log2_V=92.575`): `R=5.5197+-0.0195`, `pooled_bound=5.6569<=5.680=C_LAT_LEAF` (`0/4,096` fallbacks at `0.50%`, `PT_FB_EXC=0.077>=0.07666`).
2. **Direct-Apply `256x` Band-1/1c:** `N_L=2^{30}`, disjoint VA `<2^{64}` B; `b1_apply<=1.251`, `b1_row<=32.7`, `b1c_row<=25.7`, `b1_row_sec` `2+6.0*RUNS` (`624.0`/`42.2`).
3. **`64x` `init8_u8` (`130/4096`) + `scan8_u8` (`643/4096`) = `773/4096=0.188721=C_SCAN_G8`.**
4. **Lists & Broadcast:** B1a/1b `[19,37.5)`: `list_p1`+`list_b1_p2` `6.78125<=6.79`; `bcast_ls64<=1.035`. B1c `[37.5,44.00)`: `list_b1c_zero_diff`+`list_p1_diff`+`list_b1c_prefix_align` (`7.3696<=7.45`)+`list_b1_p2_contig` (`2.3975<=2.50`; `0` errs, `lists<=2^{75.573813}`).

## 2. Hybrid NTT (`30.5`/`35.1`), `P_min=19` 2-Stage `g`-SRT & Split

- **Hybrid Exact-Integer-Dispatch NTT (`fd_bounds.verify_v58_ntt`, `0` errs, `0` ISA):**
  1. **`m<=2^{53}` & 2-prime 50b (`30.5*n*k`):** Signed Barrett-Shoup `r4_4clamp_hoist_tw_x2` (`54`->`30.375<=30.5`), `r4_4clamp_inner_tw` (`35`), `r4_s0` (`27`), `r2_s0_x2` (`12`), `r3_shoup_bfly` (`36`->`328<=364`), `r5_shoup_bfly` (`93`->`387.4<=420`) on `NTT3_PRIMES_S53` & `NTT2_52_PRIMES` (`5p<2^{63}`, `s53_asm_ok=True`, `80` `+-4p` cases + `N=64/48` convs w/`5`-op handoff).
  2. **`2^{53}<m<=2^{55}` (`35.1*n*k`):** Exact `(m-1).bit_length()` dispatch (`M.A2((1<<53)+1)>M.A2(1<<53)`, `M.A2((1<<55)+1)>M.A2(1<<55)`); `kernels_v58.s` Lazy-Harvey `7p/8p` on `(69,57,54)*2^{55}+1` (`r4_lazy7p_hoist_x4` `130`, `r4_lazy8p_hoist_x4` `122` -> avg `35.0625<=35.1`, `r3_lazy_bfly` `32`->`316<=320`, `s0` `21`, `q1` `37`, `r2` `17`; `192` cases + convs, `0` errs). `m>2^{55}`: Karatsuba `3*ntt3_F(ceil(m/2))+20*m`.
- **`P_min=19` `g`-SRT & Split:** `mul4_sb` (`105<=160`). S1: `stage1_barrett59_g`+`stage1_gm_check_g` (`13,531`)+`stage1_hensel_div8` (`738`)+`stage1_bitlen_gate_g` (`<=58`, `B_1-60<=3*w_raw`, `scale=1/3`) = `14,327<=15,000=C_SRT_G_S1` (`s1_gate_sandwich_ok=True`). S2 `L_g=8` (`497,392` B, `34,223<=34,250`) + `L_f=51` `F_0` (`<=2^{63.8961}` B) -> `cof=0.6646`. Split (`Q=2^{46}`): `split<=2^{72.983636}` u.

## 3. CRT Norms, `sos8_sqr_v2` SRT Leaf (`34,250`), `+ls64` LA & Verification

- CRT: `C_NORM_G=8,130>=8,122`, `C_NORM_F=16,660>=16,654`.
- **`P_min=19` SRT leaf (`srt_g_leaf_ok=True`):** `srt_odd_norm8_*` (`207`)+`inv64_odd` (`21`)+9 `sos8_sqr_v2_body` (`627` ops/sqr -> `5,643`, `0` errs)+unconditional `reg_bingcd8_*` (`27`/iter, `<=1,024` iters, `27,669`)+`hensel_div8_*` (`681`) = **`34,223<=34,250=C_SRT_G_LEAF`**.
- **Guarded `+ls64` 2-Vec `Z[omega]` BW LA (`bw=(768,32)`, `TAB_R_CAP=1.00`, `0` `x18`):** `z6_spmv_ls64_2vec` guards `L=0` (3 ops), 10-entry blocks (`5.30` Ir/entry/vec), `rem 1..9`, preserves `x19..x30`+`sp`: `L=100` `5.5058<=5.51=C_UNIT_5`, tail `470.26<=480.0=c_tail_z6`.
- **`G_2` & Optimal Ate (`MONT5=286`, `g2_ver_ok=True`):** `m_2=983, s_2=647, a_2=50, i_2=104,726, m_6=8,614, m_{12}=28,325, i_6=119,213, i_{12}=155,152` Ir. `[x]Q_0<=5,422,256` Ir (`2^{8.083}<<2^{11.761903}` u); Ate `e(P_0,Q)==z<=40,297,005` Ir (`2^{10.977}<2^{11.000001}` u).

## 4. Descent Arithmetic, 48D `O_{K_f}` Boot `L^2` & 1-Rung T2 Suyama-12 ECM

Live-emulated (`c6_adaptive.py`, `L<=20`, `0` errs): `desc_zero16` (`18/256=ZERO`), `desc_scan8_u8` (`22/64=SCAN`), `desc_sieve_hit` (`9` ops, `10.557<=10.6=SIEVE_HIT`, `BOUND_CELL=24.0`), `seg_mont2_cios` (`47<=48`), `seg_mont5_cios` (`286=MONT5`), `seg_cios_gen` (`<=22L^2+32L+21`), `seg_bingcd_gen` (`<=2nb(23L+23)+4L+10`), `seg_modinv_gen` (`<=2nb(48L+41)+10L+10`).
Pure-integer zero-float 3-stage `L^2` 48D `O_{K_f}` boot (`stages=((1,2),(3,4),(99,100))`, `prec=96`) enforces zero-overshoot caps (`40000,320000,85000`; `upd_cap` checked inside `upd()`) & limb guards (`limbs=[8,12,12,8,6]` [512/768/768/512/384b], aborting to `[]` on hit; `0/256` hits, max `268/550/570/326/230` b). `verify_l2_48d_wc_bound` (`8/8` live adversarial tests, `pt_pop.COST` `x1.25` ctrl incl. `r_jj=1`) proves unconditional **`univ_boot_wc_ir_int=162,597,555,778 Ir<=268,435,456,000 Ir=FIX_LLL`** (`2^{37.25}<=2^{37.97}` Ir, `1.651x` headroom; `boot_dp_fix_ir=FIX_LLL+9.95e9=278,384,345,152` incl. fixed norm/setup ops), w/2^8-scaled `G48_int=round(256*G48_{T2})` AM-GM gate (`T_2<1.002*2^{76}` -> `|N_{K_f}(gamma)|<2^{1690.03}<CRT_M/2=2^{1769}`).
1-rung T2 Suyama-12 ECM (`TORSION=12, ECM_T2_PAD=0.05, SEPARATION=0.60, W<=B1, MR_ROUNDS=110`, CRT TV `<=6/N+sum 6/p_i`): `verify_1rung_monotonicity` verifies `186` targets/`216,206` intervals within `H-ECM`, isolation (`51/53,61/63,43/45`), `tdiv20` (`82,025` primes), `ECM RAM<=573.84 MiB`.

## 5. `kernels_pt.s`: Patch-Stencil Kernels (Levels 2..0), Theorems A & B

55 `//@seg` (`.altmacro`), live-verified E2E (`pt_l3_next`, `lat_sync_apply`, `level3_pt`/`level3_fallback`).
**5.1 Prices:** `handoff3a` 10, `3b` 2, `3c` 21, `node_L2` 26, `row_disp` 6, `null_nl` 6, `null_last` 1, `l3_exit` 2 -> Row `6`, cand `27`, hand-off `38`, empty `33`; builders 37, global 9.
**5.2 Tables:** `node_L2` keeps `E3CUR` in `x10` (`27`); `m=11..3` use `pt_handoff3` (`38`), `m=2..0` `entry_m2..0`. 24B rows (`NULLSLOT=128`); period-9 `RTOWER`; `verify_in_place_atab_flush` (`4,088/4,089/4,090`).
**5.3 Thm A:** (1) C1: `|x_k|<=CV[k]-1`, `|C_k-2^32 c_k|<=K_k-1`. (2) `en_k(l_k)<=2^38 E_k/T` -> levels `11..3` accept `x`, `rem3>=2^38(T-sum_{j>=3}E_j)/T` (`part="hx"`). (3) `dm(j)<=l_2` & C3 -> `j in J3`. (4) `rem1=rem3-en_2(l_2)<=top3-s(j)<=top`. (5) `en_1(dmin(y))<=en_1(l_1)<=rem1<=top` -> row `y` exists with `W(y)>D_0`, `lo(y)<=x_0-t_0<=hi(y)` (`>=1` margin). []
**5.4 Thm B:** From C1: `|x_j|<=CV'[j]`, `|C_k-2^32 c_k|<=G_k=sum_{j>k}CV'[j]` (`k=0,1,2`). (a) `sum_{k>=2}E_k=(T/2^38)(2^38-rem1+sum_{k>=2}g_k)`, bounded by IH (`k=3..11`, `fd_bounds.py` at `KAPPA=24/25-1/4=0.71`: `D1<=3.8938e-5<PT_D1/2^64`, Lemma E `min(k<=2)=+5.399>0` for `p<2^{64},R_a>=497.0`, `exact_level_work_ir=3,421,809,309<=2^{31.68}=C_LAT_EXC`) & `eta2=2^-18(1+(K_2+G_2)/2^13)sqrt(a_2+)1.003+2^-37` (`k=2`, F1 `Q>=1000*753729`, F2 `r_{k+1}>=0.71 r_k`, C2/C3 `2^{39}<=a_2<2^{64}-1`: `<=1.00113<1.003`). (b) `(top-rem1)/2^38<=sigma3=(2^26+2^28)/2^38+2^-9 sqrt((1+2^-38)a_2+)+2^-20 a_2++2^-38`. (c) `a_1 dmin(y)^2/2^64<=e1/2^38+lm_1`, `a_0 W(y)^2/2^64<=(top-e1)/2^38+lm_0`. (d) `(E_1+E_0)/T<=top/2^38+ex` => `Q/T<=1+D1+eta2+sigma3+ex`. []
**5.5 Mutants & Fallback:** `part="pt"` `t5` catches `38/38` mutants (`all_caught=True`), `pt_pop` catches `11/11`. `pt_pop.py` stores unclamped `(e,ceil(8 P_old))` (`max_orbit=20.625` Ir, `0` errs): `0.50%` `0/4,096`, `0.354%` `17/4,096` (Poisson `0.07666<=0.077=PT_FB_EXC`), `PT_ROWS=1.009>=1.00823`, `PT_CANDS=1.031>=1.02988`, `PT_EXTRA=0.006>=0.00558`.
