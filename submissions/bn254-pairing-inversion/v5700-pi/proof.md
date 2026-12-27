# BN254 `bn254-pairing-inversion` `bn254-v5700` Proof (`<= 70.377496154`)

## 1. Curve, Target, `(6,2)` SexTNFS & Tower Iso
- **BN254:** `u=4965661367192848881=0x44e992b44a6909f1`, `p(u)=36u^4+36u^3+24u^2+6u+1` (254b), `r(u)=36u^4+36u^3+18u^2+6u+1` (254b), `k=12`.
- **Target (`bn254-pairing-inversion`):** Given `Q in G_2, g_T in G_T`, find `P in G_1` with `e(P, Q) = g_T` via `k = dlog_{e(G_1,Q)}(g_T)` using the identical `bn254-gt-dlp` solver and `P = [k]G_1` (`output = 11.761902224`, `GT == PI`).
- **`(6,2)` SexTNFS:** `h_0(t)=t^6-2t^5+t^4+2t^3-4t+3` (`disc=-184832`, Dedekind maximal order, `|Aut(K)|=3`). Folding by `6` uses `C_3 x {-I}` (never `S_3`). `deg_Q(f)=48` (`sup_nf=377.01<448`), `deg_Q(g)=12` (`sup_ng=465.95<=512`), `sigma` & unit-index-1 in `JA()`. Tower iso built in `chi_setup` (`35.712287621`), checked in `Ex()`.

## 2. Cost Model, `FIX-U`, `+ls64` & Sensitivities
- **Model (`classical-group-work-v2`):** Scalar ARMv8.7-A `+ls64+lse` (`-mgeneral-regs-only -ffixed-x18 -Werror`, 0 SIMD/FP/x18/ADRP/libc/`os.fork()`, `advice=0`, `C_ref=20000`, `1.05x`). Node RAM `<2^64 B`; machine `<2^100 B`.
- **`FIX-U`:** `p_run>=0.999998`, `gate_K=7194244577235879602` (`fix_u_gate_ok`), `exp_run=71.735947238` (`decl 71.735947239`) -> `Decimal(80)` ceiling **`70.377496154`** (`score_numerator=70377496154`, `35188748077/500000000`).
- **`+ls64` & Sensitivities (`part=sensitivity`):**

| Scenario | `exp_run` | Claim | Delta |
|---|---:|---:|---:|
| Shipped `bn254-v5700` | `71.735947239` | `70.377496154` | `0.000m` |
| `no_ls64_scalar` | `71.943460` | `70.585009` | `+207.513m` |
| `no_lse_scalar` | `72.466043` | `71.107592` | `+730.096m` |
| `plain_dickman_rho` | `71.831756` | `70.473305` | `+95.809m` |
| `cz_minus_gamma` | `71.970554` | `70.612103` | `+234.607m` |
| `conservative_lat_b2_plus10` | `73.111051` | `71.752600` | `+1375.104m` |
| `conservative_srt_030_cap` | `71.751195` | `70.392744` | `+15.248m` |
| `flat_shared_arena_ref` | `71.821188` | `70.462737` | `+85.241m` |
| `de_bruijn_tighter_cap` | `71.729937` | `70.371486` | `-6.010m` |
| `fb_corr_2x` | `71.741263` | `70.382812` | `+5.316m` |

## 3. Stages & Per-Cell Architecture
- **FD:** `(lf=67.50,lg=67.75,exc=0.00336,slack=85.27)`, `Ra=297.38`, `Rb_GA=394.97`, `log2_V=83.661825`, `I4=83.61`, `p_mid=p_lat=39.0`, `N0=38.5<=HC=39.5`.
- **Collection (`71.589449967`, `4.64390 Ir/cell`):** `lat_b2=2.87527`, `rep_lo=0.82657`, `cof=0.66022`, `scan_zero=0.19503`, `lat_lll=0.08681`:
  1. **Slab `[39.5,49.5]` (`69983c6c5ecb4bde`):** `2,560` lat (`Ra = 303.5`, `sum_d3=477156520`, `K3L=20.4718`, `score_node=63.9925<64`), `R5_64`, legal 8D `S_8` Deep-LLL (`a_2..a_5=0`) + outer `lk=dim`, threaded `_w43_slab_t8_ls64_asm` (`5.32`, `_Z9_L=2.1343`, `_Z9_N=2.4438`, `_Z9_V=4.4165`).
  2. **Band-2 (`4d8ce14fbb7fd0c0`, `8,320` lat, `fmt=46`):** Deep-LLL (`.L8d_lp:` `w48_hnf_lll12_ls64_asm`), `80/42/2/1/0*KZ` (`KZ=184k`), `OPT_FD`, 8x chord (`M5=17.90`), threaded T8 `ak()` (`c_>=3`), `Design N7-4X` `w49_pt16_fused_ls64_asm` (**`sb >= 6`**, `27.5*nc+1.15*nb`). Caps: `_Z9_HL=4.4983`, `W27_CLAT_HI=4.0156`.
  3. **Cof (`HG=61.692,L=50,BP=202`):** `f_node=63.2707`, `priv52 CRT14` (`187*3*2^51+1`, `crt14_node=62.8074`, `W32_COF612_ON=False`), `T7` `w52_ntt_r64_lo_ls64_asm`, SRT (`H1=1400,H0=4350,H2=6250`), `W21_B15_BLD=1.5173`, `W24_SZ_LT=0.1838`, `split=60.8661`.
