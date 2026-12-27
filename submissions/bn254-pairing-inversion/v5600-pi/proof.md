# BN254 `bn254-pairing-inversion` `bn254-v5600` Standalone Proof (`<= 70.387252544`)

## 1. Curve, Target, `(6,2)` SexTNFS Pair & Tower Isomorphism
- **BN254:** `u=4965661367192848881=0x44e992b44a6909f1`, `p(u)=36u^4+36u^3+24u^2+6u+1` (254b), `r(u)=36u^4+36u^3+18u^2+6u+1` (254b), `k=12`, `log2(p^12)=3043.160`.
- **Target (`bn254-pairing-inversion`):** Given `Q in G_2, g_T in G_T`, find `P in G_1` with `e(P, Q) = g_T` via `k = dlog_{e(G_1,Q)}(g_T)` using the identical `bn254-gt-dlp` solver and `P = [k]G_1` (`output = 11.761902224`, `GT == PI`).
- **`(6,2)` SexTNFS:** `K=Q[t]/(h_0)`, `h_0(t)=t^6-2t^5+t^4+2t^3-4t+3` (`disc=-184832`, Dedekind maximal order proved in integers, `w_K=2`, `|Aut(K)|=3`). Folding by `6` uses strictly `Aut(K) x {-I} = C_3 x {-I}` (never `S_3`). `(f,g)`: `deg_Q(f)=48` (`sup_nf_bits=377.01<448`), `deg_Q(g)=12` (`sup_ng_bits=465.95<=512`), `sigma` involution & unit-index-1 proved in `JA()`. Tower isomorphism `F_p[t,x]/(h_0,g)->F_{p^12}` onto pinned `Fp2/Fp6/Fp12` basis/`g_T` is built in `chi_setup` (`35.712287621`) and checked in `Ex()`.

## 2. Cost Model, `FIX-U` Wrapper, `+ls64` & Sensitivity Table
- **Model (`classical-group-work-v2`):** Scalar ARMv8.7-A `+ls64+lse` (`-mgeneral-regs-only -ffixed-x18 -Werror`, 0 SIMD/FP/x18/ADRP/libc/`os.fork()`, `advice=0`, `C_ref=20000`, `1.05x` billing). All node RAM `<2^64 B` (0 RAM penalty); machine `<2^100 B`.
- **`FIX-U` (`-1.3585 bits`):** With single-run work `2^exp_run` and `p_run>=0.999998`, draw a 64b coin and run iff `U<gate_K=7194244577235879602` (`gate_K/2^64=0.390001`, `(gate_K/2^64)*p_run>0.39`, `((gate_K-1)/2^64)*0.999998<0.39`, `fix_u_gate_ok`). Expected `log2(1+(gate_K/2^64)*2^exp_run)` from `exp_run=71.745703628` (`decl 71.745703629`) gives `Decimal(80)` ceiling **`70.387252544`** (`score_numerator=70387252544`, `1099800821/15625000`).
- **`ARMv8.7-A +ls64` (`ld64b`/`st64b`):** Permitted scalar GPR ops (0 SIMD/FP) atomically moving 8 contiguous 64b GPRs (`512b`, 64B-aligned, no `x18` overlap, checked in `SB.Em`). Paired `+lse` (`nols64`) and ARMv8.0 (`v80`) kernels are shipped and priced (`part=sensitivity`):

| Scenario | `exp_run` | Claim | Delta |
|---|---:|---:|---:|
| Shipped `bn254-v5600` (`+ls64+lse`) | `71.745703629` | `70.387252544` | `0.000m` |
| `no_ls64_scalar` | `71.927710` | `70.569259` | `+182.006m` |
| `no_lse_scalar` | `72.439088` | `71.080637` | `+693.384m` |
| `plain_dickman_rho` | `71.841693` | `70.483242` | `+95.989m` |
| `cz_minus_gamma` | `71.980736` | `70.622285` | `+235.032m` |
| `conservative_lat_b2_plus10` | `73.114820` | `71.756369` | `+1369.116m` |
| `conservative_srt_030_cap` | `71.760865` | `70.402414` | `+15.161m` |
| `flat_shared_arena_ref` | `71.830387` | `70.471935` | `+84.682m` |
| `de_bruijn_tighter_cap` | `71.739701` | `70.381250` | `-6.003m` |
| `fb_corr_2x` | `71.750984` | `70.392533` | `+5.280m` |

