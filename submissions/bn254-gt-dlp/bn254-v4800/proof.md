# BN254 `bn254-gt-dlp` bn254-v4800 Proof

## 1. Curve, Cost Model & FIX-U
- **BN254:** `p=36u^4+36u^3+24u^2+6u+1`, `r=36u^4+36u^3+18u^2+6u+1`, `u=4965661367192848881`, `k=12`, `log2(p^12)=3043.160`.
- **Target (`bn254-gt-dlp`):** Given `g_T,z in G_T` of prime order `r`, compute `k` with `g_T^k=z` (`verify<=11.000001`).
- **`(6,2)` exTNFS:** `h_0(t)=t^6-2t^5+t^4+2t^3-4t+3` (`disc=-184832`, Dedekind max order, `w_K=2`, `|Aut(K)|=3`). Folding `/6` uses ONLY verified `Aut(K) x {-I} = C_3 x {-I}` (NOT `S_3`). `deg(f)=48` (`sup_nf<448b`), `deg(g)=12` (`sup_ng<=512b`).
- **Flat-64:** Scalar ARMv8.7-A+`ls64`+`lse`, `C=20000` insns/`u`, 0 SIMD/FP/x18/ADRP/libc, `<2^64 B/node`, `<2^100 B` total, `advice=0`, preprocessing in `exp_run`, 0 `os.fork()`.
- **FIX-U:** `p_target=0.39`, `p_run>=0.999998`, `gate_K=7194244577235879602`. Declared `70.591384965` (`70591384965/1000000000 = 14118276993/200000000`, `gcd=1`, exact `70.591384963`, `exp_run=71.949836050`, exact `71.949836049`).
- **Sensitivities:** `plain_dickman_rho=70.678314`, `cz_minus_gamma=70.814625`, `conservative_lat_b2_plus10=71.849032`, `conservative_srt_030_cap=70.600633`, `flat_shared_arena_ref=70.671639`, `de_bruijn_tighter_cap=70.585300`, `fb_corr_2x=70.594750`, `no_ls64_scalar=70.727840`, `no_lse_scalar=71.230946`.
- **Ablations:** `W29_ELL4D_off=70.633997396`, `W29_PKT7D_off=70.606229133`, `W29_JB96_off=70.597751505`, `W29_BOOT_TAU_off=70.592515192`, `W29_SLACK87_off=70.591628438`, `ALL_W29_OFF=70.659784373`, `W27_SLAB8D_off=70.646763490`, `W27_S4_CY_GBATCH_off=70.605982368`, `ALL_W21_OFF=71.220806146`.

## 2. Smoothness (Layer 1) & Calibrated H3 (`h3_filtsim116`, `AW=0.80`)
- **Op point `(lf=67.50,lg=67.75,exc=0.00345,slack=85.0)`:** Kept strictly inside verified `w23_clat` `[39.0,67.75]` domain (avoids extrapolating `v20_lat_b2.dA` past `67.75` for `lg=68.00`). `pt_pop.ML` keeps `C*F<1e2`, `F_hi=B` (`dp=0.01`), `exc_crit=0.003352<0.00345` (`+0.000098` margin), `stalls=False`, `h=0.999862`, live `X/HN=1.0556>1.0`.
- **H3 calibration (`AW=0.80` default unmodified `h3_filtsim116`):** `filtsim_raw` packs all `116/116` raw rows of `cal_6750_6775_0.00345_aw80.json` (SHA-256 `93036be56b6338a7c26cb7a302b45ead556bcaae059c94a2e0235c04d3569f60`) across `U=2^25..35` (`24/12/8/12/8/6/4/12/6/6/18`), `0` errors/lost cols/backsub errors, zero cherry-picking. `c6_adaptive.JQ` ok verbatim at `W21_NC27=1.5e-9`: `beta=1.558`, `fit_err=0.0833`, `Ms_u35=1.2547e-9`, `cap/Ms_u35=1.1955`, `max_ratio=0.8882`, `tr_max=0.8055`, `u35_nc=[38,47]`, `zero_loss_filtsim_ok=True`, `all4_monotone_20_27=True`. Layer-2 assumption: `11`-octave `U=2^35->2^46` `O(1/U)` extrapolation (no late clique collapse).
- **Layer 1 (`fd_bounds.py::thm_a1_lb`):** `CDQ18K(20M,B=2,G4)` (`M=18000, P0=P1=20M, Bb=2, nb=4` geom, `um=(6.05,7.25)`), zero-list `_siv()`, `id()`-safe `Q(fl=1)`, Higham `gd`, post-shave `*(1-1e-12)`, **Buthe (2018) Thm 2** `[1423,10^19]`, **Dusart (2018) Thm 4.2**: `log2_V=83.747816`, `Ra=298.86`, `v20_lat_b2.I4=83.69<=log2_V-0.05=83.697816`. `JB1024`: exact integer-numerator `r=10, mc=24, gs=1024`, `15,881` classes (`h=1`).
- **Layer-2:** Norm shifts `AR=Mi+ex_f_bits=-0.995+8.033578=+7.038578b`, `EM=Mg+ex_g_bits=-0.946+5.410693=+4.464693b` (`j=48*d, t=12*d`). BW Krylov rank + 5 full-rank SM. Descent: IID DP (`boot_dp.b85` SHA `8cca9ae063529eb6cb8ba9209066fdea89a5b06f76e753e1b4cf700370f654aa`, `4096` lattices, `tau1=1290.0`, `90` subbins, `p_abort=0`, `p_loss<1e-10`).

