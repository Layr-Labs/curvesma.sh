# KERNELS.md: Scalar ARMv8.7-A +ls64 Kernels (Signed Barrett-Shoup R4 NTT `31.50`, `4x`-CIOS, `P_min=19 L_g=8` `g`-SRT, Direct-Apply B1, `EMIT8` & `kernels_pt.s`)

All kernels assemble cleanly with `/usr/bin/clang -arch arm64 -march=armv8.7-a+ls64 -Wall -Wextra -c` (`simd=0`, no NEON/SVE/DC ZVA/fp64/`x18`/C). Disclosed `1`-Ir scalar atomics: `STADDB`/`LDADD` (`FEAT_LSE`) & `FEAT_LS64` `LD64B`/`ST64B` (even `t<=22`, `Xn not in Xt..Xt+7`, `Xn%64==0`, Normal Non-Cacheable; exploratory-v1 ISA assumption).

## 1. Direct-Apply B1, B1c, 64-Shell `128 KiB` `EMIT8`/`EMIT9` & `+ls64` Kernels

All kernels in `kernels_v32.s`/`kernels_pt.s` expand and live-emulate with memory read-back (`audit_bn_cm.py`, `v25_verify.py`, `v32_verify.py`, `pt_verify.py`, `0` errs, `x18_free=True`):
1. **64-Shell `128 KiB` `+ls64` `EMIT8` + In-Place `a_tab` + Period-9 `RTOWER` + `256x e8_apply`/`128x lat_apply`:**
   `EMIT8` (`p in [2^{44.0},2^{60.5}]`): `R_A_MAX=515` (`N_sc=95,858,282,916,545`), 64 shells `128 KiB` buffers (`16,375` slots, `T_m=4,088`, `E_0<=2^{63.9038}` B, `1.0` EiB `DUMMY_ARENA`). Exact `Fraction` Sylvester `LDL^T` proves `E6_LO=(173221,733621,890041,1193404,1935612,2780144)` on `G_6`, tightening 2-stage 12D Bareiss LLL (`3/4->24/25`) to `<=1,900,857,152` Ir `<=2^{30.83}=C_LAT_LLL` (`p<2^{64}`, live on `p=9,223,372,036,854,775,963`). `emit8_lazy_flush_ls64` (`1.6719<=1.75` Ir/bucket, flush `80.96<=96` Ir). `EMIT9`: `E9FLUSH`(2)+`pt_flush_sync`(13) (`15/4089<=0.008`) -> `lat_sync_apply`+`128x lat_apply` (`<=1.268`). `4,096`-orbit `ht_pool.b85` (`44.0, 64.0, R_a=479>=477.19, T=79,573,927,329,792, log2_V=91.889>=91.849`): `R=5.6416+-0.0209`, max 16-run `k_live=4` bound `5.7888<=5.790=C_LAT_LEAF` (`0/4,096` fallbacks at `0.50%`, `eps_max=0.392%`; `PT_FB_EXC=0.200>=0.19854` at `0.35%`).
2. **Direct-Apply `256x` B1 & B1c (`P_min=19`):** `N_L=2^{30}`, `b1_row<=32.7`, `b1c_row<=25.7`, `256x b1_apply<=1.251`, `b1_row_sec`: `2+6*RUNS` (`624` B1a / `42.2` B1b).
3. **`64x init8_u8` & `scan8_u8`:** `130/4096+643/4096=773/4096=0.188721=C_SCAN_G8` (`0` errs).
4. **Lists & Broadcast:** B1a/1b `[19,38)`: `16x list_p1`+`list_b1_p2` `=6.78125<=6.79=C_LIST_B1`; `16x bcast_ls64` (`1.03125<=1.035`). B1c `[38,44.0)` contiguous `b_0`-chord (`7.3696<=7.45=DC_B1C`, `2.4955<=2.50=C_LIST_B1C`; `lists<=2^{75.374378}` u).

## 2. Signed Barrett-Shoup R4 NTT (`31.50*n*k`), `P_min=19 L_g=8` `g`-SRT, `mul_F` & Split

