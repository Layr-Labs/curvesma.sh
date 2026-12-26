# BLS12-381 `bls-v96-w23-x17r8-eta09975` -- Proof & Audit Certificate (bls12-381-g1-ecdlp)

- **Author:** `Oli Freuler` (`odinfree`) | **Track:** `bls12-381-g1-ecdlp` (`C_ref = 2000`, `scoring_n = 1048576`)
- **Declared Claim:** **`<= 2^87.053043`** units (`87053043/1000000`, `CLAIM_RESERVE_NUM = 0`, `-0.776 mbit` vs `bls-v95-w23-x17r8-eta0996` `87.053819`, `-2.811 mbit` vs `bls-v94-w23` `87.055854`, `-7.062 mbit` vs `bls-v94-fold-eta0996` `87.060105`, `total_bytes=959255`)
- **Topology & Memory:** `P = 2^31` nodes, per-node `2^63.991886 B` (`15.9103 EiB < 16 EiB`, `512 MiB` tile guarded), global `2^94.991886 B` (`<= 2^100 B`), cold prep `2^78.628127 units`
- **Success Prob (`FIX-U`, Uncond):** `p_run_lb >= 0.999322869`, `p_gate_lb >= 0.390264260`, `p_succ_lb >= 0.390000001 > 0.39` (`K_gate = 0x63e85bcd1b2d1e6bf75ec5c02a28be08`, `VERIFY_CAP = 18*2^27`; `H-SC` excluded)

## 1. Challenge Reduction & Auxiliary-Input Handling

Given `G_1`, target `T = [s] G_1` (`1 <= s < r`), and auxiliary powers `A_i = [s^{i+1}] G_1` (`i = 0..n-1`, `n = 1,048,576`), recover canonical 32-byte `s` under `W(n)` (`aux_stream = n * 20,000 = 20,971,520,000 Ir` streaming scan of `A_1..A_n` via `wire_codec.py`, `< 64 KiB` RAM). Reject `T = O_{G_1}`, off-curve, cofactor, and duplicate-key inputs. Transfer via `g = e(G_1, G_2)`, `z = e(T, G_2) = g^s`, solve `g^s = z` in `G_T` (`1 <= s < r`), and verify `[s] G_1 == T` (`ir_setup_val_final = 200,000,000 Ir`). Normalized by `C_ref = 2,000` (`+3.321928` bits vs FAPI).

## 2. DAG `L24`, Projective Scaled-Set Uniqueness, Comb & Exact RAM

- **1-Mul 14-Node Sidon DAG `L24` (`L24_SZD1_M33_1MUL_CORE`, `M_g1 = 33`, `n_fb_blocks = 2`, `M_max = 47`):** Roots `V_0 = g^{a0} z^{b0}` (`[1,0]`) and `V_1 = g^{a1} z^{b1}` (`[0,1]`). Zero 1-parameter `O(d)` ratio collisions, `0` order-1 collisions, **`scaled_4set_dups == 0`**, **`scaled_3set_dups == 0`** across all `304` unique 4-sets and `106` unique 3-sets (enforced fail-closed in `ledger_prob.py::exact_4set_census()`), exact `55` deterministic `mu_6` pointwise collisions explicitly billed in `fp_cap_loss_ub`. Census `[243, 56, 5]`, `eF = 6.5875`, `eConj = 2.2403`, `eM = 10.3122`.
- **Comb, `H(2)` Routing & 128-bit 2-Universal Dietzfelbinger Chain-Hash:** 255-bit exponentiation uses `3` distributed windows + `1` local window (`W = 39`). Bucket hashing uses the 5-op 128-bit 2-universal Dietzfelbinger hash (`_chain_hash_probe_insert_v94_tracka_asm`, `u8`, `ch_base = 61.52 Ir/4e <= 61.6`, `walk = 9`), closing `F3` with **`Pr[bkt(u) == bkt(v)] <= 258 / (128 * 2^57)`**.
- **Exact Per-Node RAM (`15.9103 EiB < 16.0 EiB`):** `TAB3_B156 = 4644337115987968 B` (`4325376.0002 GiB`, `2*P1` guarded), `L2C-48b-Fused-T7 = 0.2500 EiB` (`8*2^48`, exact `max_row < 2^48`), `L5-48b = 0.3750 EiB` (`3*8*2^48`), `RED384-7x50+T49 = 0.4688 EiB` (`7*2^50 + 2^49 + 32768`), `V81_IDFT6_TW8` twiddles, and `PURE_R8_TILE_SCRATCH_BYTES = 512 MiB` all billed inside `peak_node_bytes` (`step = 16`, `u_live = 9`).

## 3. Inline Theorems: Covariance-Free `2x sig2` Hinge-Q2 (`G = W/32`), 4th-Moment Simple Tabulation & `CRT10-FRAC256`

