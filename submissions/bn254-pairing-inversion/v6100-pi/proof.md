# BN254 `bn254-pairing-inversion` `bn254-v6100` (`<= 70.355262307`)

## 1. Curve & SexTNFS
- **BN254 (`bn254-pairing-inversion`):** `u=4965661367192848881`, 254b `p,r`, `k=12`. Find `P=[k]G_1` with `e(P,Q)=g_T` (`output=11.761902224`, `GT==PI`).
- **SexTNFS `(6,2)`:** `h_0(t)=t^6-2t^5+t^4+2t^3-4t+3` (`disc=-184832`, Dedekind, `|Aut|=3`, `C_3 x {-I}`), `sup_nf=377.01<448`, `sup_ng=465.95<=512`, `JA()`, `chi_setup`.

## 2. Model, `FIX-U` & Sensitivities
- Scalar ARMv8.7-A `+ls64+lse` (`-mgeneral-regs-only -ffixed-x18 -Werror`, 0 SIMD/FP/x18/ADRP/libc/fork, `advice=0`, `C_ref=20000`, `1.05x`, node `<2^64 B`, machine `<2^100 B`). `FIX-U` (`p_run>=0.999998`, `K=7194244577235879602`, `exp_run=71.713713392`) -> **`70.355262307`** (`70355262307`, `70355262307/1000000000`).

| Scenario | `exp_run` | Claim | Delta |
|---|---:|---:|---:|
| `bn254-v6100` | 71.713713392 | 70.355262307 | 0.000m |
| `no_ls64_scalar` | 71.941942 | 70.583491 | +228.229m |
| `no_lse_scalar` | 72.451013 | 71.092562 | +737.300m |
| `plain_dickman_rho` | 71.810715 | 70.452264 | +97.002m |
| `cz_minus_gamma` | 71.950954 | 70.592503 | +237.241m |
| `conservative_lat_b2_plus10` | 73.102456 | 71.744005 | +1388.743m |
| `conservative_srt_030_cap` | 71.728751 | 70.370300 | +15.038m |
| `flat_shared_arena_ref` | 71.800068 | 70.441617 | +86.355m |
| `de_bruijn_tighter_cap` | 71.707788 | 70.349337 | -5.925m |
| `fb_corr_2x` | 71.718262 | 70.359811 | +4.549m |

## 3. Architecture
- **FD/Coll (`71.580823484`, `4.61666`):** `lf=67.50,lg=67.75,exc=0.00336,slack=85.27`, `Ra=297.38`, `Rb_GA=394.97`, `log2_V=83.661685`, `I4=83.61`, `p_mid=p_lat=39`; `lat_b2=2.87038`, `rep_lo=0.82622` (4-tier B1.5 `12x12/8x8/4x4/2x2`), `cof=0.64906`, `sz=0.19377`, `lll=0.07724`.
- **Slab (`9c8a944bbd53f35e`):** `Ra = 303.5`, `sum_d3=477156520`, `score=63.9925<64`, `R5_64`, 9sh `[39.5,48.5]`, `m0-1` 5D `(5,5,5,4,4,8)` 31b (`FO<=2^44`), `_Z9_L=2.0443`.
- **Band-2 (`0630014473524d52`, 8320):** `w48_hnf_lll12` Pass-3 (`.L8d_lp:`, `80/42/2/1/0*KZ`, `KZ=136.5k`, `DF=105/113/124k`), `EB25`+`M5=17.63`, PT16 (`sb >= 6`, `26.60*nc+1.10*nb`), `_Z9_HL=4.3996`.
- **Cof/LA/Desc:** `f=63.2707`, `187*3*2^51+1` (`crt14=62.8074`, `COF612=False`), NTT (`2.440/2.484`, `2.182/2.198`, `23.626`), SRT `1340/4120/6000`, MR `14833/34626`, `strip68` `2449/2301`, `W24_SZ_LT=0.1826`, `split=60.8661`, `la=59.2776` (`IH=164.1`), `boot_dp.b85`, `tau1=1290.0`.

## 4. L1 vs L2
- **L1:** `CDQ32K(50M,B=1,G6,U12)` (`thm_a1_tele`, Buthe 2018, `C*F<1e2`), `JB4096`, `JA()`, flat-64, `SB.Em`+`x19..x29`/SP canaries+COF `Fraction` interp+`W41_WIT_SHA256`, `clang -Werror`. **L2:** `W21_NC27=1.47e-9`, NFS, BW/SM, IID DAG, 2-seed blind `mean+3*SE`: `slab` (`9c8a944bbd53f35e`), `clat` (`0630014473524d52`), `N7-4X` (`sb >= 6`).

## 5. Locks, Rows & RAM
- **Digests:** `rb_ub=b43491507eb8f445`, `W5170_RB_UB=8fc5c9f48ef4ee9f5db956807f4b219e037268b7d2437e0e7d893b9f7b1bede3`, `boot_dp=8cca9ae063529eb6`, `slab=9c8a944bbd53f35e`, `clat=0630014473524d52`, `wit=a90093eb8e9e2644`.
- **Rows (`71.713713392`):** collection=71.580823484 chi_setup=35.712287621 la=65.274041763 gen=59.962426616 lists=65.559963094 two_logs=67.480198474 canon=50.572655980 sm=58.594532776 misc=62.006658960 fb=60.556661289 split=64.435837914 gtree=61.400983877 log_reconstruct=46.665274368 cert=50.000001000 verify=11.000001000 wrapper=53.712288000 output=11.761902224
- **RAM:** `score=63.9925`, `list=63.9189`, `emit=63.5493`, `f=63.2707`, `crt14=62.8074`, `split=60.8661`, `la=59.2776`, `machine=92.0605<100`.
- **9 `kernels_*.s`:** desc.s(19762,bc0fa5c1) pt.s(9579,2f320fd6) v32.s(23952,0225f994) w11_boot_ecm.s(52260,8f0ba709) w11_cof_b15.s(39181,73916df3) w11_dmr.s(39654,c2da911e) w11_s4.s(19797,58c50ec1) w23.s(26905,9c8effef) w27.s(28362,d91cfb55).

## 6. Provenance
Builds on `0c38ed69` (`v6000-pi`, `70.356579283`) (`odinfree`): `CDQ32K(50M,B=1,G6,U12)`, 4-tier B1.5 (`12x12` `[27.75,29.0]`), strict 2-seed blind `w29_slab` `m0-1` 5D `(5,5,5,4,4,8)` 31b (`_Z9_L=2.0443`), and exact `1.05x` emulated kernel caps (`IH=164.1`, `HZ=5.434`, `Hy=15.03`, `Kc=1.56e6`, `MB=12.32`, `SZ_LT=0.1826`, `dp/dm=1.7434/1.7210`, `B15_APP_C3=1.8468`, `MR=14833/34626`, `Of/IL=14111`, `_aj=1.313`).
