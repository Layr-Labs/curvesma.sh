# BN254 `bn254-gt-dlp` `bn254-v5500` Standalone Proof (`<= 70.396031713`)

## 1. Curve, Target, `(6,2)` SexTNFS Pair & Tower Isomorphism
- **BN254:** `u=4965661367192848881=0x44e992b44a6909f1`, `p(u)=36u^4+36u^3+24u^2+6u+1` (254b), `r(u)=36u^4+36u^3+18u^2+6u+1` (254b), `k=12`, `log2(p^12)=3043.160`.
- **Target (`bn254-gt-dlp`):** Given `g_T, z in G_T` of prime order `r`, compute `k in [0, r-1]` with `g_T^k = z` (verified by one `G_T` exponentiation, `verify = 11.000001000`).
- **`(6,2)` SexTNFS:** `K=Q[t]/(h_0)`, `h_0(t)=t^6-2t^5+t^4+2t^3-4t+3` (`disc=-184832`, Dedekind maximal order proved in integers, `w_K=2`, `|Aut(K)|=3`). Folding by `6` uses strictly `Aut(K) x {-I} = C_3 x {-I}` (never `S_3`). `(f,g)`: `deg_Q(f)=48` (`sup_nf_bits=377.01<448`), `deg_Q(g)=12` (`sup_ng_bits=465.95<=512`), `sigma` involution & unit-index-1 proved in `JA()`. Tower isomorphism `F_p[t,x]/(h_0,g)->F_{p^12}` onto pinned `Fp2/Fp6/Fp12` basis/`g_T` is built in `chi_setup` (`35.712287621`) and checked in `Ex()`.

## 2. Cost Model, `FIX-U` Wrapper, `+ls64` & Sensitivity Table
- **Model (`classical-group-work-v2`):** Scalar ARMv8.7-A `+ls64+lse` (`-mgeneral-regs-only -ffixed-x18 -Werror`, 0 SIMD/FP/x18/ADRP/libc/`os.fork()`, `advice=0`, `C_ref=20000`, `1.05x` billing). All node RAM `<2^64 B` (0 RAM penalty); machine `<2^100 B`.
- **`FIX-U` (`-1.3585 bits`):** With single-run work `2^exp_run` and `p_run>=0.999998`, draw a 64b coin and run iff `U<gate_K=7194244577235879602` (`gate_K/2^64=0.390001`, `(gate_K/2^64)*p_run>0.39`, `((gate_K-1)/2^64)*0.999998<0.39`, `fix_u_gate_ok`). Expected `log2(1+(gate_K/2^64)*2^exp_run)` from `exp_run=71.754482797` (`decl 71.754482798`) gives `Decimal(80)` ceiling **`70.396031713`** (`score_numerator=70396031713`, `70396031713/1000000000`).
- **`ARMv8.7-A +ls64` (`ld64b`/`st64b`):** Permitted scalar GPR ops (0 SIMD/FP) atomically moving 8 contiguous 64b GPRs (`512b`, 64B-aligned, no `x18` overlap, checked in `SB.Em`). Paired `+lse` (`nols64`) and ARMv8.0 (`v80`) kernels are shipped and priced (`part=sensitivity`):

| Scenario | `exp_run` | Claim | Delta |
|---|---:|---:|---:|
| Shipped `bn254-v5500` (`+ls64+lse`) | `71.754482798` | `70.396031713` | `0.000m` |
| `no_ls64_scalar` (`+lse` only) | `71.925605` | `70.567154` | `+171.122m` |
| `no_lse_scalar` (ARMv8.0 scalar) | `72.432872` | `71.074421` | `+678.389m` |
| `plain_dickman_rho` | `71.850336` | `70.491885` | `+95.853m` |
| `cz_minus_gamma` | `71.989280` | `70.630829` | `+234.797m` |
| `conservative_lat_b2_plus10` | `73.118286` | `71.759835` | `+1363.803m` |
| `conservative_srt_030_cap` | `71.769474` | `70.411023` | `+14.991m` |
| `flat_shared_arena_ref` | `71.838672` | `70.480221` | `+84.189m` |
| `de_bruijn_tighter_cap` | `71.748334` | `70.389882` | `-6.150m` |
| `fb_corr_2x` | `71.759742` | `70.401291` | `+5.259m` |