- **LA (`la=65.314325969`, `sm=58.800983654`):** `H3` (`exc_crit=0.003334`), BW + `x9` `ld64b` Z6 tail (`IH=184`), `la_1own=59.2776`.
- **Descent (`two_logs=67.717926799`):** IID DP (`boot_dp.b85`, `tau1=1290.0`, `Of=IL=14200`), 64-row DAG (`1,026` nodes, `_aj=1.32`).

## 4. Layer-1 Certified vs Layer-2 Heuristics
- **Layer-1:** `CDQ32K(50M,B=2,G6,U12)` (`thm_a1_tele`, **Buthe (2018)** Thm 2, `C*F<1e2`); `JB4096`; pure-int `JA()`; flat-64 RAM; `SB.Em` & dual-target `clang -Werror`.
- **Layer-2:** (1) Filter `W21_NC27=1.47e-9` extrapolated from `filtsim_raw` (`116/116`); (2) NFS `f`/`g` smoothness independence & norm shifts; (3) BW/5-SM full rank; (4) Descent/bootstrap IID DAG; (5) 2-seed empirical `mean+3*SE`: `w29_slab` (`69983c6c5ecb4bde`, fresh3 `z=-1.25s`, `gm=0`), `w23_clat` (`4d8ce14fbb7fd0c0`, fresh3 `z=-1.31s`, `gm=0`), `Design N7-4X` (`sb >= 6`, `27.5*nc+1.15*nb`).

## 5. Locks, Ledger Rows, RAM & Manifest
- **Digests:** `rb_ub=b43491507eb8f445` (`A9=0`); `dn()` `W5170_RB_UB=8fc5c9f48ef4ee9f5db956807f4b219e037268b7d2437e0e7d893b9f7b1bede3`; `boot_dp.b85=8cca9ae063529eb6`; `w29_slab=69983c6c5ecb4bde`; `w23_clat=4d8ce14fbb7fd0c0`.
- **Rows (`exp_run=71.735947239`):** collection=71.589449967 chi_setup=35.712287621 la=65.314325969 gen=59.962426616 lists=65.559573974 two_logs=67.717926799 canon=50.572656004 sm=58.800983654 misc=62.007654930 fb=60.836661289 split=64.457188286 gtree=61.415411977 log_reconstruct=46.665274368 cert=50.000001000 verify=11.000001000 wrapper=53.712288000 output=11.761902224
- **RAM (`log2 B`):** `score_node=63.9925`, `list=63.9189`, `emit=63.5493`, `f_node=63.2707`, `crt14_node=62.8074`, `split=60.8661`, `la_1own=59.2776`, `machine=92.0605<100`.
- **9 `.s` (`18/18` `clang -Werror`):** `kernels_desc.s`(25095B,`8fb2a369a4341ff0`) `kernels_pt.s`(9711B,`97880ad38fc4e7dd`) `kernels_v32.s`(23952B,`0225f9948e363a0e`) `kernels_w11_boot_ecm.s`(52555B,`10b5c0deefd83db2`) `kernels_w11_cof_b15.s`(36894B,`ba59529fe91af1f7`) `kernels_w11_dmr.s`(40335B,`aa34307f1fffd27c`) `kernels_w11_s4.s`(19797B,`58c50ec190dec4de`) `kernels_w23.s`(26174B,`53538e57fb22c60d`) `kernels_w27.s`(29382B,`0ae987abd52f60f8`).

## 6. Provenance
Builds on `97e8c41a-9e9d-4805-b15c-118a2edea32b` (`bn254-pairing-inversion` `v5700-pi`, `70.387252544`) (Oli Freuler / `odinfree`) with threaded direct-ptr `_w43_slab_t8_ls64_asm` (`5.32`, `c_>=3`), legal 8D `S_8` Deep-LLL slab, 8x chord setup (`M5=17.90`), `(x19,x21)` `w5_dl3` (`K3L=20.4718`), `OPT_FD` `w23_clat`, 16x/4x `Design N7-4X` PT16 (`1.15`), `x9` Z6 LA tail (`IH=184`), and `T7` `r64` NTT (`2.452/2.759`).
