# BN254 `bn254-pairing-inversion` `bn254-v6000-cap87` (`<= 70.352621965`)

## 1. Curve & SexTNFS
- **BN254 (`bn254-pairing-inversion`):** `u=4965661367192848881`, 254b `p,r`, `k=12`. Find `P=[k]G_1` with `e(P,Q)=g_T` (`output=11.761902223`, `GT==PI`).
- **SexTNFS `(6,2)`:** `h_0(t)=t^6-2t^5+t^4+2t^3-4t+3` (`disc=-184832`, Dedekind, `|Aut|=3`, `C_3 x {-I}`), `sup_nf=377.01<448`, `sup_ng=465.95<=512`, `JA()`, `chi_setup`.

## 2. Model, `FIX-U` & Sensitivities
- Scalar ARMv8.7-A `+ls64+lse` (`-mgeneral-regs-only -ffixed-x18 -Werror`, 0 SIMD/FP/x18/ADRP/libc/fork, `advice=0`, `C_ref=20000`, `1.05x`, node `<2^64 B`, machine `<2^100 B`). `FIX-U` (`p_run>=0.999998`, `K=7194244577235879602`, `exp_run=71.711073050`, `cap_scale=0.87`) -> **`70.352621965`** (`70352621965`, `14070524393/200000000`).

| Scenario | `exp_run` | Claim | Delta |
|---|---:|---:|---:|
| `bn254-v6000-cap87` | 71.711073050 | 70.352621965 | 0.000m |
| `no_ls64_scalar` | 71.938690 | 70.580239 | +227.617m |
| `no_lse_scalar` | 72.450217 | 71.091766 | +739.144m |
| `plain_dickman_rho` | 71.808243 | 70.449792 | +97.170m |
| `cz_minus_gamma` | 71.948862 | 70.590411 | +237.789m |
| `conservative_lat_b2_plus10` | 73.101512 | 71.743061 | +1390.439m |
| `conservative_srt_030_cap` | 71.726149 | 70.367698 | +15.076m |
| `flat_shared_arena_ref` | 71.797753 | 70.439302 | +86.680m |
| `de_bruijn_tighter_cap=.8` (rejected: success=0) | 71.709095 | 1000000000.000000 | non-shippable |
| `fb_corr_2x` | 71.715640 | 70.357189 | +4.567m |

**LA heuristic and fail-closed rule:** the normalized LA populations use the same decreasing 8-scale sizing law and 18 final-scale records as the parent. This is a material exploratory heuristic/extrapolation, not a deterministic production tail theorem. Both that ladder and all four final-scale caps are mandatory. Failure adds `la_cap_abort=1`, hence `p_run=0`, a failed FIX-U gate and the explicit non-shippable claim `1e9`; no cap failure is silently omitted from success or amplification. The shipped state has `la_cap_abort=0`, cur28 max `2.3978645913e-7 < 2.4186e-7`, and unchanged modeled `p_run=0.999998` under the disclosed NFS/LA heuristics. The .8 row demonstrates rejection, not an available lower score.

## 3. Architecture
- **FD/Coll (`71.582068099`, `4.62020`):** `lf=67.50,lg=67.75,exc=0.00336,slack=85.27`, `Ra=297.38`, `Rb_GA=394.97`, `log2_V=83.661825`, `I4=83.61`, `p_mid=p_lat=39`; `lat_b2=2.87337`, `rep_lo=0.82657`, `cof=0.64910`, `sz=0.19503`, `lll=0.07612`.
- **Slab (`af05eb887350b708`):** `Ra = 303.5`, `sum_d3=477156520`, `score=63.9925<64`, `R5_64`, 9sh `[39.5,48.5]`, `15.5u` (`FO<=2^42`), `_Z9_L=2.0539`.
- **Band-2 (`0630014473524d52`, 8320):** `w48_hnf_lll12` Pass-3 (`.L8d_lp:`, `80/42/2/1/0*KZ`, `KZ=136.5k`, `DF=105/113/124k`), `EB25`+`M5=17.63`, PT16 (`sb >= 6`, `26.60*nc+1.10*nb`), `_Z9_HL=4.3996`.
- **Cof/LA/Desc:** `f=63.2707`, `187*3*2^51+1` (`crt14=62.8074`, `COF612=False`), NTT (`2.440/2.484`, `2.182/2.198`, `23.626`), SRT `1340/4120/6000`, MR `15.2k/35.2k`, `strip68` `2449/2301`, `W24_SZ_LT=0.1838`, `split=60.8661`, `la=59.3512` (`IH=165`, `bw=[384,32]`, `log2_N_cap=log2_Ns_cap=30.983787`), `boot_dp.b85`, `tau1=1290.0`.

## 4. L1 vs L2
- **L1:** `CDQ32K(50M,B=2,G6,U12)` (`thm_a1_tele`, Buthe 2018, `C*F<1e2`), `JB4096`, `JA()`, flat-64, `SB.Em`+`x19..x29`/SP canaries+COF `Fraction` interp+`W41_WIT_SHA256`, `clang -Werror`. **L2:** `W21_NC27=1.47e-9`, NFS, BW/SM, IID DAG, 2-seed blind `mean+3*SE`: `slab` (`af05eb887350b708`), `clat` (`0630014473524d52`), `N7-4X` (`sb >= 6`).

## 5. Locks, Rows & RAM
- **Digests:** `rb_ub=b43491507eb8f445`, `W5170_RB_UB=8fc5c9f48ef4ee9f5db956807f4b219e037268b7d2437e0e7d893b9f7b1bede3`, `boot_dp=8cca9ae063529eb6`, `slab=af05eb887350b708`, `clat=0630014473524d52`, `wit=ac65d6df7bc2aedc`.
- **Rows (`71.711073050`, `cap_scale=0.87`):** collection=71.582068098 chi_setup=35.712287620 la=64.899315077 gen=59.414010867 lists=65.559573973 two_logs=67.480307866 canon=50.572656004 sm=58.800983653 misc=62.006724433 fb=60.836661288 split=64.435839501 gtree=61.400984918 log_reconstruct=46.665274367 cert=50.000001000 verify=11.000001000 wrapper=53.712288000 output=11.761902223
- **RAM:** `score=63.9925`, `list=63.9189`, `emit=63.5493`, `f=63.2707`, `crt14=62.8074`, `split=60.8661`, `la=59.3512`, `machine=92.0605<100`.
- **9 `kernels_*.s`:** desc.s(19762,bc0fa5c1) pt.s(9579,2f320fd6) v32.s(23952,0225f994) w11_boot_ecm.s(52260,8f0ba709) w11_cof_b15.s(39181,73916df3) w11_dmr.s(39654,c2da911e) w11_s4.s(19797,58c50ec1) w23.s(26905,9c8effef) w27.s(28362,d91cfb55).

## 6. Provenance
Cap-87 tightens only the LA population cap: cur28 max `2.3978645913e-7 < 2.78e-7*0.87 = 2.4186e-7`; all four live caps and the 8-scale monotone ladder remain enabled. The advertised `.8` sensitivity is rejected fail-closed because its cap is below cur28. Builds on `beea2dfe` (`v5900-pi`, `70.359807604`) (Oli Freuler/`odinfree`): W39 Minors 1-3 (`x19..x29`/SP, COF `Fraction`, `W41_WIT_SHA256`), `<256MB` `part=default`, LA `IH=165`, PT16 `26.60/1.10`, LLL12 Pass-3 (`136.5k`), SRT `1340/4120/6000`, MR `15.2k/35.2k`+`strip68`, `15.5u` slab, `EB25` clat.
