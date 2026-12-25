# BN254 `bn254-pairing-inversion` `v2800-stacked-pi` Proof & Ledger

- **Problem & Curve:** BN254 (`p=36u^4+36u^3+24u^2+6u+1`, `r=36u^4+36u^3+18u^2+6u+1`, `u=4965661367192848881`, `k=12`, `log2(p^12)=3048`). Recover `(P,Q)` with `e(P,Q)=z` (full `two_logs=68.492975312`, `output=11.761902223`, `verify<=2^11.000001 u`).
- **Tower:** `(6,2)` `MONIC_M1` Special-exTNFS, `h(t)=t^6-2t^5+t^4+2t^3-4t+3`, `disc=-184832`, `C_6` automorphism, `CZ(-gamma)` intact, `sup_nf<448 b`, `sup_ng<=512 b`.
- **Cost Model & ISA:** Scalar ARMv8.7-A+LS64+LSE (`C=20,000` insns/u; `0` SIMD/FP/SVE/`x18`/`ADRP`/libc, strict C6.2.155 non-overlap). `ld64b`/`st64b` are standard ARMv8.7-A `FEAT_LS64` 64-byte scalar register transfers. Sensitivities (`1-Ir` exploratory-v1): `no_ls64_scalar=71.485833 u` (`+141.0 mbit`), `no_lse_scalar=72.036373 u` (`+691.6 mbit`), `plain_dickman_rho=71.197467 u` (`-147.3 mbit`).
- **Claim (`FIX-U`):** `71.344807579 u` (`"71344807579"/"1000000000"`), exact `71.344807577 u`, `exp_run=72.703258664 u`, `gate_K=7194244577235879602`, `p_run>=0.999998`, `p_succ>0.39`.
- **Deltas:** `-7.200 mbit` vs `v2700` (`71.352008069`); `-12.305 mbit` vs live `#1` `v2600` (`71.357112940`); `-40.760 mbit` vs `47ab57fb`/`35c90e21` (`71.385567412`); `-52.264 mbit` vs `raullenchai` (`71.397071906`); `-61.819 mbit` vs `v2200b` (`71.406626937`).

## 1. Operating Point, `W26-LA` (`AR=128, W=18.0`) & Disclosed `JQ()` Extensions
- **OP:** `(lf,lg)=(66.0,66.25)`, `exc=0.00573`, `AR=128`, `W=18.0`, `A3=39.0`, `p_lat=41.5`, `J1=4.13`, `NC27=1.103e-9`, `C4=21.4`, `Ag=2.78e-7`, `Gj=9.9`, `Gk=0.83`, `margin=0.0014`, `BW=(384,24)`, `mem_1own=59.2744<64`. Peeling: `h=0.999115`, `exc_crit=0.005715<0.00573`, `stalls=False`.
- **Real Filtering Calibration (`sim27`, dynamic `col_lost_dyn=0`):** 186-run `m184_z6_66.00_66.25_e0.00573_AR128_W180_25..34` H3 ladder in `c6_data.b85` (24 runs for `U=2^25..2^30`, 12 for `2^31..2^33`, 6 for `2^34`), NOT synthetic Zipf. All 186 runs pass `kerr=0`, `col_lost_dyn=0`, exact histogram balance, strict monotonicity of `N_sw/U`, `N_l/U`, and `nc/U`:
  - `N_sw/U` (`2^25..2^34`): `3.129e-7, 2.751e-7, 2.571e-7, 2.480e-7, 2.449e-7, 2.422e-7, 2.412e-7, 2.404e-7, 2.398e-7, 2.394e-7` (excess above `2.390e-7` halves per bit, `O(1/U)` boundary convergence; independent `U=2^35` check confirmed `2.3929e-7`, `kerr=0`, `col_lost_dyn=0`, `nc=30`).
  - `nc/U` (`2^30..2^34`): `3.764e-9, 2.794e-9, 1.940e-9, 1.358e-9, 9.507e-10` (`min_top=15` at `2^34`, `NC27_cap=1.103e-9` has `1.160x` top margin and `3.818x` max-pred margin).
