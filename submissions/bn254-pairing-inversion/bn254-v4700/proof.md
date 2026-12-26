# BN254 `bn254-pairing-inversion` bn254-v4700 Proof

## 1. Curve, Cost Model & FIX-U
- **BN254:** `p=36u^4+36u^3+24u^2+6u+1`, `r=36u^4+36u^3+18u^2+6u+1`, `u=4965661367192848881`, `k=12`, `log2(p^12)=3043.160`.
- **Target (`bn254-pairing-inversion`):** Given `P_0,Q_0,z`, invert `e(P,Q)=z` (`output=11.761902224`, `verify<=11.000001`; `GT==PI`).**
- **`(6,2)` exTNFS:** `h_0(t)=t^6-2t^5+t^4+2t^3-4t+3` (`disc=-184832`, Dedekind max order, `w_K=2`, `|Aut(K)|=3`). Folding `/6` uses ONLY verified `Aut(K) x {-I} = C_3 x {-I}` (NOT `S_3`). `deg(f)=48` (`sup_nf<448b`), `deg(g)=12` (`sup_ng<=512b`).
- **Flat-64:** Scalar ARMv8.7-A+`ls64`+`lse`, `C=20000` insns/`u`, 0 SIMD/FP/x18/ADRP/libc, `<2^64 B/node`, `<2^100 B` total, `advice=0`, preprocessing in `exp_run`, 0 `os.fork()`.
- **FIX-U:** `p_target=0.39`, `p_run>=0.999998`, `gate_K=7194244577235879602`. Declared `70.712377831` (`70712377831/1000000000`, `gcd=1`, exact `70.712377829`, `exp_run=72.070828916`, exact `72.070828915`).
- **Sensitivities:** `plain_dickman_rho=70.800567`, `cz_minus_gamma=70.938890`, `conservative_lat_b2_plus10=71.984572`, `conservative_srt_030_cap=70.721662`, `flat_shared_arena_ref=70.793991`, `de_bruijn_tighter_cap=70.709026`, `fb_corr_2x=70.715471`, `no_ls64_scalar=70.850325`, `no_lse_scalar=71.360867`.
- **Ablations:** `W29_ELL4D_off=70.755971026`, `W29_PKT7D_off=70.728094383`, `W29_JB96_off=70.718367585`, `W29_BOOT_TAU_off=70.713417029`, `W29_SLACK87_off=70.712665115`, `ALL_W29_OFF=70.782413351`, `W27_SLAB8D_off=70.768529908`, `W27_S4_CY_GBATCH_off=70.725805433`, `ALL_W21_OFF=71.220806146`.

## 2. Smoothness (Layer 1) & Layer-2 Heuristics
- **Op point `(lf=67.50,lg=67.75,exc=0.00370,slack=85.0)`:** `pt_pop.ML` keeps `C*F<1e2`, `F_hi=B` (`dp=0.01`), `exc_crit=0.003387<0.00370`, `stalls=False`, `h=0.999856`, live `X/HN=1.1820>1.0`. `filtsim_raw` holds `116/116` `m184_z6_67.50_67.75_e0.00370` rows across `U=2^25..35` (`24/12/8/12/8/6/4/12/6/6/18`, incl. `u=25` `seed=21` outlier `Ms=2.980e-7, r3=13.149, r4=0.7633` retained inside all averages). `c6_adaptive.JQ` ok (`beta=1.363`, `Ms_u35=7.017e-10<=W21_NC27=9.00e-10`, `cap/u35=1.283`, `max_ratio=0.8715`).
- **Layer 1 (`fd_bounds.py::thm_a1_lb`):** `CDQ18K(20M,B=2,G4)` (`M=18000, P0=P1=20M, Bb=2, nb=4` geom, `um=(6.05,7.25)`, legacy unused `B=80` param removed), zero-list `_siv()`, `id()`-safe `Q(fl=1)`, Higham `gd`, post-shave `*(1-1e-12)`, **Buthe (2018) Thm 2** `[1423,10^19]`, **Dusart (2018) Thm 4.2**: `log2_V=83.893723`, `Ra=301.39`, `v20_lat_b2.I4=83.84<=log2_V-0.05=83.843723` (strictly more conservative than `83.85`). `JB1024`: exact integer-numerator `r=10, mc=24, gs=1024`, `15,881` classes (`h=1`).
- **Layer-2:** Norm shifts `AR=Mi+ex_f_bits=-0.995+8.033578=+7.038578b`, `EM=Mg+ex_g_bits=-0.946+5.410693=+4.464693b` (plus `j=48*d, t=12*d`). H3 extrapolated from `U=2^25..35` to `~2^46`. BW Krylov rank + 5 full-rank SM. Descent: IID DP (`boot_dp.b85` SHA `8cca9ae063529eb6cb8ba9209066fdea89a5b06f76e753e1b4cf700370f654aa`, `4096` lattices, `tau1=1290.0`, `90` subbins, `p_abort=0`, `p_loss<1e-10`).

## 3. Architecture & Kernels
- **`W29-ELL4D+W42-NPK1+v4300_k3_s4` (`[40.5,47.5]`):** `sum_d3=476389072`, `ell_pts=59191`, `W29_RA_SLAB=303>Ra=301.39`, `score_node=63.6036`, `w29_slab` (`77d190d62d2fe537`, `sp={2,5,12,25,96}`: `14/35/84/175/672` rows, `gm=0`; `672` rows at `sp=96`).
- **`W30` (`[47.5,67.75]`):** `PT16-v3`, `PKT7D-V2` `216` stubs, `DQ+P6-3x3-ADAPT`, `4,160`-lat `w23_clat` (`6939b01fb56f2276`).
- **`L1..L6`, `i=8` Split, `W20_CA+CB` & `K_DH`:** `14/14` true `3*2^51+1` primes (`di[13]=187*3*2^51+1`); safe NTT `u=2.78125`; unsigned `priv53` `CRT14` (`crt14_node=63.8202`); `i=8` split adds `+16*R*3` (`ram_log2=62.8645<64.0`); `desc_w2` `W20_CA/CB` (`c6573c99...`, `I5=(185,706/8,13)`, `tau1=1290.0`) keeps `if 26<=bi_<=60 else s` guard; `seg_desc_sieve_hit8` (`26` ops/8, `_aj=4.6925`, `128 KiB` slab, `log2(p_ovf)=-512.12`).

## 4. Ledger (17 Rows) & Flat-64 RAM (`log2 B`)
Per-cell `5.050687` (`lat_b2=3.060537, rep_lo=0.910220, cof=0.696563, scan_zero=0.193737, lat_lll=0.189631`).
collection=71.942490392 chi_setup=35.712287621 la=64.830586181 gen=59.272817602 lists=66.195540948 two_logs=67.777124716 canon=50.711712385 sm=61.092050932 misc=62.122299217 fb=62.486661289 split=64.884456101 gtree=61.500725207 log_reconstruct=46.804338552 cert=50.000001000 verify=11.000001000 wrapper=53.712288000 output=11.761902224
RAM: `score_node=63.6036 crt14_node=63.8202 list=63.9189 emit=63.5493 f_node=63.1436 bcoord=51.4507 split=62.8645 total=92.0661<100`. `ablation/shipped_all_on`: `shipped_equals_declared=True`.
