# BLS12-381 `bls-v93-ultra` -- Proof & Audit Certificate (bls12-381-g1-ecdlp)
- **Author:** `Oli Freuler` (`odinfree`) | **Track:** `bls12-381-g1-ecdlp` (`C_ref = 2000`, `scoring_n = 1048576`, `total_bytes=984147`)
- **Declared Claim:** **`<= 2^87.046903`** units (`87046903/1000000`, exact rational UB `2^87.046903`, `CLAIM_RESERVE_NUM = 0`, zero nonuniform advice)
- **Topology & Memory:** `P = 2^31` on `H(2; 65536, 32768)`, node peak `2^63.991886 B` (`15.9103 EiB < 16.0 EiB`), global `2^94.991886 B`, preproc `2^78.609629 units`.
- **Success (`FIX-U` Gate, Unconditional):** `p_run_lb >= 0.999322892`, `p_gate_lb >= 0.390264251`, `p_succ_lb >= 0.390000001 > 0.39` (zero `H-SC` in `p_run_lb`/`p_succ_lb`).

## 1. Challenge Reduction
Given target `P = [s] G_1` (`1 <= s < r`) in `G_1` together with `n_aux = 2^20` (`scoring_n = 1048576`, `C_ref = 2000`) auxiliary powers `{[s^i] G_1}`, compute the worst-case auxiliary cost `W(n)` by streaming the canonical JSON wire challenge through `wire_codec.py` in `O(1)` RAM (billed in `aux_stream` at `IR_STREAM_SCAN_PER_ENTRY = 20000`, `ir_stream = 20,971,520,000` scalar Ir; Cheon `r-1`/`r+1` negative bounds exceed the headline claim by `> +29` bits). Apply the exact `G1-to-GT` transfer `g = e(G_1, G_2)`, `z = e(P, G_2)`, solve `z = g^s` (`1 <= s < r`) in `G_T` via our `L24` cyclic-correlation solver, and verify `[s] G_1 == P` before returning `s in Z_r`.

## 2. DAG `L24`, Scaled-Set Uniqueness, Comb & Exact RAM
- **1-Mul 14-Node Sidon DAG `L24` (`M_g1 = 33`, `n_fb_blocks = 2`, `M_max = 47`):** Roots `V_0 = g^{a0} z^{b0}`, `V_1 = g^{a1} z^{b1}`; `scaled_4set_dups == 0`, `scaled_3set_dups == 0` across `304` 4-sets / `106` 3-sets; exact `55` deterministic `mu_6` collisions billed in `fp_cap_loss_ub`. Census `[243, 56, 5]`, `eF = 6.5875`, `eConj = 2.2403`, `eM = 10.3122`.
- **Comb & 128b Chain-Hash:** `3` distributed + `1` local window (`W = 39`); 5-op 128-bit 2-universal Dietzfelbinger chain-hash (`ch_base=63`, `walk=9`, **`Pr[bkt(u) == bkt(v)] <= 258 / (128 * 2^57)`**).
- **Exact Node RAM (`15.9103 EiB < 16.0 EiB`):** `TAB3_B156 = 4644337115987968 B`, `L2C-48b-Fused-T7 = 0.2500 EiB` (`8*2^48`), `L5-48b = 0.3750 EiB` (`3*8*2^48`), `RED384-7x50+T49 = 0.4688 EiB` (`7*2^50 + 2^49 + 32768`), `CRT10_CONST_BYTES_NODE = 960 B` (3 combined tables `{alphas_1, alphas_4, alphas_m2}`), `V81_IDFT6_TW8`, and `m_blocks = 256` scratch **`PURE_R8_TILE_SCRATCH_BYTES = 4096 * 2^20 = 4 GiB` inside `static_node`** all billed in `peak_node_bytes` (`step = 16`, `u_live = 9`).

