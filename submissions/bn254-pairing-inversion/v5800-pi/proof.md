# BN254 `bn254-pairing-inversion` `bn254-v5800` Proof (`<= 70.362750536`)

## 1. Curve & `(6,2)` SexTNFS
- **BN254 (`bn254-pairing-inversion`):** `u=4965661367192848881`, 254b `p,r`, `k=12`. Find `P=[k]G_1` with `e(P,Q)=g_T` (`output=11.761902224`, `GT==PI`).
- **SexTNFS:** `h_0(t)=t^6-2t^5+t^4+2t^3-4t+3` (`disc=-184832`, Dedekind, `|Aut|=3`, fold `6` via `C_3 x {-I}`), `sup_nf=377.01<448`, `sup_ng=465.95<=512`, `JA()`, `chi_setup` in `Ex()`.

## 2. Model, `FIX-U` & Sensitivities
- Scalar ARMv8.7-A `+ls64+lse` (`-mgeneral-regs-only -ffixed-x18 -Werror`, 0 SIMD/FP/x18/ADRP/libc/`os.fork()`, `advice=0`, `C_ref=20000`, `1.05x`, node `<2^64 B`, machine `<2^100 B`). `FIX-U` (`p_run>=0.999998`, `K=7194244577235879602`, `exp_run=71.721201621`) -> **`70.362750536`** (`70362750536`, `8795343817/125000000`).

| Scenario | `exp_run` | Claim | Delta |
|---|---:|---:|---:|
| `bn254-v5800` | 71.721201621 | 70.362750536 | 0.000m |
| `no_ls64_scalar` | 71.942080 | 70.583629 | +220.878m |
| `no_lse_scalar` | 72.456464 | 71.098013 | +735.262m |
| `plain_dickman_rho` | 71.817828 | 70.459377 | +96.626m |
| `cz_minus_gamma` | 71.957720 | 70.599269 | +236.518m |
| `conservative_lat_b2_plus10` | 73.105384 | 71.746933 | +1384.182m |
| `conservative_srt_030_cap` | 71.736415 | 70.377964 | +15.213m |
| `flat_shared_arena_ref` | 71.807293 | 70.448841 | +86.090m |
| `de_bruijn_tighter_cap` | 71.715130 | 70.356679 | -6.072m |
| `fb_corr_2x` | 71.725854 | 70.367403 | +4.652m |

## 3. Architecture
- **FD/Coll (`71.586161035`, `4.63333`):** `lf=67.50,lg=67.75,exc=0.00336,slack=85.27`, `Ra=297.38`, `Rb_GA=394.97`, `log2_V=83.661825`, `I4=83.61`, `p_mid=p_lat=39.0`; `lat_b2=2.87381`, `rep_lo=0.82657`, `cof=0.65486`, `sz=0.19503`, `lll=0.08306`.
- **Slab (`9548c60e2d33dbb8`):** `Ra = 303.5`, `sum_d3=477156520`, `score_node=63.9925<64`, `R5_64`, `m=8,9` 6D-26b, `_Z9_L=2.1324`.
- **Band-2 (`54b5fa5445772447`, 8320 lat):** `w48_hnf_lll12` (`.L8d_lp:`, `80/42/2/1/0*KZ`, `KZ=152k`, `DF=122/135/143k`), b13..15 `S_8`, PT16 (`sb >= 6`, `27.5*nc+1.15*nb`), `_Z9_HL=4.4966`.
- **Cof/LA/Desc:** `f_node=63.2707`, `187*3*2^51+1` (`crt14_node=62.8074`, `COF612=False`), `w58_ntt_leaf64` (`2.200/2.266/2.616`), `W24_SZ_LT=0.1838`, `split=60.8661`; `la_1own=59.2776` (`IH=184`); `boot_dp.b85`, `tau1=1290.0`.

## 4. Layer-1 vs Layer-2
- **L1:** `CDQ32K(50M,B=2,G6,U12)` (`thm_a1_tele`, Buthe 2018, `C*F<1e2`), `JB4096`, `JA()`, flat-64, `SB.Em`, `clang -Werror`. **L2:** `W21_NC27=1.47e-9`, NFS, BW/SM, IID DAG, 2-seed blind `mean+3*SE`: `w29_slab` (`9548c60e2d33dbb8`, fresh3 `z=-0.76s`, `gm=0`), `w23_clat` (`54b5fa5445772447`, fresh3 `z=-2.53s`, `gm=0`), `N7-4X` (`sb >= 6`).

## 5. Locks, Rows & RAM
- **Digests:** `rb_ub=b43491507eb8f445`, `W5170_RB_UB=8fc5c9f48ef4ee9f5db956807f4b219e037268b7d2437e0e7d893b9f7b1bede3`, `boot_dp.b85=8cca9ae063529eb6`, `w29_slab=9548c60e2d33dbb8`, `w23_clat=54b5fa5445772447`.
- **Rows (`71.721201621`):** collection=71.586161035 chi_setup=35.712287621 la=65.314325969 gen=59.962426616 lists=65.559573974 two_logs=67.515912264 canon=50.572656004 sm=58.800983654 misc=62.007228558 fb=60.836661289 split=64.448018160 gtree=61.405612082 log_reconstruct=46.665274368 cert=50.000001000 verify=11.000001000 wrapper=53.712288000 output=11.761902224
- **RAM:** `score=63.9925`, `list=63.9189`, `emit=63.5493`, `f=63.2707`, `crt14=62.8074`, `split=60.8661`, `la=59.2776`, `machine=92.0605<100`.
- **9 `.s`:** kernels_desc.s(25081,165d2f62) kernels_pt.s(9568,d2eb6bfd) kernels_v32.s(23952,0225f994) kernels_w11_boot_ecm.s(52472,a3e9c468) kernels_w11_cof_b15.s(38786,2f99537c) kernels_w11_dmr.s(40137,58513dcf) kernels_w11_s4.s(19797,58c50ec1) kernels_w23.s(26135,cf824cda) kernels_w27.s(29150,53ff1e52).

## 6. Provenance
Builds on `25b06ce3-a86e-45a6-8aca-e0748366a94b` (`v5700-pi`, `70.377496154`) (Oli Freuler / `odinfree`) with bit-exact `w48_hnf_lll12` (`KZ=152k`, `DF=122/135/143k`), fused leaf-64 NTT, `m=8` 6D-26b slab, and b13..15 `S_8` clat.