**Theorem 1 (Covariance-Free `2x sig2` Hinge-Q2 Tail Bound with Zero-Half-`p` Widening).** Let `X_i = (C_i - E_i)` be the CRT10 fractional-reconstruction error for vertex `i in {1,2}` under run-wide uniform DC shift `c_0 in [0, p)` (live-verified by `_verify_wsd6_dc_shift_toy`, `unique_shifts == 1`, `max_d_ulp <= 18`). With Zero-Half-p Fused-`T_7`, `|xc| <= (p-1)/2 + 2^335 < (BLS_P + 2^336)/2`, so `Var(X_i) <= d * (BLS_P + 2^336)^2 * 2^384 / (144 * Pi_10^2)`. By Cauchy-Schwarz without independence, `E[(X_1 - X_2)^2] <= 2(E[X_1^2] + E[X_2^2]) <= 4 * d * (BLS_P + 2^336)^2 * 2^384 / (144 * Pi_10^2)`. For bucket width `W = 2^(192 - b_key) = 2^36` (`b_key = 156`), guard denominator `gd = 32` (`G = W/32 = 2^31`, `G_eff = G - 18`, `0`-extra-insn `ubfx #31,#5 / cmp #31` in `_crt10_tab3_b156_d32_h2_v93_{ls64,v80}_asm`), and uniform wrap distance `U ~ Uniform[0, W)`, conditioning on `|X_1 - X_2| = t` yields `Pr[miss] <= E[t^2] / (4 * W * G_eff)` (maximized at `t = 2 * G_eff`). Reserving `TV <= 2^-156` yields `1 - P_LSH_SURV - 2^-156 > E[(X_1-X_2)^2] / (4 * W * G_eff)`, verified in exact integers by `ledger_prob.py::_assert_cheb_exact()` at `c = [272,271,226,222,220,180,177,166,165,163]` (`P_LSH_SURV = 1455/1456`).

**Theorem 2 (4th-Moment Bound for Simple Tabulation).** For `h(x) = XOR_{j=0}^{c-1} T_j[x_j]` (independent uniform `T_j : Sigma -> F_2^w`), target `y`, subsets `S_x` (`q_x = |S_x|/2^w`, `mu = sum q_x`), `Z_x = 1[y^h(x) in S_x]`, and `X_c = sum_x (Z_x - q_x)`: `E[(sum_x Z_x - mu)^4] = E[X_c^4] <= mu + 3^c * mu^2`. *Proof.* Expanding `E[X_c^4]`, 3-wise independence zeroes all `3+1` and `2+1+1` terms. Single keys give `<= mu`; `2+2` pairs give `<= 3 * mu^2`. For 4 distinct keys, every coordinate `j` must pair into two equal pairs, giving `<= 3^c - 3` partitions; 3-wise independence, Cauchy-Schwarz, and `Tr((M^T M)^2) <= (Tr(M^T M))^2 = mu^2` bound their sum by `(3^c - 3) * mu^2`. Summing yields `mu + 3^c * mu^2`.

## 4. `H-SC(399/400 = 0.9975)` Calibration (88-Curve `L24` Pool, `N = 25,887,180`, `triv_55_ok=60/60`)

- **Strict Separation:** `eta = 399/400 = 0.9975` enters only `E[M]`; `p_run_lb >= 0.999322869` / `p_succ_lb >= 0.390000001` are unconditional. Compact integer group code in `v94_audit.py`: `0=G_T`, `1=F_r^*/H`.
- **88-curve BLS12 `L24` Pool (`25,887,180` trials, `triv_55_ok=60/60`, 0 `r`/`|u|` overlaps, new `chi2/dof` in `[0.518,1.326]`):** `WLS 1/d ALL (k=88)` `0.999821+/-0.000222` (`+10.44 sigma`); `WLS 1/d HAZ (k=74, N=23,461,888)` `0.999833+/-0.000275` (`+8.50 sigma`); `IVW d>=5412 (k=65, N=20,054,016)` `0.998904+/-0.000228` (`+6.15 sigma`); `IVW d>=10500 (k=49, N=15,663,104)` `0.999109+/-0.000256` (`+6.29 sigma`); `NEW24 V3 (k=24, N=12,582,912)` `0.999107+/-0.000291` (`+5.51 sigma`).
- **Sensitivities:** `eta=0.996` (`87.053772`), `eta=0.9975 primary` (`87.053043`), `eta=0.998` (`87.052801`), `no_ls64 = 87.346958`, `zero_hsc_uncond = 88.653648`.

## 5. `bls-v96-w23-x17r8-eta09975` Kernel Upgrades & Live-Emulated Audit

