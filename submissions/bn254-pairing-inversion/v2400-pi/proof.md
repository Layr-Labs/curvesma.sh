# BN254 `bn254-pairing-inversion` v2400 Proof & Ledger
- Curve: `MONIC_M1`, `h(t)=t^6-2t^5+t^4+2t^3-4t+3`, `disc=-184832`
- Claim (`FIX-U`): `71.385567412` (`71385567412/1000000000`), `exact=71.385567410`, reserve `1.52 nbit`, `exp_run=72.744018497`, `gate_K=7194244577235879602`, `p_succ>0.39` (`success=0.999998`)
- Deltas: `-21.060 mbit` vs `v2200b` (`71.406626937`), `-30.096 mbit` vs rival (`71.415663098`), `-33.448 mbit` vs `v2100` (`71.419015256`), `-113.878 mbit` vs `v2000r3` (`71.499445255`); `no_ls64=71.499597`, `no_lse=72.064018`

## 1. OP & 180-Run Vast.ai `W=13.7` H3 Ladder (`W24_UBOWL_6625_W137_ON`, `-12.306 mbit`)
`W24_OP`: `(66.00,66.25)`, `exc=0.00573`, `W=13.7`, `A3=39.0`, `p_lat=41.5`, `log2_V==Ba=84.627078932`, `NC27=1.25e-8`, `C4=13.8`, `CZ(-gamma)` intact. 180-run `4x RTX 5090` H3 ladder (`m184_z6_66.00_66.25_e0.00573_W137_25..33`, SHA256 `8eedd935f09830f1`): `ok=True`, `mono=True`, `4caps=True`, `beta=1.653>1.4`, `fit_err=0.0533<0.15`, `pred_nsw=8.0337e-8<8.25e-8`, `tab_r=0.79832<0.80`, `k5=8.9286<9.2`, `W_top=13.717<13.8`, `1.15*M33=1.2417e-8<=1.25e-8`, `u_26=3>=3`, `u_top=86>=35`, `exc_crit=0.005719<0.00573`, `LA mem=59.2785<59.4541`. Live 260-lat `[41.5,66.25]` `W24_CLAT` (`grand_miss=0`, `live_drain_fn=0`): `u3=4.37612<=4.3770` (`no_ls64 4.89403`, `no_lse 7.29472`).

## 2. Wave-24 Cofactoring & CRT Levers
1. `W24_COF_GAP_MR_ON` (`-6.642 mbit`): 256b `Be` dead-gap (`g3=184.0` exact asm cutoff) + 1-base-2 Mont-MR (`_w24_cof_gap_filter_v2200_asm`, `_w24_mont_*_asm`, 0 LS64/LSE). Cuts `83.49%` of `Be` (`148.05` `L=51` batches left); exact `w24_be_part(nf)` live. `Em` (`pc=0..ret` +5%): gap `12.60<=13.0`, 132b MR `39986.1<=40000` (`2^132-1`), 198b MR `56268.5<=56300` (`2^198-1/17/25`), `0 FN/0 FP`.
2. `W24_CRT_PRIV_ON` (`-2.352 mbit`): `_w24_crt6_vart_priv2x30_ls64_asm` (`T=128..176`, `202.49<=203.0`, `no_ls64` `231.0`) + aligned `_w24_crt7@192` (`205.60<=206.0`/`252.85<=253.0`), `_w24_crt9@256` (`319.07<=320.0`/`378.92<=379.0`), `_w24_crt10@256` (`374.75<=375.0`/`440.90<=441.0`), `_w24_crt14@384` (`668.85<=669.0`/`851.55<=852.0`). Strict `T==192` guard intact. Separate `f_node` RAM `6,052,280,011,968 B` (`5.505 TiB` + `3.023 TiB` CRT14 = `8.528 TiB/node`, `63.0623<64`) + cold build `8.634e12 Ir` in `misc`. All 5 W22 levers on.

## 3. Ledger (exact/declared log2)
Per-cell `4.840388` (`lat_b2=3.108696`,`rep_lo=0.983959`,`cof=0.449230`,`scan_zero=0.226362`,`lat_lll=0.072142`).
`collection`:72.614489390/72.614489391|`chi_setup`:35.712287620/35.712287621|`la`:65.439488205|`gen`:60.111052936|`lists`:67.304456869|`two_logs`:68.511468626|`canon`:49.883857974|`sm`:60.263573568|`misc`:61.949965226|`fb`:61.018961780|`split`:63.756464021|`gtree`:59.973790566|`log_reconstruct`:45.975861188|`cert`:50.000001000|`verify`:11.000001000|`wrapper`:53.712288000|`output`:11.761902223/11.761902224

## 4. Ablations, Sensitivities & Storage
Ablations (mbit): `shipped` 71.385567410; `W24_UBOWL` +12.31; `W24_COF_GAP_MR` +6.64; `W24_CRT_PRIV` +2.35; `ALL_W24_OFF` 71.407590668 (+22.02); `W22_DEAD_A` +1.88; `W22_DL3` +5.41; `W22_TIER` +1.98; `W22_CRT14` +2.36; `W22_B1_61P5` +6.81; `ALL_W22_OFF` 71.419015256 (+33.45); `ALL_W21_OFF` 71.499445255 (+113.88).
Sensitivities: `plain_dickman_rho` 71.239417; `de_bruijn_tighter_cap` 71.382289; `fb_corr_2x` 71.386894; `conservative_srt_030_cap` 71.392081; `flat_shared_arena_ref` 71.472338; `no_ls64_scalar` 71.499597; `no_lse_scalar` 72.064018; `conservative_lat_b2_plus10` 72.612884.
RAM: `emitter=63.5493`, `list=63.9189`, `f_node=63.0623` (`8.528 TiB/node`), `score=54.5837`, `bcoord=51.4507`, `total=98.0335<100`. PI keeps `two_logs` verbatim (public-param precomp not free per rules.md). 7 `.s` dual-target `clang -Werror` clean, 0 `x18`/SIMD/FP/GOT/overlap, `0 B` stderr.