## 3. End-to-End Algorithm Stages & Per-Cell Architecture
- **Sieving & FD:** `(lf=67.50,lg=67.75,exc=0.00336,slack=85.27)`, `Ra=297.38`, `Rb_GA=394.97`, `log2_V=83.661825`, `I4=83.61<=log2_V-0.05`, `p_mid=p_lat=39.0`, `N0=38.5<=HC=39.5`; FD & `C_3 x {-I}` proved in `JA()`.
- **Collection (`71.600103653`, `4.67832 Ir/cell`):** `lat_b2=2.91304`, `rep_lo=0.82657`, `cof=0.66222`, `scan_zero=0.19503`, `lat_lll=0.08146`:
  1. **10-Shell `[39.5,49.5]` Slab (`w29_slab=51f7e274128f7f2b`):** `2,560` lat (`Ra = 303.5`, `sum_d3=477156520`, `ell_pts=59375`, `K3L=20.5971`, `score_node=63.9925<64`), `R5_64`, per-shell LUTs (`4D-27b`/`5D-27b`/`5D-26b`/`6D-26b`), exact `Gc_m` (`+64*5e5`), `_w43_slab_t8_ls64_asm` (`_Z9_L=2.1658`, `_Z9_N=2.5374`, `_Z9_V=4.2613`).
  2. **Band-2 (`w23_clat=88893ee586315c91`, `8,320` lat, `fmt=46`):** Deep-LLL (`delta=127/128, cap=16`, `.L8d_lp:` in `w48_hnf_lll12_ls64_asm`), honest `80/42/2/1/0*KZ` (`KZ=184k`), `BEST_N6B_FD`, `W43_T8` `ak()`, and zero-bitmap `Design N7-HYB` `w49_pt16_fused_ls64_asm` (**`sb >= 6`**, `nc>=46`, `27.5*nc+1.26*nb`, `(1.42e3,1.26)`). Caps: `_Z9_HL=4.5549`, `W27_CLAT_HI=4.1103`.
  3. **Cofactorization (`HG=61.692,L=50,BP=202,dk=61000`):** `f_node=63.2707<64`, `priv52 CRT14` (`187*3*2^51+1`, `crt14_node=62.8074<64`, `W32_COF612_ON=False`), `w52_ntt_r64_lo_ls64_asm`, `Q2`/`ZO`/`ZC` SRT leaves (`H1=1400`, 6-sq `H0=4350`, `H2=6250`), `W21_B15_BLD=1.5173`, `W24_SZ_LT=0.1838`, `dp=1.745/dm=1.725`, `N1(31,52)` (`split=60.8661<64`).
- **LA (`la=65.322289273`, `sm=58.800983654`):** `H3` (`exc_crit=0.003334<0.00336`), BW over `Z/rZ` + single-load `ld64b` Z6 tail (`IH=188`), `la_1own=59.2776<64`.
- **Bootstrap & Descent (`two_logs=67.718104843`):** 4,096-lat IID DP (`boot_dp.b85`, `tau1=1290.0`, 6 gates, 90 subbins, `Of=IL=14200`), 64-row Boole-Wald DAG (`1,026` nodes, `p_fail<1e-10`), `W5170` (`_aj=1.32`).