1. **Pure-Silicon `x17=mu` `r8_ct_untw_bar5/7` Cut (`-196 B`, `-0.047 mbit`):** Rewriting `32+32` Shoup triples in-place inside `r8_v94_18x_untw_bar_u1_ls64.s` (`18,212->18,016 B`), moving `L4` counter `x17->x9`, and pinning `x17=mu` removes Barrett `ldr` reloads: `pro 56->55`, `bar5` `dss 1756->1748` (`ir_r8_ct_untw_bar5_256e=1749`), `bar7` `dss 1884->1876` (`ir_r8_ct_untw_bar7_256e=1877`), bit-exact across 10 primes and 4 `SP%64` phases.
2. **Retained `bls-v95-w23-x17r8-eta0996` Core:** `x17/x22` `r8_ct` regalloc (`2119.15/2187.14 Ir/256e`, `pro=74`, `-1,532 B`, 64B-aligned twiddle base ABI), Zero-Barrett `CMQ10-48b` + `fwd12_bar4`, `idft6_tw8` `ld64b-d_o` (`342/325`), `inv12` `+9q-x0` (`1,001`), `ALL-CT ip2b`, `dft6_4in_bar0` (`324`), `fold_mask_u16` (`116.5`), `RED384-7x50+T49` (`11,562/4,881`), `chain_hash_u8` (`61.52`), `tbld_modp6` (`<=14.75`), 26-stage Joint-DP `c=[272,271,226,222,220,180,177,166,165,163]`, `G=W/32`, `B=179 (109B+70b)`, `U=30`, `min_margin=0.4129q`, `m_blocks = 32`.

## 6. Breakdown, Sensitivity & Ablations

|Bucket|Share|Ir|
|---|---:|---:|
| `inv_ntt` | `51.199%` | `164386703794813574827912549162` |
| `fwd_ntt` | `31.717%` | `101836021148746125689076929400` |
| `fwd_leaf` | `13.816%` | `44359026651858242453338784139` |
| `crt10_tab5` | `1.983%` | `6368295191704026077805139347` |
| `shard_route` | `0.217%` | `697125916248818119039716062` |
| `bpc_route` | `0.593%` | `1903869408502124415687665386` |
| `chain_hash` | `0.263%` | `844464129264890213389089200` |
| `preproc` | `0.176%` | `566289924217031012398251027` |
| `prologues` | `0.035%` | `113648213280059105033383027` |
| `aux_stream` | `0.000%` | `20971520000` |

|Sens|Claim|d(mbit)|`p_run_lb`|EiB|
|---|---:|---:|---:|---:|
|`primary_v96_w23_x17r8_eta09975_hsc`|`87.053043`|`+0.000`|`0.999322869`|`15.9103`|
|`v81_v65_dag_p32_hsc0985`|`87.065609`|`+12.566`|`0.999468372`|`12.1921`|
|`v81_l24_p32_lowram_hsc0985`|`87.053920`|`+0.877`|`0.999552269`|`9.0712`|
|`v81_10p5x_b164_above_bday`|`87.131560`|`+78.517`|`0.999895627`|`9.1022`|
|`v81_6x_b172_above_bday`|`87.130735`|`+77.692`|`0.999863198`|`8.9667`|
|`v81_track_b_lt256tib_p48`|`87.198815`|`+145.772`|`0.999322736`|`0.0001`|
|`v81_no_ls64_armv80_0ls64`|`87.346958`|`+293.915`|`0.999322869`|`15.9103`|
|`v81_eta090_conservative`|`87.103160`|`+50.117`|`0.999322869`|`15.9103`|
|`v81_eta095_conservative`|`87.076744`|`+23.701`|`0.999322869`|`15.9103`|
|`v81_eta097_calibrated`|`87.066608`|`+13.565`|`0.999322869`|`15.9103`|
|`v81_eta098_calibrated`|`87.061626`|`+8.583`|`0.999322869`|`15.9103`|
|`v81_eta0985_calibrated`|`87.059157`|`+6.114`|`0.999322869`|`15.9103`|
|`v81_eta099_calibrated`|`87.056701`|`+3.658`|`0.999322869`|`15.9103`|
|`v81_eta0994_calibrated`|`87.054746`|`+1.703`|`0.999322869`|`15.9103`|
|`v81_eta0995_primary`|`87.054259`|`+1.216`|`0.999322869`|`15.9103`|
|`v81_eta0996_unrecommended`|`87.053772`|`+0.729`|`0.999322869`|`15.9103`|
|`v81_eta09975_primary`|`87.053043`|`+0.000`|`0.999322869`|`15.9103`|
|`v81_eta0998_candidate`|`87.052801`|`-0.242`|`0.999322869`|`15.9103`|
|`v81_eta100_ideal`|`87.051831`|`-1.212`|`0.999322869`|`15.9103`|
|`v81_zero_hsc_uncond`|`88.653648`|`+1600.605`|`0.999322869`|`15.9103`|