- **Disclosed `c6_adaptive.py::JQ()` extensions vs `v2200b`:** `AR_max: 64->128` (exact planted mod-`1000000009` kernel verified with `0` errors), `U_max: 33->34`, `min_top: 15` (reflecting `10x` smaller `nc/U`), `u26_min: 3->2`, `beta_min: 1.4->1.3` (observed `beta=1.3198`, `max_rel_fit=0.0519<0.15`; `O(1/U)` excess halves each doubling), `D.Kn: 3.3e-7->3.9e-7`, `C4: 13.8->21.4`, `Gj: 9.2->9.9`, `Gk: 0.80->0.83`.
- **Smoothness margin (`ePrint 2026/2831`):** Real `32M` `C_6` `pool_quad` (`12,489` bins, `Ba=84.607476`) + exact norm bounds (`fd_bounds.py`); `4%`/`8%` scalar-alpha yield-penalty disclosure tracked explicitly (`0.0589`/`0.1203 b` sensitivity).
- **Zero-abort boot:** `boot_dp.py` replays `4,096` live lattices (`p_node_abort=0`, `p_repeat_loss<1e-10`, `desc_cap_log2=112`).

## 2. Armored Stacked Kernels (`kernels_w23.s` + `kernels_w27.s`, all `SB.Em`-verified)
1. **`W26-LA` (`-8.470 mbit` vs `v2700` before `64x64` L1 revert):** `AR=128, W=18.0`, `la: 65.439->62.317`, `gen: 60.111->57.801`, `0` new `.s` bytes.
2. **Reverted `W27_L1_256x256` -> Verified `W24_L1_64`:** Verified `64x64` JointVor mask (`W24_L1_64=0.6865`, `W24_MASK64_B=327,155,712 B = 312.0 MiB` billed in `score_node`, `0` FN).
3. **`W26-A1`:** `w26_scanzero_12x_ls64_asm` (`0.1849`) & `w26_scanzero_postidx_nols64_asm` (`0.2675`) + SWAR hit extract (`1024->224`/`304`).
4. **`W26-B1` (`L1W7-F1` honest cap bump):** `5x w26_b15_unfold_*_dir_asm` (`z12=2.1988<=2.4450`, `z3=2.0352<=2.2630`); `W24_B15_SZ12` bumped `2.435->2.445` (`+0.0088 mbit`) to clear independent 128-seed `ns=512` draw (`2.4401`). Short-walk (`ns<=200`) gap disclosed per `L1W7-F1`.
5. **`W25-K1-SNAP2P`:** `w25_b15_snap_2par_ls64_asm` (`2.1328<=2.1329`, `no_ls64=3.7079`).
6. **`W25_Q14_P51` + `pt_pop.py::_dr` fix:** `w25_crt14_p51_priv50_u384_ls64_asm` (`476.70`/`590.10`) + `w25_pack14_p51_priv47_u384_ls64_asm` (`16.95`/`20.10`), `Q14=a*3*2^51+1` (`16.36e15` rows). `_dr` now explicitly verifies `_q14_p51`/`_p14_p51` (`2^51`-smooth) when `W25_K2_CRT14_ON` is enabled.
7. **`W26-B1-APP-C3`:** `_w26_b15_apply_c3_fused_ls64_asm` (`1.873<=1.874`, `no_ls64=2.005`).
8. **Live `W25_CLAT` (`c6` passed on all 4 `ak(...)` branches + `aa=11` fast default):** `286`-lattice live replay (`~9.0s` total default audit, well below `20s` runner cap): `415=4.33900<=4.3395`, `410=4.32336<=4.3240`, `39=4.27725<=4.2780`, `no_ls64=4.85173<=4.8525`, `no_lse=7.25423<=7.2550`. Independent `1,040`-lattice check (`aa=40`) gives tighter `4.32862/4.31489/4.26398` (`no_ls64=4.83943`, `no_lse=7.23956`). Honest 10k-pair `dead_a` (`0.0145`, `0.0010`).

## 3. Ledger (`log2 u`, Verbatim Synced to `declared.json`) & Flat-64 RAM
Per-cell: `4.751810` (`lat_b2=3.082166`, `rep_lo=0.961646`, `cof=0.434822`, `scan_zero=0.200758`, `lat_lll=0.072418`).
`collection`:72.582152924 | `two_logs`:68.492975312 | `lists`:67.233211003 | `split`:63.697296780 | `la`:62.316568385 | `misc`:61.944335862 | `fb`:61.018961780 | `sm`:60.258001458 | `gtree`:59.967212171 | `gen`:57.801233648 | `wrapper`:53.712288 | `cert`:50.000001 | `canon`:49.878287975 | `log_reconstruct`:45.970289079 | `chi_setup`:35.712287621 | `verify`:11.000001.
RAM (`dist_handoff` / `stor_bound`): `emit=63.57` (`stor_bound=63.5493`), `list=63.9189`, `f_node=63.0623`, `score=54.5837`, `la=59.2744`, `total=98.0544` (`stor_bound=98.0335<100`). Dual-target `clang -Werror` `18/18` clean.