## 3. End-to-End Algorithm Stages & Per-Cell Architecture
- **Sieving & FD:** `(lf=67.50,lg=67.75,exc=0.00336,slack=85.25)`, `Ra=297.39`, `Rb_GA=394.97`, `log2_V=83.661924`, `I4=83.61<=log2_V-0.05`, `p_mid=p_lat=39.0`, `N0=38.5<=HC=39.5`; FD & `C_3 x {-I}` proved in `JA()`.
- **Collection (`71.609052455`, `4.70711 Ir/cell`):** `lat_b2=2.93467`, `rep_lo=0.82677`, `cof=0.66456`, `scan_zero=0.19503`, `lat_lll=0.08608`:
  1. **10-Shell `[39.5,49.5]` Slab (`w29_slab=fa3e1b747d03fc97`):** `2,560` lat (`10x256`, `Ra_slab=303>Ra`, `sum_d3=476389072`, `K3L=20.5971`, `score_node=63.9785<64`), per-shell LUTs (`4D-27b` `m=0..1`, `5D-27b` `m=2..7`, `5D-26b` `m=8`, `6D-26b` `m=9`), exact `Gc_m`, `_w43_slab_t8_ls64_asm` (`_Z9_L=2.1726`, `_Z9_N=2.5463`, `_Z9_V=4.2743`).
  2. **Band-2 Sieve (`w23_clat=cd1d596901d0b5a9`, `8,320` lat, `fmt=46`):** Honest full-LLL `80/42/2/1/0*KZ` (`KZ=184k`, `W54_W30_HONEST_ON=True`), `BEST_N6B_FD` (`W22_DL3_FAST`), `W43_T8` `ak()`, and zero-bitmap `Design N6B` `w49_pt16_fused_ls64_asm` (`kernels_pt.s`, 15-op Pass 1 + `ld64b` 4-bkt `orr` skip + `W49Q2`, 0 stack buf, **`sb>=6` precondition** met by all 16 bins `sb in {8,9,11,12}`, `nc>=46`; zero-slack uniform `(1.55e3,1.52)` in `Fl()`/`dk()`). Caps: `_Z9_HL=4.5954`, `W27_CLAT_HI=4.1509`.
  3. **Cofactorization (`HG=61.69,L=50,BP=202,dk=61000`):** Exact `L=50` tree (`f_node=63.2707<64`), `priv52 CRT14` (`14/14` `3*2^51+1`, `di[13]=187*3*2^51+1`, `crt14_node=62.8074<64`, `W32_COF612_ON=False`), `w52_ntt_r64_lo_ls64_asm`, `W21_B15_BLD=1.5173`, `W24_SZ_LT=0.1838`, `N1(31,52)` (`split_ram=60.8661<64`).
- **Filtering & BW LA (`la=65.365318673`):** `H3` (`exc_crit=0.003334<0.00336`), Block Wiedemann over `Z/rZ` with 5 Schirokauer maps (`sm=58.800983653`), `la_1own=59.2776<64`.
- **6-Gate Bootstrap & Descent DAG (`two_logs=67.721072470`):** 4,096-lat IID DP (`boot_dp.b85`, `tau1=1290.0`, 6 gates, `90` subbins), pure-`k=1` Boole-Wald 64-row DAG (`1,026` nodes, `p_fail<1e-10`), `W5170` (`_aj=1.50`).