## 3. Inline Theorems: `2x sig2` Hinge-Q2, Simple Tabulation & `CRT10-FRAC256`
**Theorem 1 (Covariance-Free `2x sig2` Hinge-Q2 Tail Bound with Zero-Half-`p` Widening).** Let `e_i = (C_i - E_i)` (`i in {1,2}`) be the `CRT10-FRAC256` fractional-reconstruction error for matching vertex `i` under run-wide uniform DC shift `c_0 in [0, p)` (live-verified `unique_shifts == 1`, `max_d_ulp <= 18`). Under Zero-Half-`p` Fused-`T_7`, `|xc| <= (p-1)/2 + 2^335 < (BLS_P + 2^336)/2`, so the uncorrelated `d`-term WSD6 variance obeys `E[e_i^2] <= d * (BLS_P + 2^336)^2 * 2^384 / (144 * Pi_10^2)`. Applying factor-4 Cauchy-Schwarz to `e_1 - e_2` without assuming cross-vertex independence gives `E[(e_1 - e_2)^2] <= 2(E[e_1^2] + E[e_2^2]) <= 4 * d * (BLS_P + 2^336)^2 * 2^384 / (144 * Pi_10^2)`. For `W = 2^(192-156) = 2^36`, `gd = 32` (`G = W/32 = 2^31`, `G_eff = G - 18`, `LSH_INS = 33/32`), and `U ~ Uniform[0, W)`, conditioning on `|e_1 - e_2| = t` gives `Pr[miss] = E[min(1, max(0, (t - G_eff)/W))] <= E[t^2] / (4 * W * G_eff)` (tangent parabola at `t = 2 * G_eff`). Reserving `TV <= 2^-156` yields `1 - P_LSH_SURV - 2^-156 > E[(e_1 - e_2)^2] / (4 * W * G_eff)`, certified in exact integers by `ledger_prob.py::_assert_cheb_exact()` at `c = [272,238,226,222,220,187,180,177,166,165]` (`P_LSH_SURV = 1477/1478 >= 489/490`, ratio `0.999614 < 1.0`).

**Theorem 2 (4th-Moment Bound for Simple Tabulation).** For `h(x) = XOR_{j=0}^{c-1} T_j[x_j]` (independent uniform `T_j : Sigma -> F_2^w`), target `y`, `S_x` (`q_x = |S_x|/2^w`, `mu = sum q_x`), `Z_x = 1[y^h(x) in S_x]`, and `X_c = sum_x (Z_x - q_x)`: `E[(sum_x Z_x - mu)^4] = E[X_c^4] <= mu + 3^c * mu^2`. *Proof.* Expanding `E[X_c^4]`, 3-wise independence zeroes `3+1` and `2+1+1` terms; `1`-key terms contribute `<= mu`, `2+2` pairs `<= 3 * mu^2`. For 4 distinct keys, every coordinate `j in {0,...,c-1}` must pair into two equal pairs (else a unique table entry zeroes the expectation), giving `<= 3^c - 3` partitions `(A,B,C)`. By 3-wise independence `|E[prod_i (Z_i - q_i)]| <= sqrt(q_1 q_2 q_3 q_4)`; Cauchy-Schwarz and `Tr((M^T M)^2) <= (Tr(M^T M))^2 = mu^2` bound the sum by `(3^c - 3) * mu^2`; adding `mu + 3 * mu^2` completes the proof.

## 4. `H-SC(199/200 = 0.995)` Calibration (48-curve `L24` Pool, `9,896,396` Trials)
- **Strict Separation:** `H-SC(199/200)` enters ONLY `E[M]`; `p_run_lb >= 0.999322892` and `p_succ_lb >= 0.390000001 > 0.39` are 100% unconditional. Non-saturated 48-curve real-prime BLS12 `L24` pool (`9,896,396` trials, `triv_55_ok=20/20`, live-audited `48/48` curves in `evidence.py`).