- **Zero-Clamp Signed Barrett-Shoup R4 NTT (`seg_r4_signed_x2`, `31.50*n*k` on `NTT3_PRIMES`):** All 3 `NTT3_PRIMES` (`k=54,57,69 * 2^{55}+1`) satisfy `3*p<2^{63}` (`2^{63}/p>=3.7101`). With centered twiddles `w in (-p/2,p/2)` and `w_bar=round(2^{64}w/p)`, signed Barrett-Shoup `q=smulh(a,w_bar); res=a*w-q*p` (`3` insns; `2` insns for `x0` via `pinv=round(2^{64}/p)`) maps `|a|<3p` into `(-0.25p,1.25p)`, eliminating all `+2p` biases and conditional clamps; subtracting `2p` once on `y0=u0-2p+u1` preserves `|y_i|<3p<2^{63}` across arbitrarily many stages. `seg_r4_signed_x2` executes `56` exact insns for 2 butterflies (`0` `x18`, `0` stack spills) -> **`9*56/16=31.50=NTT3_R4_IR`** (matching `r4_s0=30.375`, `r2_s0_x2=27.0`), live-emulated directly from `kernels_v32.s` in `v32_verify.py::EU` across adversarial/random 64-bit inputs (`s2_errs=0`, full 3-prime 16/64-pt conv `conv_errs=0`). Unsigned 2-prime `ntt2_52_F` keeps `r4_4clamp_hoist_tw_x2` (`41.625<=42.0`), `r3` (`328<=364`), `r5` (`387.4<=420`).
- **`mul_F` & 2-Stage `g`-SRT (`P_min=19, L_g=8, sl=95, SRT_G_KREJ=60, u8_scale=0.325`):** `mul4_sb` (`105<=160`); subtractive Karatsuba `<=19*n<<28*n`. Stage 1 (`B[j]` after `norm_g=8,130`): `stage1_barrett59_g`+`stage1_gm_check_g` (`761` primes/`154` groups, `13,531` Ir) + `stage1_hensel_div8` (`9*82=738` Ir) + `stage1_bitlen_gate_g` (`<=61` Ir: `13*(B_1-60)<=40*w_raw`, `scale=13/40=0.325`, `max_val<=172<=255`) -> `14,330<=15,000=C_SRT_G_S1` Ir (`s1_gate_sandwich_ok=True`). Survivors enter `L_g=8` `B[j]` tree (`501,312` B `<<32 MiB`, `45,221<=45,225` Ir) -> `L_f=51` `F_0` (`CF=1,979,096.6` Ir, `F_0<=2^{63.9278}` B, `+64` Ir/cand) -> `cof=0.6945<=0.700`. Split (`Q=2^{46}`, RAM `<=2^{59.5}` B): `split<=2^{72.593698}` u.

## 3. CRT Norms, SRT Leaf, `+ls64` 2-Vec LA & `G_T` `g^x=z` Verification

- CRT norms: `C_NORM_G=8,130>=8,122`, `C_NORM_F=16,660>=16,654`. Stage-2 leaf (`srt_g_leaf_ok`): `45,221<=45,225=C_SRT_G_LEAF` (`0/73` errs).
- **`+ls64` 2-Vec `Z[omega]` BW LA (`bw=(128,32)`, `0 x18`):** `L=100` `5.5058<=5.51=C_UNIT_5`, row tail `470.26<=480.0=c_tail_z6` (`0/200` errs).
- **`G_T` Verification (`verify`, `MONT5=286`):** `m_{12}=28,325` Ir; `<=508 m_{12}` + eq + JSON `<=14,394,100` Ir (`719.7` u `<<2^{11.000001}` u).

## 4. Descent Arithmetic (`4x`-Unrolled CIOS) & 1-Rung T2 Suyama-12 ECM

- **Descent kernels (`kernels_v32.s`, `clang` 0 errs/warns, live-emulated in `c6_adaptive.py`):** `desc_zero16` (`18/256=0.0703<=0.08=ZERO`), `desc_scan8_u8` (`22/64=0.3438<=0.35=SCAN`), `desc_sieve_hit` (`9<=20`), `seg_mont2_cios` (`47<=48`), `seg_mont5_cios` (`286=MONT5`), **`4x`-unrolled `seg_cios_gen`** (`30` insns per 4 limbs in `.Lcg_mul4`/`.Lcg_red4` using `ldp/stp` + 2-limb chained carries, callee-saved `x19..x22` preserved, live-emulated across `L in {6,7,8,9,12,15,20}` with `0` errs and **`dyn_ops<=15L^2+64L+30`**), `seg_bingcd_gen` (`<=2*nb*(23L+23)+4L+10`), `seg_modinv_gen` (`<=2*nb*(48L+41)+10L+10`).
- **1-rung T2 Suyama-12 ECM (`TORSION=12, PAD=0.05, SEP=0.60, W<=B1, MR=110`) + Kronecker-NTT3/BLS MPE S2:** `158` targets/`181,928` intervals (`min_iv_ratio=1.005406`), `tdiv20` (`82,025` primes), `ECM RAM<=601.97 MiB`, `IDEAL=16,650,000>=16,602,300` -> `Phi_tree<=0.432518<=0.60, mu_min>=505.973>=500, two_logs<=2^{77.365353}`.

## 5. `kernels_pt.s`: Patch-Stencil Tables (Levels 2..0) & Proofs of Theorems A and B

`kernels_pt.s` (55 `//@seg`, `.altmacro`): `pt_l3_next`, `lat_sync_apply`, `level3_pt`/`level3_fallback` live-verified E2E.
**5.1 Prices:** Row `6`, cand `27`, hand-off `38`, empty `33`. **5.2 Tables:** `node_L2` (`PRICE_CAND=27`), `pt_handoff3` (`38`), row 24 B (`NULLSLOT=128`), `RTOWER` (`E=(5 if E9 else 4)*L+B_delta+15*F`).
**5.3–5.4 Theorems A & B (`proof.md` §8):** Exact C1–C3 + `fd_bounds.py` (`kappa=0.71, D1<=3.8938e-5, Lemma E min(k<=2)=+7.023>0` for `p<2^{64}, R_a>=475`, `exact_level_work_ir=3,421,809,309<=2^{31.7}=C_LAT_EXC`) prove `Q/T<=1+D1+eta2+sigma3+ex` (`<=1+0.005`). []
**5.5 Mutants & Fallback:** `part="pt"` `t5` catches `38/38` mutants (`all_caught=True`). `pt_pop.py`: `0/4,096` at `0.50%` (`eps_max=0.392%`); `0.35%` stress: `75/4,096`, Poisson `0.19854<=0.200=PT_FB_EXC`.
