# BN254 `bn254-pairing-inversion` `bn254-v6100` (`<= 70.353589830`)

## 1. Curve & SexTNFS
- **BN254 (`bn254-pairing-inversion`):** `u=4965661367192848881`, 254b `p,r`, `k=12`. Find `P=[k]G_1` with `e(P,Q)=g_T` (`output=11.761902224`, `GT==PI`).
- **SexTNFS `(6,2)`:** `h_0(t)=t^6-2t^5+t^4+2t^3-4t+3` (`disc=-184832`, Dedekind, `|Aut|=3`, `C_3 x {-I}`), `sup_nf=377.01<448`, `sup_ng=465.95<=512`, `JA()`, `chi_setup`.

## 2. Model, `FIX-U` & Sensitivities
- Scalar ARMv8.7-A `+ls64+lse` (`-mgeneral-regs-only -ffixed-x18 -Werror`, 0 SIMD/FP/x18/ADRP/libc/fork, `advice=0`, `C_ref=20000`, `1.05x`, node `<2^64 B`, machine `<2^100 B`). `FIX-U` (`p_run>=0.999998`, `K=7194244577235879602`, `exp_run=71.712040915`) -> **`70.353589830`** (`70353589830`, `7035358983/100000000`).

| Scenario | `exp_run` | Claim | Delta |
|---|---:|---:|---:|
| `bn254-v6100` | 71.712040915 | 70.353589830 | 0.000m |
| `no_ls64_scalar` | 71.942000 | 70.583549 | +229.959m |
| `no_lse_scalar` | 72.450824 | 71.092373 | +738.783m |
| `plain_dickman_rho` | 71.809086 | 70.450635 | +97.045m |
| `cz_minus_gamma` | 71.949541 | 70.591090 | +237.500m |
| `conservative_lat_b2_plus10` | 73.101882 | 71.743430 | +1389.840m |
| `conservative_srt_030_cap` | 71.727271 | 70.368820 | +15.230m |
| `flat_shared_arena_ref` | 71.798664 | 70.440213 | +86.623m |
| `de_bruijn_tighter_cap` | 71.706144 | 70.347693 | -5.897m |
| `fb_corr_2x` | 71.716570 | 70.358119 | +4.529m |

## 3. Architecture
- **FD/Coll (`71.579579749`, `4.61224`):** `lf=67.50,lg=67.75,exc=0.00336,slack=85.27`, `Ra=297.38`, `Rb_GA=394.97`, `log2_V=83.661825`, `I4=83.61`, `p_mid=p_lat=39`; `lat_b2=2.87302`, `rep_lo=0.82521`, `cof=0.64696`, `sz=0.19503`, `lll=0.07202`.
- **Slab (`af05eb887350b708`):** `Ra = 303.5`, `sum_d3=477156520`, `score=63.9925<64`, `R5_64`, 9sh `[39.5,48.5]`, `15.5u` (`FO<=2^42`), `_Z9_L=2.0539`.
- **Band-2 (`62fc7d4144cd07c3`, 8320):** `w48_hnf_lll12` Pass-4 (`.L8d_lp:`, `80/42/2/1/0*KZ`, `KZ=130.0k`, `DF=100/108/118k`), `EB32`+`a2=15(0+24)`+`M5=17.63`, PT16 (`sb >= 6`, `24.30*nc+1.05*nb`), `_Z9_HL=4.3989`.
- **Cof/LA/Desc:** `f=63.2707`, `187*3*2^51+1` (`crt14=62.8074`, `COF612=False`), NTT (`2.440/2.484`, `2.176/2.187/2.600`, `23.626`), SRT `1255/3955/5705`, MR `11.7k/29.2k`+CRT5..8 (`103.0..187.0`/`130.3..222.7`), unfold CF (`0.718/1.178/1.706/1.685`), `strip68` `2449/2301`, `W24_SZ_LT=0.1838`, `split=60.8661`, `la=59.2776` (`IH=159`), `boot_dp.b85`, `tau1=1290.0`.

## 4. L1 vs L2
- **L1:** `CDQ32K(50M,B=2,G6,U12)` (`thm_a1_tele`, Buthe 2018, `C*F<1e2`), `JB4096`, `JA()`, flat-64, `SB.Em`+canaries+COF `Fraction`+`W44_WIT_SHA256`, `clang -Werror`. **L2:** `NC27=1.47e-9`, NFS, BW/SM, IID DAG, 2-seed blind `mean+3*SE`: `slab` (`af05eb887350b708`), `clat` (`62fc7d4144cd07c3`), `N7-4X` (`sb >= 6`).

## 5. Locks, Rows & RAM
- **Digests:** `rb_ub=b43491507eb8f445`, `W5170_RB_UB=8fc5c9f48ef4ee9f5db956807f4b219e037268b7d2437e0e7d893b9f7b1bede3`, `boot_dp=8cca9ae063529eb6`, `slab=af05eb887350b708`, `clat=62fc7d4144cd07c3`, `wit=4da30422a35d0450`.
- **Rows (`71.712040915`):** collection=71.579579749 chi_setup=35.712287621 la=65.263534006 gen=59.962426616 lists=65.559573974 two_logs=67.469629657 canon=50.572656004 sm=58.800983654 misc=62.006635191 fb=60.836661289 split=64.434103238 gtree=61.399820060 log_reconstruct=46.665274368 cert=50.000001000 verify=11.000001000 wrapper=53.712288000 output=11.761902224
- **RAM:** `score=63.9925,list=63.9189,emit=63.5493,f=63.2707,crt14=62.8074,split=60.8661,la=59.2776,mach=92.0605<100`.
- **9 `.s`:** desc.s(19752,03e1734c) pt.s(10234,a7c74516) v32.s(22943,717f9f2a) w11_boot_ecm.s(52260,2a46bcda) w11_cof_b15.s(40242,5f778293) w11_dmr.s(40247,a3d23ffa) w11_s4.s(19003,3df9fca6) w23.s(27123,f5aeae35) w27.s(29378,97a117e8).

## 6. Provenance
On `0c38ed69` (`v6000-pi`, `70.356579283`) (Oli Freuler/`odinfree`): 8 W44 cuts (PT16, LLL12 P4, Unfold CF, SRT, MR+CRT5..8, LA `IH=159`, `EB32`+`a2=15`, COF NTT); W39 Minors 1-3 & `<256MB` serialized runner kept.
