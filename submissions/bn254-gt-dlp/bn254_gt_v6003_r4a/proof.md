# BN254 `bn254-gt-dlp` `bn254-v6003-n0-38375` (`<= 70.356484302`)

## 1. Curve & SexTNFS
- **BN254 (`bn254-gt-dlp`):** `u=4965661367192848881`, 254b `p,r`, `k=12`. Compute `k` with `g_T^k=z` (`verify=11.000001000`).
- **SexTNFS `(6,2)`:** `h_0(t)=t^6-2t^5+t^4+2t^3-4t+3` (`disc=-184832`, Dedekind, `|Aut|=3`, `C_3 x {-I}`), `sup_nf=377.01<448`, `sup_ng=465.95<=512`, `JA()`, `chi_setup`.

## 2. Model, `FIX-U` & Sensitivities
- Scalar ARMv8.7-A `+ls64+lse` (`-mgeneral-regs-only -ffixed-x18 -Werror`, 0 SIMD/FP/x18/ADRP/libc/fork, `advice=0`, `C_ref=20000`, `1.05x`, node `<2^64 B`, machine `<2^100 B`). `FIX-U` (`p_run>=0.999998`, `K=7194244577235879602`, `exp_run=71.714935387`) -> **`70.356484302`** (`70356484302`, `70356484302/1000000000`).

| Scenario | `exp_run` | Claim | Delta |
|---|---:|---:|---:|
| `bn254-v6003-n0-38375` | 71.714935387 | 70.356484302 | 0.000m |
| `no_ls64_scalar` | 71.942681 | 70.584230 | +227.651m |
| `no_lse_scalar` | 72.452589 | 71.094138 | +737.559m |
| `plain_dickman_rho` | 71.811943 | 70.453492 | +96.913m |
| `cz_minus_gamma` | 71.952219 | 70.593768 | +237.189m |
| `conservative_lat_b2_plus10` | 73.103023 | 71.744572 | +1387.993m |
| `conservative_srt_030_cap` | 71.730065 | 70.371614 | +15.035m |
| `flat_shared_arena_ref` | 71.801480 | 70.443028 | +86.449m |
| `de_bruijn_tighter_cap` | 71.709095 | 70.350644 | -5.935m |
| `fb_corr_2x` | 71.719585 | 70.361134 | +4.555m |

## 3. Architecture
- **FD/Coll (`71.582642563`, `4.61984`):** `lf=67.50,lg=67.75,exc=0.00336,slack=85.05`, `Ra=297.38`, `Rb_GA=394.97`, `log2_V=83.661924`, `I4=83.61`, `p_mid=p_lat=39`; `lat_b2=2.87337`, `rep_lo=0.82657`, `cof=0.64876`, `sz=0.19503`, `lll=0.07612`.
- **Slab (`af05eb887350b708`):** `Ra = 303.5`, `sum_d3=477156520`, `score=63.9925<64`, `R5_64`, 9sh `[39.5,48.5]`, `15.5u` (`FO<=2^42`), `_Z9_L=2.0539`.
- **Band-2 (`0630014473524d52`, 8320):** `w48_hnf_lll12` Pass-3 (`.L8d_lp:`, `80/42/2/1/0*KZ`, `KZ=136.5k`, `DF=105/113/124k`), `EB25`+`M5=17.63`, PT16 (`sb >= 6`, `26.60*nc+1.10*nb`), `_Z9_HL=4.3996`.
- **Cof/LA/Desc:** `f=63.2707`, `187*3*2^51+1` (`crt14=62.8074`, `COF612=False`), NTT (`2.440/2.484`, `2.182/2.198`, `23.626`), SRT `1340/4120/6000`, MR `15.2k/35.2k`, `strip68` `2449/2301`, `W24_SZ_LT=0.1838`, `split=60.8661`, `la=59.2776` (`IH=165`), `boot_dp.b85`, `tau1=1290.0`.

