# BN254 `bn254-gt-dlp` `bn254-v6200` (`<= 70.352300072`)

## 1. Curve & SexTNFS
- **BN254 (`bn254-gt-dlp`):** `u=4965661367192848881`, 254b `p,r`, `k=12`. Compute `k` with `g_T^k=z` (`verify=11.000001000`).
- **SexTNFS `(6,2)`:** `h_0(t)=t^6-2t^5+t^4+2t^3-4t+3` (`disc=-184832`, Dedekind, `|Aut|=3`, `C_3 x {-I}`), `sup_nf=377.01<448`, `sup_ng=465.95<=512`, `JA()`, `chi_setup`.

## 2. Model, `FIX-U` & Sensitivities
- Scalar ARMv8.7-A `+ls64+lse` (`-mgeneral-regs-only -ffixed-x18 -Werror`, 0 SIMD/FP/x18/ADRP/libc/fork, `advice=0`, `C_ref=20000`, `1.05x`, node `<2^64 B`, machine `<2^100 B`). `FIX-U` (`p_run>=0.999998`, `K=7194244577235879602`, `exp_run=71.710751157`) -> **`70.352300072`** (`70352300072`, `8794037509/125000000`).

|Scenario|`exp_run`|Claim|Delta|
|---|---:|---:|---:|
|`bn254-v6200`|71.710751157|70.352300072|0.000m|
|`no_ls64_scalar`|71.935398|70.576947|+224.647m|
|`no_lse_scalar`|72.447511|71.089060|+736.760m|
|`plain_dickman_rho`|71.807692|70.449241|+96.941m|
|`cz_minus_gamma`|71.947835|70.589384|+237.084m|
|`conservative_lat_b2_plus10`|73.101303|71.742852|+1390.552m|
|`conservative_srt_030_cap`|71.725942|70.367491|+15.191m|
|`flat_shared_arena_ref`|71.797285|70.438834|+86.534m|
|`de_bruijn_tighter_cap`|71.704805|70.346354|-5.946m|
|`fb_corr_2x`|71.715319|70.356868|+4.568m|

## 3. Architecture
- **FD/Coll (`71.577584200`, `4.60631`):** `lf=67.50,lg=67.75,exc=0.00336,slack=85.27`, `Ra=297.38`, `Rb_GA=394.97`, `log2_V=83.661685`, `I4=83.61`, `p_mid=p_lat=39`; `lat_b2=2.85895`, `rep_lo=0.82622` (4-tier B1.5 `12x12/8x8/4x4/2x2`), `cof=0.64791`, `sz=0.19377`, `lll=0.07948`.
- **Slab (`d6d5eceafb03e19c`):** `Ra = 303.5`, `sum_d3=477156520`, `score=63.9925<64`, `R5_64`, 9sh `[39.5,48.5]`, `m0` 32b/`m1-2` 31b/`m3-4` 30b/`m5` 28b (`FO<=2^45`), `_w43_slab_t8` U=32 branchless (`_Z9_L=2.0226`).
- **Band-2 (`b26cc0b4470c912e`, 8320):** `w48_hnf_lll12` Pass-3 (`.L8d_lp:`, `80/42/2/1/0*KZ`, `KZ=136.5k`, `DF=105/113/124k`), `w5_dl3` (`HT=20.2355`), `M5=17.23`, PT16 (`sb >= 6`, `26.60*nc+1.10*nb`), `_Z9_HL=4.3904`.
- **Cof/LA/Desc:** `f=63.2707`, `187*3*2^51+1` (`crt14=62.8074`, `COF612=False`), NTT (`2.440/2.484`, `2.174/2.185`, `23.626`), SRT `1255/3985/5850`, MR `14833/34626`, `strip68` `2449/2301`, `SZ_LT=0.1826`, `split=60.8661`, `la=59.2776` (`IH=164.1`), `boot_dp.b85`, `tau1=1290.0`.

## 4. L1 vs L2
- **L1:** `CDQ32K(50M,B=1,G6,U12)` (`thm_a1_tele`, Buthe 2018, `C*F<1e2`), `JB4096`, `JA()`, flat-64, `SB.Em`+`x19..x29`/SP canaries+COF `Fraction` interp+`W41_WIT_SHA256`, `clang -Werror`. **L2:** `W21_NC27=1.47e-9`, NFS, BW/SM, IID DAG, 2-seed blind `mean+3*SE`: `slab` (`d6d5eceafb03e19c`), `clat` (`b26cc0b4470c912e`), `N7-4X` (`sb >= 6`).

## 5. Locks, Rows & RAM
- **Digests:** `rb_ub=b43491507eb8f445`, `W5170_RB_UB=8fc5c9f48ef4ee9f5db956807f4b219e037268b7d2437e0e7d893b9f7b1bede3`, `boot_dp=8cca9ae063529eb6`, `slab=d6d5eceafb03e19c`, `clat=b26cc0b4470c912e`, `wit=870ca899a9098416`.
- **Rows (`71.710751157`):** collection=71.577584200 chi_setup=35.712287621 la=65.274041763 gen=59.962426616 lists=65.559963094 two_logs=67.480149419 canon=50.572655980 sm=58.594532776 misc=62.006613729 fb=60.556661289 split=64.435064132 gtree=61.400184672 log_reconstruct=46.665274368 cert=50.000001000 verify=11.000001000 wrapper=53.712288000
- **RAM:** `score=63.9925`, `list=63.9189`, `emit=63.5493`, `f=63.2707`, `crt14=62.8074`, `split=60.8661`, `la=59.2776`, `machine=92.0605<100`.
- **9 `kernels_*.s`:** desc.s(19762,bc0fa5c1) pt.s(9579,2f320fd6) v32.s(23952,0225f994) w11_boot_ecm.s(52260,8f0ba709) w11_cof_b15.s(39165,3dd2cd4e) w11_dmr.s(40209,9f3d41a6) w11_s4.s(19797,58c50ec1) w23.s(27264,73d2f318) w27.s(28362,d91cfb55).

## 6. Provenance
Builds on `73cb60f0` (`v6000-gt`, `70.356579283`) (`odinfree`): `CDQ32K(50M,B=1,G6,U12)`, 4-tier B1.5, branchless U=32 `_w43_slab_t8` + upgraded 5D slab shapes (`m0` 32b..`m5` 28b, `_Z9_L=2.0226`), `ld64b`-framed `w5_dl3` (`20.2355`), zero-callee-save `w5220_h3` (`17.23`), trimmed `w58_ntt_leaf64` (`2.174/2.185`), exact `1.05x` caps (SRT `1255/3985/5850`, `IH=164.1`).
