# BN254 Wave 10 R2 Proof (`bn254-v5201`, `bn254-pairing-inversion`)

## 1. Headline Claim (FIX-U, `ROUND_CEILING`, `gcd=1`)
- Candidate: `bn254-v5201` (`bn254-pairing-inversion`, `CDQ18K(20M,B=2,G4)`)
- Declared `claim`: `70.478066449` (`numerator=70478066449`, `denominator=1000000000`, `gcd=1`)
- Declared `exp_run`: `71.836517534` (outward `ceil_9` sum of `2^row`)
- Declared `success`: `0.999998` (`gate_K=7194244577235879602`)
- Exact delta vs `bn254-v5100` (`70.481359061`): `-3.293 mbit`
- Exact delta vs `bn254-v5000` (`70.488741097`): `-10.675 mbit`
- Parameters: `lf=67.5`, `lg=67.75`, `exc=0.00336`, `W21_NC27=1.5e-9`, `slack=85.0`, `p_mid=35.0`, `p_lat=35.0`, `C*F<1e2`, `187*3*2^51+1`, `Buthe`, `C_3 x {-I}`, `1290.0`, `thm_a1_lb`, `plain_dickman`, `cz_minus_gamma`.

## 2. Exact Per-Row Ledger (`log2 Ir`, outward `ceil_9`)
- `collection=71.681861803`
- `chi_setup=35.712287621`
- `la=65.543890791`
- `gen=59.963096455`
- `lists=66.011417052`
- `two_logs=67.767280853`
- `canon=50.572661383`
- `sm=60.952986858`
- `misc=61.992186599`
- `fb=62.486661289`
- `split=64.779106107`
- `gtree=61.471848524`
- `log_reconstruct=46.665274479`
- `cert=50.000001000`
- `verify=11.000001000`
- `wrapper=53.712288000`
- `output=11.761902224`

## 3. Per-Cell Collection Breakdown (`Ir/cell`)
- `total=4.846542`
- `lat_b2=2.950884`
- `lat_lll=0.126164`
- `rep_lo=0.892721`
- `cof=0.683030`
- `scan_zero=0.193743`
- `occ_sb=0.000000`
- `hi_ap=0.000000`

## 4. Wave 10 R2 Repairs (`bn254-v5201` vs `bn254-v5200`)
- **Decoupled full-uncached `DeepLLL(0.99)` billing (F1):** `W30_D99_HI=51.50`, `W30_D99_IR=70000000` Ir/q (strictly above `66.22M Ir/q` uncached 16-mode worst case; zero `M.KZ` coupling). `W30 [51.50, 58.2)` billed at `11*M.KZ`, `[58.2, Y]` at `0.4578*M.KZ`. Bins `11..25` (`lo >= 51.34`) remain strictly `dp=0` (bit-identical to `bn254-v5100`). `W29` `Gc`/`FL` prep raised to decoupled `70e6` Ir (`Gc=43019672960`, `FL=53757091200`, `FO=275951648768`, `HM=(4,5,5,5,8)`).
- **Overflow-safe `Vn`/`Vg` rounding & unbiased 64-prime `M.KZ` (F2/F3):** Restored unsigned-magnitude `Vn`/`Vg` rounding in `.L_18` and `.L_3g` inside `w47_hnf_lll12_ls64_asm` (`kernels_w11_cof_b15.s`), eliminating the `0.027%` `x5` signed-overflow margin. Live 64-prime unbiased audit (`[40, 67.75]`): `63/64` clean (`mb_clean=246,976.3`, `1.05*mb_clean=259,325.2`), `1/64` (`1.56%`) rare 68-bit `p[18]`-class failure (`ir0=3,549,225` + exact `DESC._d` fallback `1,472,667.2`), `1.05*mb_all=337,663.6 <= KZ=338000` Ir, `1.05*mdq/0.4578=241,275.0 <= KZ`.
- **Multi-seed widened `W29-ELL4D` caps (F4):** `_Z9_L=2.3130`, `_Z9_N=2.7000`, `_Z9_V=4.2850` (passing shipped + 4 unseen `_ss4` seeds including `987654321`, `2026122605`, `112233445`, `777888999`). `W30` caps: `_Z9_HL=4.4340`, `_Z9_HN=5.0390`, `_Z9_HV=7.3052`, `W27_CLAT_HI=4.1725`, `W25_CLAT_415=4.0651`, `W25_CLAT_410=4.0581`, `W25_CLAT_39=4.0308` (passing seeds 3, 4, and 5).
- **Verifier closure (F5):** `rows_ok` enforces exact row-set equality (`set(declared['rows']) == set(computed['rows'])`); `_w47_lll_em` and `_w47_lll64` hook `W47_33` entry/exit to assert strict `x29` and `sp` invariance.
- **Witnesses & hashes:** `w29_slab` `sha16=ae4b42df77a9a2ac`, `w23_clat` `sha16=d9260801b9f985c7`, `boot_dp.b85` `sha16=8cca9ae063529eb6`, `sum_d3=476389072`.
- **Explicit exclusion:** linked-7 on `B1`/`B1.5`/`C3` is strictly excluded.

## 5. Flat-64 RAM Summary (`log2 B`)
- `Ra=297.91`, `Rb_GA=395.68`
- `score_node=63.9785` (`< 64.0`)
- `list=63.9189` (`< 64.0`)
- `emit=63.5493` (`< 64.0`)
- `f_node=63.2707` (`< 64.0`)
- `crt14_node=62.8074` (`< 64.0`)
- `la_1own=59.2777` (`< 64.0`)
- `b2_1p=54.2714` (`< 64.0`)
- `bcoord_node=51.4507` (`< 64.0`)
- `b2_build_1p=50.6372` (`< 64.0`)
- `machine_total=92.0529` (`< 100.0`)

Summary: `bn254-v5201` (`70.478066449`, `exp_run=71.836517534`, `Ra=297.91`), `sum_d3=476389072`.