## 4. L1 vs L2
- **L1:** `CDQ32K(50M,B=2,G6,U12)` (`thm_a1_tele`, Buthe 2018, `C*F<1e2`), `JB4096`, `JA()`, flat-64, `SB.Em`+`x19..x29`/SP canaries+COF `Fraction` interp+`W41_WIT_SHA256`, `clang -Werror`. **L2:** `W21_NC27=1.47e-9`, NFS, BW/SM, IID DAG, 2-seed blind `mean+3*SE`: `slab` (`af05eb887350b708`), `clat` (`0630014473524d52`), `N7-4X` (`sb >= 6`).

## 5. Locks, Rows & RAM
- **Digests:** `rb_ub=b43491507eb8f445`, `W5170_RB_UB=8fc5c9f48ef4ee9f5db956807f4b219e037268b7d2437e0e7d893b9f7b1bede3`, `boot_dp=8cca9ae063529eb6`, `slab=af05eb887350b708`, `clat=0630014473524d52`, `wit=ac65d6df7bc2aedc`.
- **Rows (`71.714935387`):** collection=71.582642563 chi_setup=35.712287621 la=65.275888155 gen=59.962426616 lists=65.514745971 two_logs=67.480307854 canon=50.572656079 sm=58.800983652 misc=62.006932540 fb=60.836661289 split=64.435839500 gtree=61.400984918 log_reconstruct=46.665274366 cert=50.000001000 verify=11.000001000 wrapper=53.712288000
- **RAM:** `score=63.9925`, `list=63.9189`, `emit=63.5493`, `f=63.2707`, `crt14=62.8074`, `split=60.8661`, `la=59.2776`, `machine=92.0605<100`.
- **9 `kernels_*.s`:** desc.s(19762,bc0fa5c1) pt.s(9579,2f320fd6) v32.s(23952,0225f994) w11_boot_ecm.s(52260,8f0ba709) w11_cof_b15.s(39181,73916df3) w11_dmr.s(39654,c2da911e) w11_s4.s(19797,58c50ec1) w23.s(26905,9c8effef) w27.s(28362,d91cfb55).

## 6. Provenance
Builds on `85da220f` (`v5900-gt`, `70.359807604`) (Oli Freuler/`odinfree`): W39 Minors 1-3 (`x19..x29`/SP, COF `Fraction`, `W41_WIT_SHA256`), `<256MB` `part=default`, LA `IH=165`, PT16 `26.60/1.10`, LLL12 Pass-3 (`136.5k`), SRT `1340/4120/6000`, MR `15.2k/35.2k`+`strip68`, `15.5u` slab, `EB25` clat.

## `bn254-v6003-n0-38375`: `P.N0 = 38.375` + `OP['slack'] = 85.05`
- Single change in `pt_pop.py`: `N0=38.5` -> `N0=38.375` (zero `.s` edits, SHA-256 witnesses intact).
- Exact output (`model_bn254_v6.py`): `claim_exact = 70.35648430148049` (declared `70.356484302`, `-0.0473 mbit` vs `v6002-sl8505`, `-0.0832 mbit` vs `v6001-sl8520`, `-0.0950 mbit` below `odinfree`).
- `exp_run = 71.71493538673357`, `K_gate = 7194244577235879602` (`gate_passes=True`), `succ_exact=1.0`, `succ_decl=0.999998`, `A.IB=37.0 <= N0=38.375 <= P.HC=39.5`.
- `P.N0` sweep: `37.000` (`+2.1366`), `37.500` (`+0.8834`), `37.750` (`+0.4268`), `38.000` (`+0.1101`), `38.125` (`+0.0117`), `38.250` (`-0.0420`), **`38.375` (`-0.0473`)**, `38.500` (`0.0000`), `38.750` (`+0.2714`).
- `OP['slack'] = 85.05` local min (`85.00`: `+0.1910`; `85.10`: `+0.0221`). Dead: `M.IB`, `M.fZ`, `OP['p_cut']`. Locked: `P.HC`, `P.W21_NC27`, `c_tail_z6`, `W15_B15_APP_C3`.
- RAM caps respected (`score_1node_ram_log2 < 64`, `list_1node_ram_log2 < 64`, `la mem_1own_log2 < 60`, machine RAM `< 2^100 B`). Zero files outside `pt_pop.py`/metadata modified.