## 4. Layer-1 Unconditional Bounds vs Layer-2 Heuristics & Extrapolations
- **Layer-1 (Certified):** `CDQ32K(50M,B=2,G6,U12)` (`thm_a1_tele`) via **Buthe (2018)** Thm 2 (`|psi(x)-x|<=0.94*sqrt(x)` on `[1423,10^19]`, `C*F<1e2`); `JB4096` (`23,903` classes); pure-int `JA()`; flat-64 RAM (`stor_bound.py`); `SB.Em` & dual-target `clang -Werror`.
- **Layer-2 (Heuristics, Limitations & Extrapolations):**
  1. **Filter extrapolation (`W21_NC27=1.47e-9`):** `filtsim_raw` (`116/116`, `log2(U)=25..35`, ~15-50 cols) decays monotonely (`N_sw/U<=2.78e-7`, `all_runs_28_below_4caps=True`), extrapolated to production `log2(U)~60.5`.
  2. **Smoothness & norm shifts:** NFS `f`/`g` smoothness independence and norm shifts (`AR=+7.038578,EM=+1.584479`).
  3. **BW/SM rank:** Full rank of the 5 Schirokauer maps over `Z/rZ` and standard Block Wiedemann convergence.
  4. **Descent/bootstrap DAG (`H1,H_EB1,H3,H5,H_PGF`):** Special-q independence, Boole-Wald envelope, IID 6-gate survival.
  5. **Empirical `mean+3*SE` bounds & PT16 scope:** Finite-sample bounds on `w29_slab` (`fa3e1b747d03fc97`, 2-seed `2,560` lat; untouched 3rd `z=-1.30s`, 4th `z=-1.18s`, `gm=0`) and `w23_clat` (`cd1d596901d0b5a9`, 2-seed `8,320` lat; 3rd `z=-0.03s`, 4th `hb=20269991` `u3=4.5570<=4.5954`, `gm=0`). `Design N6B` clears `<=1.000` on uniform/clustered (`sb>=6,nc>=46`); a synthetic `bucket%4==0` adversary reaches `1.046x`.

## 5. Soundness Locks, Ledger Rows, Flat-64 RAM & Manifest
- **Pinned Digests (Both `W5170_RB_UB` Hashes Labeled):** witness blob `load_data()['rb_ub']['sha16']=b43491507eb8f445` (`A9=0`, `W5170_RB_UB_ON=True`); `dn()` table digest `sha256(repr(j.W5170_RB_UB))=8fc5c9f48ef4ee9f5db956807f4b219e037268b7d2437e0e7d893b9f7b1bede3`; `boot_dp.b85` `8cca9ae063529eb6`; `w29_slab` `fa3e1b747d03fc97`; `w23_clat` `cd1d596901d0b5a9`; `W20_CA/CB` in `geo_consistency_ok`.
- **Ledger Rows (`log2 Ir`, sum `exp_run=71.754482798`):** collection=71.609052455 chi_setup=35.712287621 la=65.365318673 gen=59.962426616 lists=65.559611521 two_logs=67.721072470 canon=50.572656020 sm=58.800983653 misc=62.007406748 fb=60.836661289 split=64.460556994 gtree=61.418955329 log_reconstruct=46.665274367 cert=50.000001000 verify=11.000001000 wrapper=53.712288000
- **Flat-64 RAM (`log2 B`):** `score_node=63.9785`, `list=63.9189`, `emit=63.5493`, `f_node=63.2707`, `crt14_node=62.8074`, `split=60.8661`, `la_1own=59.2776`, `machine_total=92.0529<100`.
- **9 `.s` Files (`18/18` `clang -Werror`):** `kernels_desc.s`(25595B,`2c1215bfcbf4ff2d`) `kernels_pt.s`(9259B,`1a42ecf31366164d`) `kernels_v32.s`(23952B,`0225f9948e363a0e`) `kernels_w11_boot_ecm.s`(52587B,`378b75ff35e85e83`) `kernels_w11_cof_b15.s`(36267B,`161860aae6348449`) `kernels_w11_dmr.s`(40198B,`a57a661a48806479`) `kernels_w11_s4.s`(19797B,`58c50ec190dec4de`) `kernels_w23.s`(25955B,`9ed4782bc386caf6`) `kernels_w27.s`(29399B,`0bbdb44f2f881f28`).

## 6. Provenance
Builds on scalar ARMv8.7-A `(6,2)` SexTNFS baseline `9103ac59-390c-4122-9820-9a984fa24083` (`bn254-gt-dlp`) (`70.399741168`, Oli Freuler / `odinfree`), upgrading PT16 to zero-bitmap `Design N6B`, 10-shell `[39.5,49.5]` slab, 8,320-lat `w23_clat`, and `HG=61.69` (`L=50`).