## 3. Architecture, Rebuilt `w23_clat` & Kernels
- **`W29-ELL4D+W42-NPK1+v4300_k3_s4` (`[40.5,47.5]`):** `sum_d3=476389072`, `ell_pts=59191`, `W29_RA_SLAB=303>Ra=298.86`, `score_node=63.6036`, `w29_slab` (`77d190d62d2fe537`, `sp={2,5,12,25,96}`: `14/35/84/175/672` rows, `gm=0`; `672` rows at `sp=96`).
- **`W30` (`[47.5,67.75]`):** `PT16-v3`, `PKT7D-V2` `216` stubs, `DQ+P6-3x3-ADAPT`, rebuilt `4,160`-lattice `w23_clat` at `aI=83.69` (`e24bed6996b476a0`, `gm=0, drain_fn=0, spot_ok=True`, `415=4.27327<=4.2852`, `445=4.37861<=4.3907`, `475=4.54863<=4.5604`).
- **`L1..L6`, `i=8` Split, `W20_CA+CB` & `K_DH`:** `14/14` true `3*2^51+1` primes (`di[13]=187*3*2^51+1`); safe NTT `u=2.78125`; unsigned `priv53` `CRT14` (`crt14_node=63.8202`); `i=8` split adds `+16*R*3` (`ram_log2=62.8645<64.0`); `desc_w2` `W20_CA/CB` (`c6573c99...`, `I5=(185,706/8,13)`, `tau1=1290.0`) keeps `if 26<=bi_<=60 else s` guard; `seg_desc_sieve_hit8` (`26` ops/8, `_aj=4.6925`, `128 KiB` slab, `log2(p_ovf)=-512.12`). Dead `_w20d` delta removed from `c6_witnesses.b85`.

## 4. Ledger (16 Rows) & Flat-64 RAM (`log2 B`)
Per-cell `5.077130` (`lat_b2=3.060537, rep_lo=0.912510, cof=0.700773, scan_zero=0.193743, lat_lll=0.209568`).
collection=71.804116586 chi_setup=35.712287621 la=65.544735363 gen=59.963096455 lists=66.137595704 two_logs=67.777230709 canon=50.610792912 sm=60.991121999 misc=62.027750046 fb=62.486661289 split=64.813287347 gtree=61.500725207 log_reconstruct=46.703409619 cert=50.000001000 verify=11.000001000 wrapper=53.712288000
RAM: `score_node=63.6036 crt14_node=63.8202 list=63.9189 emit=63.5493 f_node=63.1436 bcoord=51.4507 split=62.8645 total=92.0661<100`. `ablation/shipped_all_on`: `shipped_equals_declared=True`.
