# BN254 `bn254-pairing-inversion` v3500-s3 Proof

## 1. Curve, Tower, Cost Model & FIX-U
- **BN254:** `p=36u^4+36u^3+24u^2+6u+1`, `r=36u^4+36u^3+18u^2+6u+1`, `u=4965661367192848881`, `k=12`, `log2(p^12)=3048`.
- **Target:** Given `z in G_T` of prime order `r` and public `Q_0 in G_2` (`g_T=e(P_0,Q_0)!=1`), `e([k]P_0,Q_0)=g_T^k=z` for `k=log_{g_T}(z) mod r`; `P=[k]P_0 in G_1` + optimal-Ate Miller loop + final-exp check `e(P,Q_0)==z` is billed in 17th row `output=log2(69456896/20000)<=11.761902224` (`verify<=11.000001`).
- **`(6,2) MONIC_M1` exTNFS:** `h(t)=t^6-2t^5+t^4+2t^3-4t+3` (`disc=-184832`, Dedekind max order, `w_K=2`, `Gal=S_3=D_3` fixing `Q(sqrt(-2))` via `j^3=id`, NOT `C_6`; folding uses only verified order-3 `j` + sign `x6`). `deg(f)=48` (`sup_nf<448b`), `deg(g)=12` (`sup_ng<=512b`).
- **Machine & Flat-64:** Scalar ARMv8.7-A+`ls64`+`lse`, `C=20000` insns/`u`, `0` SIMD/FP/x18/ADRP/libc, `<2^64 B/node`, `<2^100 B` total, `advice=0`.
- **FIX-U Claim:** `71.024817159 u` (`71024817159`/`1000000000`, exact `71.024817157`, `ceil9` over 17 rows -> `exp_run=72.383268244`). `gate_K=7194244577235879602`, `p_gate=0.39000078`, `p_run>=0.999998`, `p_succ>0.39`. Preprocessing `72.383268244` included.
- **Sensitivities:** `cz_minus_gamma=71.263651`, `plain_dickman_rho=71.115310`, `no_ls64_scalar=71.156966`, `no_lse_scalar=71.709356`.
- **Ablations:** `W29_PKT7D_off=71.037936159 (+13.119mb)`, `W29_JB96_off=71.029644992 (+4.828mb)`, `W29_SLAB16_off=71.027232908 (+2.416mb)`, `W29_BOOT_TAU_off=71.025369282 (+0.552mb)`, `W29_TA1_13K_off=71.025323590 (+0.506mb)`, `W29_SLACK87_off=71.024950018 (+0.133mb)`, `ALL_W29_OFF=71.046364595 (+21.547mb)`, `W28_B2_off=71.053635868`, `W27_SLAB8D_off=71.046840334`, `W27_S4_CY_GBATCH_off=71.033788976`.

## 2. Smoothness (Layer 1 Unconditional `thm_a1_lb` + Layer 2 NFS Heuristic)
- **Layer 1 (`fd_bounds.py::thm_a1_lb`, `W29_TA1_13K_ON`):** Certified f64 `sumprod` lower bound on `Psi_Z(y^u,y)/y^u` at `(P0=10.8M,M=12000,nb=8,um=(6.05,7.25))` with Higham `gd=max(1e-11,(i+16)*2^-51)`, `k4=aq*(1-8*2^-51)`, `*(1-1e-12)`, **Buthe (2018) Thm 2** + **Dusart (2018) Thm 4.2** (`log2_V=84.336455,Ra=309.20,aI=84.24<=log2_V-0.05`, max `u<=6.00/7.20`, `0` OOB). `JB` (`W29_JB96_ON`): exact `Fraction` `(r=7,mc=14,e7=4,e19=5,ci=1.5e-6,cp=1.5e-7,gs=96)`, `floor(v*96)/96` (`h==1,trunc<=ex`).
- **Layer 2 (NFS Heuristic):** Applies Layer-1 `Psi_Z` to Murphy-alpha-adjusted norms (`deg 48/12`; Grenie-Molteni 2019 background only).

## 3. Wave-29 Upgrades
- **`W29-PKT7D` (`kernels_w27.s,pt_pop.py,v20_lat_b2.py`, `-13.119mb`):** Exact `(a_0,a_2..a_5)` coalescing on `7D/8D` (`lk in {1,2}`, `mu in {64,256,1024}`) via pure Z-linear 5D mixed-radix `8*(W/487)=2^46.18B<<2^55.11B` inside `emit=63.5493` (0 extra RAM, 0 strip shift). `168` `W22_DL3_FAST`-ABI 64B-packet stubs (`w9_polx_7d_get_stub_ptr`, `w9_{p,n}_{c6..c11}{d,e}_{ls64,nols64,v80}`) 100% `SB.Em`-verified + E2E `w22_dl3_fast_8k`, billed `1.05x` pre-dead-A (`fn=0`). `K=3` GS warm LLL (`<=7` calls) billed `+11*KZ` on `[44.5,58.2]` and `+0.55*KZ` on `[58.2,66.25]` (`224,327<=0.55*KZ` live `K._d` in `DR()`). `4,160`-lat `w23_clat` (`6d9abde9478a9b5d`): `clat_445_6625_u3=4.26050<=4.2609` (`4.71904/7.08963`), `415/410/39=4.18852/4.17814/4.13861`.
- **`W29-SLAB16` (`W27_RA_SLAB=310>309.20`, `-2.416mb`):** `16` `8D-o4` + `6` `w9_*` bases on `[40.5,44.5]` (`Gc/FL=+22*5e5`), `1,040`-lat `w27_slab8d` (`368e95f42d1902f8`, `pct_8d=92.8%,gm=0`): `u3=2.98650<=2.9869` (`3.42314/5.03154`). Inherited `8D-o4` shells model 1D `a_0//W_s` strips (`score_node=63.9932<64`), while `w9_*` uses exact 5D Z-linear addressing.
- **`W29-BOOT-TAU` (`tau1=1295.5`), `W29-SLACK87`, `W21-Direct-Stub`, `W28-B2`, `W27_S4_CY_GBATCH`, `P51 CRT14/Pack14`, `W26-CRT`, 0 `os.fork()`.**

## 4. Filtering, LA, Descent & Heuristics
`(lf,lg)=(66.0,66.25),exc=0.00570>0.005688,AR=128,W=18.5,slack=87.0,stalls=False`; 174-run `U=2^25..35` H3 (`M_nc=6.74e-10<=7.80e-10`, heuristic `O(1/U)` to `~2^46`); `S_3`-folded BW over `F_r` (`la=61.932019,mem=59.2738<64`, Krylov rank heuristic); 4096-lat `boot_dp` (`p_abort=0,p_loss<1e-10`, H5/Boole-Wald IID DP heuristic).

## 5. Ledger (17 Rows, `log2 u`) & Flat-64 RAM
Per-cell `4.629368` (`lat_b2=3.002044,rep_lo=0.899807,cof=0.437017,sz=0.194760,lll=0.095740`). Rows: collection=72.259557590 chi_setup=35.712287621 la=61.932018945 gen=55.795462948 lists=66.485709124 two_logs=68.345127396 canon=49.868774975 sm=60.248586048 misc=61.772040511 fb=61.018961780 split=63.671603789 gtree=59.931720687 log_reconstruct=45.960873668 cert=50.000001000 verify=11.000001000 wrapper=53.712288000 output=11.761902224
`exp_run=72.383268244,claim=71.024817159,gate_K=7194244577235879602,success=0.999998`.
RAM: `score_node=63.9932,list=63.9189,emit=63.5493,f_node=63.3942,bcoord=51.4507,total=95.6963<100.0`.
