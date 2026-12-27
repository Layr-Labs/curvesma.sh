# BN254 `bn254-pairing-inversion` `bn254-v5900` Proof (`<= 70.359807604`)

## 1. Curve & `(6,2)` SexTNFS
- **BN254 (`bn254-pairing-inversion`):** `u=4965661367192848881`, 254b `p,r`, `k=12`. Find `P=[k]G_1` with `e(P,Q)=g_T` (`output=11.761902224`, `GT==PI`).
- **SexTNFS:** `h_0(t)=t^6-2t^5+t^4+2t^3-4t+3` (`disc=-184832`, Dedekind, `|Aut|=3`, fold `6` via `C_3 x {-I}`), `sup_nf=377.01<448`, `sup_ng=465.95<=512`, `JA()`, `chi_setup` in `Ex()`.

## 2. Model, `FIX-U` & Sensitivities
- Scalar ARMv8.7-A `+ls64+lse` (`-mgeneral-regs-only -ffixed-x18 -Werror`, 0 SIMD/FP/x18/ADRP/libc/`os.fork()`, `advice=0`, `C_ref=20000`, `1.05x`, node `<2^64 B`, machine `<2^100 B`). `FIX-U` (`p_run>=0.999998`, `K=7194244577235879602`, `exp_run=71.718258689`) -> **`70.359807604`** (`70359807604`, `17589951901/250000000`).

| Scenario | `exp_run` | Claim | Delta |
|---|---:|---:|---:|
| `bn254-v5900` | 71.718258689 | 70.359807604 | 0.000m |
| `no_ls64_scalar` | 71.944070 | 70.585619 | +225.811m |
| `no_lse_scalar` | 72.454924 | 71.096473 | +736.665m |
| `plain_dickman_rho` | 71.815091 | 70.456640 | +96.832m |
| `cz_minus_gamma` | 71.955261 | 70.596810 | +237.002m |
| `conservative_lat_b2_plus10` | 73.104257 | 71.745806 | +1385.998m |
| `conservative_srt_030_cap` | 71.732985 | 70.374534 | +14.726m |
| `flat_shared_arena_ref` | 71.804520 | 70.446069 | +86.261m |
| `de_bruijn_tighter_cap` | 71.712174 | 70.353723 | -6.085m |
| `fb_corr_2x` | 71.722833 | 70.364382 | +4.574m |

## 3. Architecture
- **FD/Coll (`71.584578921`, `4.62825`):** `lf=67.50,lg=67.75,exc=0.00336,slack=85.27`, `Ra=297.38`, `Rb_GA=394.97`, `log2_V=83.661825`, `I4=83.61`, `p_mid=p_lat=39.0`; `lat_b2=2.87704`, `rep_lo=0.82657`, `cof=0.65220`, `sz=0.19503`, `lll=0.07741`.
- **Slab (`9548c60e2d33dbb8`):** `Ra = 303.5`, `sum_d3=477156520`, `score_node=63.9925<64`, `R5_64`, 9 active shells `[39.5,48.5]`, `m=8` 6D-26b, `_Z9_L=2.0629`.
- **Band-2 (`54b5fa5445772447`, 8320 lat):** `w48_hnf_lll12` Pass-2 (`.L8d_lp:`, `80/42/2/1/0*KZ`, `KZ=144k`, `DF=114/124/128k`), b13..15 `S_8`, PT16 (`sb >= 6`, `27.5*nc+1.15*nb`), `[48.5,67.75]` `_Z9_HL=4.4013`.
- **Cof/LA/Desc:** `f_node=63.2707`, `187*3*2^51+1` (`crt14_node=62.8074`, `COF612=False`), `W59_COF_NTT` (`r64=2.440/2.484`, `leaf64=2.182/2.198`, `r3_dit_x8=23.626`, `da/d9=2353/2205`), `W24_SZ_LT=0.1838`, `split=60.8661`; `la_1own=59.2776` (`IH=184`); `boot_dp.b85`, `tau1=1290.0`.

## 4. Layer-1 vs Layer-2
- **L1:** `CDQ32K(50M,B=2,G6,U12)` (`thm_a1_tele`, Buthe 2018, `C*F<1e2`), `JB4096`, `JA()`, flat-64, `SB.Em`, `clang -Werror`. **L2:** `W21_NC27=1.47e-9`, NFS, BW/SM, IID DAG, 2-seed blind `mean+3*SE`: `w29_slab` (`9548c60e2d33dbb8`, fresh3 `z=-0.76s`, `gm=0`), `w23_clat` (`54b5fa5445772447`, fresh3 `z=-2.53s`, `gm=0`), `N7-4X` (`sb >= 6`).

## 5. Locks, Rows & RAM
- **Digests:** `rb_ub=b43491507eb8f445`, `W5170_RB_UB=8fc5c9f48ef4ee9f5db956807f4b219e037268b7d2437e0e7d893b9f7b1bede3`, `boot_dp.b85=8cca9ae063529eb6`, `w29_slab=9548c60e2d33dbb8`, `w23_clat=54b5fa5445772447`.
- **Rows (`71.718258689`):** collection=71.584578921 chi_setup=35.712287621 la=65.314325969 gen=59.962426616 lists=65.559573974 two_logs=67.489526708 canon=50.572656004 sm=58.800983654 misc=62.006737054 fb=60.836661289 split=64.435839501 gtree=61.400984918 log_reconstruct=46.665274368 cert=50.000001000 verify=11.000001000 wrapper=53.712288000 output=11.761902224
- **RAM:** `score=63.9925`, `list=63.9189`, `emit=63.5493`, `f=63.2707`, `crt14=62.8074`, `split=60.8661`, `la=59.2776`, `machine=92.0605<100`.
- **9 `.s`:** kernels_desc.s(19862,121429db) kernels_pt.s(9050,cbf60754) kernels_v32.s(23952,0225f994) kernels_w11_boot_ecm.s(52468,e71b3322) kernels_w11_cof_b15.s(38437,561f4fbd) kernels_w11_dmr.s(40137,5352b41b) kernels_w11_s4.s(19797,58c50ec1) kernels_w23.s(26129,a8bac40b) kernels_w27.s(29150,0c905487).

## 6. Provenance
Builds on `106bf754-8452-40cd-8ded-e1f5630bafeb` (`v5800-pi`, `70.362750536`) (Oli Freuler / `odinfree`) with bit-exact `w48_hnf_lll12` Pass-2 (`KZ=144k`, `DF=114/124/128k`), exact-interval-safe COF NTT (`_w15_r3_dit_x8` `+3q`, unrolled `r64_lo/di`, peeled `T2m0` `leaf64_lo/di`), and 9-shell `_Z9_HI=48.5` boundary.