|Abl|Claim|d(mbit)|
|---|---:|---:|
|`abl_base_v80_wsd_ref`|`87.084326`|`+31.283`|
|`abl_no_l24_dag_p32`|`87.065609`|`+12.566`|
|`abl_no_p31_b156_g32`|`87.053920`|`+0.877`|
|`abl_no_gd32_d64_fallback`|`87.052828`|`-0.215`|
|`abl_no_pure_r8_m32_ct_tr8_fallback`|`87.056646`|`+3.603`|
|`abl_no_v89_red7x50_t49_mul_sqr`|`87.054759`|`+1.716`|
|`abl_no_v89_zerohalfp_l5_48b_cmq10`|`87.058562`|`+5.519`|
|`abl_no_j0_untw_bar5_bar7`|`87.054265`|`+1.222`|
|`abl_no_cmq10_nobar_fwd12_bar4`|`87.055429`|`+2.386`|
|`abl_no_zero_tr_bo2`|`87.053727`|`+0.684`|
|`abl_no_idft6_nobar_x0`|`87.053739`|`+0.696`|
|`abl_no_dft6_bar0_fusion`|`87.053117`|`+0.074`|
|`abl_no_v96_untw_bar_x17`|`87.053090`|`+0.047`|
|`abl_no_v95_x17_r8_regalloc`|`87.054620`|`+1.577`|
|`abl_no_w23_kernel_micro`|`87.055910`|`+2.867`|
|`abl_no_zero_f2_pure_r8_io`|`87.054368`|`+1.325`|
|`abl_no_v93_allct_ip2b_gs_fallback`|`87.059051`|`+6.008`|
|`abl_no_fast_tbld_v77`|`87.053585`|`+0.542`|

## 7. Assembly Manifest (`18` `.s` Files, Dual-Target `clang -Werror` & `ld -r` PASS)

| File | Bytes | Arch | SHA-256 (prefix) |
| --- | ---: | ---: | ---: |
| `aux_v94_tracka_ls64.s` | `33773` | `armv8.7-a+ls64` | `12de2c23d7188fe3...` |
| `cmq10_v94_w23_ls64.s` | `39848` | `armv8.7-a+ls64` | `e2ff6f9d19f94f5a...` |
| `crt10_tab5_v91_ls64.s` | `25813` | `armv8.7-a+ls64` | `4101a713dd73a3de...` |
| `crt10_tab5_v91_v80.s` | `14674` | `armv8-a` | `b10641599240ca59...` |
| `dft12_v94_w23_ls64.s` | `50197` | `armv8.7-a+ls64` | `0be0a5274b9e8926...` |
| `dft6_fold36_v94_w23_ls64.s` | `26158` | `armv8.7-a+ls64` | `85fc4e37e7106f67...` |
| `fp381_v94_eval5_leaf_ls64.s` | `50014` | `armv8.7-a+ls64` | `3693f98188fcbe16...` |
| `fp381_v94_red_kum_ls64.s` | `56267` | `armv8.7-a+ls64` | `7e941ed170a91496...` |
| `fp381_w11_leaf_v80.s` | `58847` | `armv8-a` | `1764bd57a654cd4f...` |
| `inv12_v94_w23_ls64.s` | `39043` | `armv8.7-a+ls64` | `34ce95571c8b9657...` |
| `ntt_v65_16x_v80.s` | `33614` | `armv8-a` | `8c592f14aa7b2780...` |
| `ntt_v94_w23_loc_idft6_ls64.s` | `63350` | `armv8.7-a+ls64` | `e00a444cb1fa8b1d...` |
| `ntt_w13_madd_v80.s` | `15719` | `armv8-a` | `c818f80a907c9a93...` |
| `r8_v94_18x_ct_bar_u4_ls64.s` | `48891` | `armv8.7-a+ls64` | `4165343884d94030...` |
| `r8_v94_18x_ct_nobar_m_u4_ls64.s` | `47461` | `armv8.7-a+ls64` | `763017b50afc7396...` |
| `r8_v94_18x_ct_nobar_u4_ls64.s` | `47457` | `armv8.7-a+ls64` | `68625e3776a393d1...` |
| `r8_v94_18x_untw_bar_u1_ls64.s` | `18016` | `armv8.7-a+ls64` | `ac31dee754ff0c51...` |
| `r8_v94_18x_untw_u2_ls64.s` | `19787` | `armv8.7-a+ls64` | `5f22420713c878ef...` |

## 8. Verify
```bash
echo '{"quick":true,"mode":"default"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
```