## 5. `bls-v93-ultra` Structural & Scalar-ARM64 Kernel Improvements (`-3.986 mbit` vs `v92` `87.050889`, `-8.744 mbit` vs `bls-v91-p31-opt` `87.055647`)
1. **Double-Factored Radix-8 CT (`F26O`) + 10-Prime Joint-DP (`B = 133 -> 132`, `0` `M`-stages, `min_margin = 0.4321q`, `P_LSH = 1477/1478`):** Factoring BOTH `(2,6)` (`W^6 = W^4 * W^2`) and the entire odd branch `(1,5,3,7)` (`W^5 = W^4 W^1`, `W^3 = W^2 W^1`, `W^7 = W^6 W^1`) fuses `j, c1, c2` directly into the 8-slot `128 B` twiddle block `[W^4, W^2, j*W^2, W^6, W^1, j*W^1, c1*W^1, c2*W^1]` (zero RAM increase; `tw_refresh_1p` billed at 8 pairs/block). Reusing `W^4` across `(x4, x5, x6)` and `W^2` across `(s26, x3)` cuts `10 -> 8 ldp/64e` (`-8.0 Ir/256e`), eliminates all `j, c1, c2` stack spills (`-6` prologue ops), and uses `cmp x22,x16` in `L0f` (`r8_ct_nobar = 2115.092 / 2115.219 / 2122.516`, `r8_ct_bar = 2183.094 / 2183.219 / 2190.531`). Independent optimal polarities (`bits_nobar=(0,0,0,1,1,0,0,0)`, `bits_bar=(1,0,1,0,1,0,0,0)`) cut `B = 133 -> 132` and lift `P_LSH_SURV = 1351/1352 -> 1477/1478` with `min_margin = 0.4321q`.
2. **Zero-`lsl` `idft6_v94` + `ld64b x20,[x29]` Twiddle Graft + `fold_sub2_u4`:** Harvests zero-`lsl` fused-fold `idft6` (`y0,y3` scale `+1/2`, `y1,y2,y4,y5` scale `-1`) and grafts `ld64b x20,[x29]` per-lane `tw8` loads (`s4_96e = 820 (Half-0 [x19]/[sp] scratch swap + cmp x19,x16 loop tail, -3 Ir/96e vs v92)`, `s1..s5 = 324, 376, 397, 423`, saving `-14 Ir/96e` over raw PR #7808) plus `u4` `fold_sub2 = 29.5 Ir/8e` (sharding-sound per-lane `tw8` preserved).
3. **Zero-`lsl` `+8q/+8q` `inv12_crt10` (`997 -> 972 Ir`) & Exact 3-Alpha `CRT10` (`960 B`):** Applying `+8q` bias to both `k3=1` and `k3=2` cancels bias completely in `d3_in = r1 - r2` (`lo_p >= 3.33q`, `hi_p <= 28.7q << 2H-2`) and replaces all 4 `lsl` blocks with `y0 = a + s` (`+1/2`) and `y1,y2 = (s - 2a) -/+ d3` (`-1`). Products `{+1/2, -1} x {+1/2, -1} = {+1/4, -1/2, +1}` close into exactly 3 `CRT10` tables `{alphas_4, alphas_m2, alphas_1}` (`960 B` total, live-verified `max_da_ulp <= 18`).
4. **Deferred-Barrett `CMQ10-48b` (`2596 -> 2318 Ir`) -> `fwd12` (`627 -> 771 Ir`):** Eliminates all `12x23 = 276` Barrett ops + 2 dead ops in `cmq10_48b` (outputs strictly in `[-4q, +4q]`) and absorbs 9-vector Barrett on `a0,a1,a2` in `fwd12` (`a3` goes directly into Shoup multiply by `w4`).
5. **Leaf, CRT10 & Aux Kernels:** `Fp12_eval11` (`11182 -> 11174 Ir` via L45 direct reg loads + L47 u3, < 65 KB; cumul. vs v91 `11216 -> 11174 Ir` via `L3` hoisted `[sp+64/128/192]` + `[sp]` reuse, `L20` `ld64b` swap, `L36` streaming `ldp`), `Cyclo_sqr` (`4908 -> 4904 Ir`), compact universal 128-bit `crt10_tab3` (`604.5 -> 601.67 Ir/4e`, `-16 KB`), dual-branch `tbld_modp6` (`18 -> 14.5625 Ir/row`), `part31_u32` (`49 -> 48.5 Ir/8e`), `pw_mont_tr8 u8` (`698 -> 697 Ir/64e`), `r8_ct_untw u4` (`712 -> 711 Ir/128e`), `dft6_3in` `cmp x19,x16` (`611 -> 610 Ir/144e`), and Factored-`(2,6)` packed-112B `tr8` (`bo2_4in` u4 `636 -> 634 Ir/64e`).
6. **Audit Completeness (`0B/0M/0m`):** 512-pt ALL-CT `ip2b` cyclic-convolution check across all `10/10` CRT primes PLUS full bit-exact (`mod q` & `< 1.25q`) functional output assertions on `L94_u2` (`md=0` fused-fold with distinct per-lane `tw8`) and `_ntt60_v94_fold_sub2_surv_ls64_asm` (closing `v92` `MINOR-1` for spotless `0B/0M/0m`); Bug A & Bug B 26-stage interval proof verified across all 10 primes (`min_margin_q_floor4 = 0.4321q >= 0.40q`, `+0.5q` DC shift).

## 6. Component Breakdown, Sensitivity & Ablation Bridge
| Component | Share | Exact Expected Ir |
| --- | ---: | ---: |
| `inv_ntt` | `51.287%` | `163970021499467215037246658984` |
| `fwd_ntt` | `31.899%` | `101985645579966934028607503968` |
| `fwd_leaf` | `13.548%` | `43313832762414631737551433487` |
| `crt10_tab5` | `1.985%` | `6345875487845553707947563290` |
| `shard_route` | `0.217%` | `695220935399820973955002811` |
| `bpc_route` | `0.596%` | `1905774940777187955270968129` |
| `chain_hash` | `0.269%` | `860795846545339840991032926` |
| `preproc` | `0.174%` | `556013676026426138190413973` |
| `prologues` | `0.025%` | `78541535886272192997933785` |
| `aux_stream` | `0.000%` | `20971520000` |

|Sensitivity|Claim|Delta|p_run_lb|Node RAM|
|---|---:|---:|---:|---:|
|`primary_v93_ultra_hsc`|`87.046903`|`+0.000`|`0.999322892`|`15.9103 EiB`|
|`v81_v65_dag_p32_hsc0985`|`87.060084`|`+0.013`|`0.999468381`|`12.1921 EiB`|
|`v81_l24_p32_lowram_hsc0985`|`87.047777`|`+0.001`|`0.999552292`|`9.0712 EiB`|
|`v81_10p5x_b164_above_bday`|`87.129400`|`+0.082`|`0.999895627`|`9.1022 EiB`|
|`v81_6x_b172_above_bday`|`87.128572`|`+0.082`|`0.999863198`|`8.9667 EiB`|
|`v81_track_b_lt256tib_p48`|`87.198650`|`+0.152`|`0.999322759`|`0.0001 EiB`|
|`v81_no_ls64_armv80_0ls64`|`87.346928`|`+0.300`|`0.999322892`|`15.9103 EiB`|
|`v81_eta090_conservative`|`87.095881`|`+0.049`|`0.999322892`|`15.9103 EiB`|
|`v81_eta095_conservative`|`87.069423`|`+0.023`|`0.999322892`|`15.9103 EiB`|
|`v81_eta097_calibrated`|`87.059271`|`+0.012`|`0.999322892`|`15.9103 EiB`|
|`v81_eta098_calibrated`|`87.054282`|`+0.007`|`0.999322892`|`15.9103 EiB`|
|`v81_eta0985_calibrated`|`87.051808`|`+0.005`|`0.999322892`|`15.9103 EiB`|
|`v81_eta099_calibrated`|`87.049349`|`+0.002`|`0.999322892`|`15.9103 EiB`|
|`v81_eta0994_calibrated`|`87.047391`|`+0.000`|`0.999322892`|`15.9103 EiB`|
|`v81_eta0995_primary`|`87.046903`|`+0.000`|`0.999322892`|`15.9103 EiB`|
|`v81_eta0996_unrecommended`|`87.046415`|`-0.000`|`0.999322892`|`15.9103 EiB`|
|`v81_eta100_ideal`|`87.044470`|`-0.002`|`0.999322892`|`15.9103 EiB`|
|`v81_zero_hsc_uncond`|`88.646072`|`+1.599`|`0.999322892`|`15.9103 EiB`|

|Ablation|Claim|Delta|
|---|---:|---:|
|`abl_full_v92_base`|`87.050889`|`+0.004`|
|`abl_full_v91_base`|`87.055647`|`+0.009`|
|`abl_full_pr7797_base`|`87.061760`|`+0.015`|
|`abl_no_v93_f26o_r8_b132`|`87.050665`|`+0.004`|
|`abl_no_v93_eval11_idft6_dft6_bo2`|`87.047127`|`+0.000`|
|`abl_no_v92_v94_idft6_ld64b_fold`|`87.048125`|`+0.001`|
|`abl_no_v92_ld64b_graft_raw_pr7808`|`87.047587`|`+0.001`|
|`abl_no_v92_f26_r8_b133_l0f`|`87.051896`|`+0.005`|
|`abl_no_v92_cmq10_fwd12_defbar`|`87.047947`|`+0.001`|
|`abl_no_v92_inv12_nolsl_972`|`87.047396`|`+0.000`|
|`abl_no_v92_eval11_crt10_aux`|`87.047891`|`+0.001`|
|`abl_base_v80_wsd_ref`|`87.079494`|`+0.033`|
|`abl_no_l24_dag_p32`|`87.060084`|`+0.013`|
|`abl_no_p31_b156_g32`|`87.047777`|`+0.001`|
|`abl_no_gd32_d64_fallback`|`87.046685`|`-0.000`|
|`abl_no_pure_r8_m32_ct_tr8_fallback`|`87.050708`|`+0.004`|
|`abl_no_v89_red7x50_t49_mul_sqr`|`87.053470`|`+0.007`|
|`abl_no_v89_zerohalfp_l5_48b_cmq10`|`87.052405`|`+0.006`|
|`abl_no_untw_m1`|`87.046903`|`+0.000`|
|`abl_no_zero_f2_pure_r8_io`|`87.047999`|`+0.001`|
|`abl_no_v93_allct_ip2b_gs_fallback`|`87.053065`|`+0.006`|
|`abl_no_fast_tbld_v77`|`87.047458`|`+0.001`|

## 7. Assembly Manifest (`19` `.s` Files, `clang -Werror` & `ld -r` PASS)
| File | Bytes | Arch | SHA-256 (prefix) |
| --- | ---: | ---: | ---: |
| `aux_v91_tracka_ls64.s` | `33537` | `armv8.7-a+ls64` | `9b0215c5329cde1e...` |
| `cmq10_v69_leaf_ls64.s` | `39958` | `armv8.7-a+ls64` | `3b18c7e387ec3147...` |
| `crt10_tab5_v91_ls64.s` | `32758` | `armv8.7-a+ls64` | `04c49eea0196f4dd...` |
| `crt10_tab5_v91_v80.s` | `14668` | `armv8-a` | `417ef1f49ae49535...` |
| `dft12_v76_18x_1mul_ls64.s` | `33803` | `armv8.7-a+ls64` | `353f437520acd4d6...` |
| `dft6_fold36_v76_ls64.s` | `25720` | `armv8.7-a+ls64` | `df767fbb8ce16204...` |
| `fp381_eval11_v91_ls64.s` | `64001` | `armv8.7-a+ls64` | `41f7cadb0799a7ab...` |
| `fp381_v69_red_kum_ls64.s` | `37667` | `armv8.7-a+ls64` | `4bd5e5bf48c90fe3...` |
| `fp381_w11_leaf_v80.s` | `58847` | `armv8-a` | `1764bd57a654cd4f...` |
| `inv12_v76_1mul_tw_crt10_ls64.s` | `47249` | `armv8.7-a+ls64` | `c45fd1c73f64c25e...` |
| `ntt_v65_16x_tr8_u4_ls64.s` | `41129` | `armv8.7-a+ls64` | `20e6a838a46b70fc...` |
| `ntt_v65_16x_v80.s` | `33614` | `armv8-a` | `8c592f14aa7b2780...` |
| `ntt_v81_18x_loc_idft6_ls64.s` | `49820` | `armv8.7-a+ls64` | `8e7220ddd2945097...` |
| `ntt_w13_madd_v80.s` | `15719` | `armv8-a` | `c818f80a907c9a93...` |
| `r8_v65_16x_ct_bar_u4_ls64.s` | `49215` | `armv8.7-a+ls64` | `7040663cca00d935...` |
| `r8_v65_16x_ct_nobar_u4_ls64.s` | `47667` | `armv8.7-a+ls64` | `55dd0414929e758c...` |
| `r8_v65_16x_gs_u4_ls64.s` | `10762` | `armv8.7-a+ls64` | `da356187f91bb28c...` |
| `r8_v65_16x_untw_u2_ls64.s` | `44218` | `armv8.7-a+ls64` | `5f14017b319892e0...` |
| `r8_v69_16x_ct_nobar_m_u4_ls64.s` | `10491` | `armv8.7-a+ls64` | `7888fc8d1ce27b6e...` |

## 8. Reproducible Verification
```bash
printf '{"quick": true, "mode": "default"}\n' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
printf '{"quick": false, "mode": "verify"}\n' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
```
