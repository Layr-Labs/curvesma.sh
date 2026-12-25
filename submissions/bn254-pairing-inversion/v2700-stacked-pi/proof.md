# BN254 `bn254-pairing-inversion` v2700-stacked Proof & Ledger

- **Problem & Curve:** BN254 (`p=36u^4+36u^3+24u^2+6u+1`, `r=36u^4+36u^3+18u^2+6u+1`, `u=4965661367192848881`, `k=12`, `log2(p^12)=3048`). Invert `e(P,Q)=z` for `Q in G_2` via full two-log descent (`two_logs=68.492975`, zero one-log shortcut) and `output=11.761902` (`verify<=2^11.000001 u`).
- **Tower:** `(6,2)` `MONIC_M1` Special-exTNFS, `h(t)=t^6-2t^5+t^4+2t^3-4t+3`, `disc=-184832`, `C_6` automorphism, `CZ(-gamma)` intact, `sup_nf<448 b`, `sup_ng<=512 b`.
- **Cost Model & ISA:** Scalar ARMv8.7-A+LS64+LSE (`C=20,000` insns/u; `0` SIMD/FP/SVE/`x18`/`ADRP`/libc, strict C6.2.155 non-overlap). `ld64b`/`st64b` are standard ARMv8.7-A `FEAT_LS64` 64-byte scalar register transfers. Sensitivities (`1-Ir` exploratory-v1): `no_ls64_scalar=71.492242 u` (`+140.2 mbit`), `no_lse_scalar=72.040346 u` (`+688.3 mbit`).
- **Claim (`FIX-U`):** `71.352008069 u` (`"71352008069"/"1000000000"`), exact `71.352008068 u`, `exp_run=72.710459154 u`, `gate_K=7194244577235879602`, `p_run>=0.999998`, `p_succ>0.39`.
- **Deltas:** `-5.105 mbit` vs `v2600` (`71.357112940`); `-33.559 mbit` vs `35c90e21`/`47ab57fb` (`71.385567412`); `-45.064 mbit` vs `raullenchai` (`71.397071906`); `-54.619 mbit` vs `v2200b` (`71.406626937`).

## 1. Operating Point & Disclosures
- **OP (`W24_UBOWL_6625_W137`):** `(lf,lg)=(66.0,66.25)`, `exc=0.00573`, `W=13.7`, `A3=39.0`, `p_lat=41.5`, `J1=4.13`, `NC27=1.25e-8`, `C4=13.8`, `margin=0.0014`. Peeling: `h=0.999115`, `exc_crit=0.005715<0.00573`, `stalls=False`.
- **Filtering calibration:** Real 180-run `m184_z6_66.00_66.25_e0.00573_W137_25..33` H3 ladder (9 cuts x 20 runs in `c6_data.b85`), NOT synthetic Zipf. All 28 runs satisfy 4-cap monotonicity.
- **Smoothness margin (`ePrint 2026/2831`):** Uses real `32M` `C_6` `pool_quad` (`12,489` bins, `Ba=84.607476`) and exact norm bounds (`fd_bounds.py`); `4%`/`8%` scalar-alpha yield-penalty disclosure tracked explicitly (`0.0589`/`0.1203 b` sensitivity).
- **Zero-abort boot:** `boot_dp.py` replays `4,096` live lattices (`p_node_abort=0`, `p_repeat_loss<1e-10`, `desc_cap_log2=112`).

## 2. Stacked Kernels (`kernels_w23.s` + `kernels_w27.s`, all `SB.Em`-verified)
1. **`W27_L1_256x256` (`-1.381 mbit`):** `256x256` JointVor mask (`L1=0.6697`, `21.317 GiB` billed in `score_node`, `6,000` live pairs, `0` FN).
2. **`W26-A1` (`-1.605 mbit`, `-5.67` `no_ls64`):** `w26_scanzero_12x_ls64_asm` (`0.1849`) & `w26_scanzero_postidx_nols64_asm` (`0.2675`) + SWAR hit extract (`1024->224`/`304`).
3. **`W26-B1` (`-0.875 mbit`):** 5x `w26_b15_unfold_*_dir_asm` (`z12=2.1988<=2.435`, `z3=2.0352<=2.263`).
4. **`W25-K1-SNAP2P` (`-0.075 mbit`):** `w25_b15_snap_2par_ls64_asm` (`2.1328<=2.1329`, `no_ls64=3.7079`).
5. **`W25_Q14_P51` (`-0.101 mbit`, `-0.183 EiB` `f_node`):** `w25_crt14_p51_priv50_u384_ls64_asm` (`454*1.05=476.70`/`590.10`) + `w25_pack14_p51_priv47_u384_ls64_asm` (`16.95`/`20.10`) over `Q14=a*3*2^51+1` (`16.36e15` rows).
6. **`W26-B1-APP-C3` (`-1.046 mbit`):** `_w26_b15_apply_c3_fused_ls64_asm` (`1.873<=1.874`, `no_ls64=2.005`).
7. **W23/W24/W25-CLAT:** COF gap/MR3/MR4 (`<=14`/`25000`/`56357`), `D5` strip-69 (`1290`), `W25-DL3` (`23.4819`), `LUT15` (`18.9945`), `36` PolX stubs, live `1,040`-lattice `W25_CLAT` (zero blob): `415=4.33729<=4.3375`, `410=4.32371<=4.3240`, `39=4.27327<=4.2735`, `no_ls64=4.85252`, `no_lse=7.24823`.
8. **`W22_DEAD_A_JV`:** Honest 10k-pair default cap (`0.0145`, `0.0010`, `0` FN).

## 3. Ledger (`log2 u`) & Flat-64 RAM
Per-cell: `4.746911` (`lat_b2=3.080746`, `rep_lo=0.961615`, `cof=0.436288`, `scan_zero=0.195845`, `lat_lll=0.072418`).
`collection`:72.580758 | `lists`:67.236539 | `two_logs`:68.492975 | `la`:65.439407 | `split`:63.740550 | `misc`:61.944373 | `fb`:61.018962 | `sm`:60.258001 | `gen`:60.111053 | `gtree`:60.000201 | `wrapper`:53.712288 | `cert`:50.000001 | `canon`:49.878288 | `log_reconstruct`:45.970289 | `chi_setup`:35.712288 | `output`:11.761902 | `verify`:11.000001.
RAM: `emit=63.5493`, `list=63.9189`, `f_node=63.3942`, `score=54.5837`, `total=98.0335<100`. Dual-target `clang -Werror` `18/18` clean.

## 4. Adaptive Descent & Filtering Summary
Real 180-run `m184_z6_66.00_66.25_e0.00573_W137_25..33` H3 ladder (9 cuts x 20 runs), `32M` `C_6` `pool_quad` (`12,489` bins, `Ba=84.607476`), `W23_POOL_MARGIN=0.0014`, `peel: h=0.999115, exc_crit=0.005715 < 0.00573, stalls=False`.
`boot_dp.py` replays `4,096` live lattices (`p_node_abort=0`, `p_repeat_loss<1e-10`, `desc_cap_log2=112`).