## 4. Layer-1 Unconditional Bounds vs Layer-2 Heuristics & Extrapolations
- **Layer-1 (Certified):** `CDQ32K(50M,B=2,G6,U12)` (`thm_a1_tele`) via **Buthe (2018)** Thm 2 (`|psi(x)-x|<=0.94*sqrt(x)` on `[1423,10^19]`, `C*F<1e2`); `JB4096` (`23,903` classes); pure-int `JA()`; flat-64 RAM (`stor_bound.py`); `SB.Em` & dual-target `clang -Werror`.
- **Layer-2 (Heuristics, Limitations & Extrapolations):**
  1. **Filter extrapolation (`W21_NC27=1.47e-9`):** `filtsim_raw` (`116/116`, `log2(U)=25..35`, ~15-50 cols) decays monotonely (`N_sw/U<=2.78e-7`, `all_runs_28_below_4caps=True`), extrapolated to production `log2(U)~60.5`.
  2. **Smoothness & norm shifts:** NFS `f`/`g` smoothness independence and norm shifts (`AR=+7.038578,EM=+1.584479`).
  3. **BW/SM rank:** Full rank of the 5 Schirokauer maps over `Z/rZ` and standard Block Wiedemann convergence.
  4. **Descent/bootstrap DAG (`H1,H_EB1,H3,H5,H_PGF`):** Special-q independence, Boole-Wald envelope, IID 6-gate survival.
  5. **Empirical `mean+3*SE` bounds & PT16 scope:** Finite-sample bounds on `w29_slab` (`51f7e274128f7f2b`, 2-seed `2,560` lat; untouched 3rd-seed `z=-0.63s`, `gm=0`) and `w23_clat` (`88893ee586315c91`, 2-seed `8,320` lat; untouched 3rd-seed `z=-1.05s`, `gm=0`). `Design N7-HYB` clears `<=1.000` on uniform/clustered (`sb >= 6`, `nc>=46`, `27.5*nc+1.26*nb`).

## 5. Soundness Locks, Ledger Rows, Flat-64 RAM & Manifest
- **Pinned Digests (Both `W5170_RB_UB` Hashes Labeled):** witness blob `load_data()['rb_ub']['sha16']=b43491507eb8f445` (`A9=0`, `W5170_RB_UB_ON=True`); `dn()` table digest `sha256(repr(j.W5170_RB_UB))=8fc5c9f48ef4ee9f5db956807f4b219e037268b7d2437e0e7d893b9f7b1bede3`; `boot_dp.b85` `8cca9ae063529eb6`; `w29_slab` `51f7e274128f7f2b`; `w23_clat` `88893ee586315c91`; `W20_CA/CB` in `geo_consistency_ok`.
- **Ledger Rows (`log2 Ir`, sum `exp_run=71.745703629`):** collection=71.600103653 chi_setup=35.712287621 la=65.322289273 gen=59.962426616 lists=65.559573974 two_logs=67.718104843 canon=50.572656004 sm=58.800983654 misc=62.007834725 fb=60.836661289 split=64.460556995 gtree=61.418955329 log_reconstruct=46.665274368 cert=50.000001000 verify=11.000001000 wrapper=53.712288000 output=11.761902224
- **Flat-64 RAM (`log2 B`):** `score_node=63.9925`, `list=63.9189`, `emit=63.5493`, `f_node=63.2707`, `crt14_node=62.8074`, `split=60.8661`, `la_1own=59.2776`, `machine_total=92.0605<100`.
- **9 `.s` Files (`18/18` `clang -Werror`):** `kernels_desc.s`(25135B,`ace074bf00052502`) `kernels_pt.s`(9447B,`626e79d9468cdb14`) `kernels_v32.s`(23952B,`0225f9948e363a0e`) `kernels_w11_boot_ecm.s`(52587B,`20d7f87438568a5d`) `kernels_w11_cof_b15.s`(36949B,`5cdac05c6adaed08`) `kernels_w11_dmr.s`(40168B,`151396bc49b3fcce`) `kernels_w11_s4.s`(19797B,`58c50ec190dec4de`) `kernels_w23.s`(25955B,`9ed4782bc386caf6`) `kernels_w27.s`(29399B,`57c790a2e29f1f27`).

## 6. Provenance
Builds on scalar ARMv8.7-A `(6,2)` SexTNFS baseline `1a9bae87-f0ea-4320-a65b-43724ec060f0` (`bn254-pairing-inversion`, `70.396031713`) (Oli Freuler / `odinfree`), stacking Deep-LLL `w48_hnf_lll12_ls64_asm` + 8,320-lat `w23_clat`, 64-entry `R5_64` `Ra = 303.5` 10-shell slab, Design N7-HYB uniform-scatter PT16 (`1.42e3, 1.26`), parameterized 6-sq SRT leaves, and single-load `ld64b` Z6 LA tail.
