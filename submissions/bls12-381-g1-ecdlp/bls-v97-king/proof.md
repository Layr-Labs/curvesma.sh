# BLS12-381 `bls-v97-king` -- Self-Contained Proof & Audit Certificate (bls12-381-g1-ecdlp)

- **Author:** `Oli Freuler` (`odinfree`) | **Track:** `bls12-381-g1-ecdlp` (`C_ref = 2000`, `scoring_n = 1048576`)
- **Declared Claim:** **`<= 2^87.046709`** units (`87046709/1000000`, exact rational UB `2^87.046709`, `CLAIM_RESERVE_NUM = 0`, `-5.035 mbit` vs live `#1` `bls-v96-w28` `87.051744`, `total_bytes=1001007`)
- **Topology & Memory:** `P = 2^31` nodes on `H(2; 65536, 32768)`, per-node peak `2^63.991886 B` (`15.9103 EiB < 16.0 EiB`, `TAB3_B156` w/ `2*P1`, `CRT10` `960 B` 2-alpha tables, `RED384-7x50+T49`, `48b-L5`, `L2C-48b-Fused-T7`, and `512 MiB` Pure-R8 tile scratch all guarded by closed literal bounds), global `2^94.991886 B` (`<= 2^100 B`), cold preprocessing `2^78.627966 units`
- **Success Probability (`FIX-U` Gate, Unconditional):** `p_run_lb >= 0.999322869`, `p_gate_lb >= 0.390264260`, `p_succ_lb >= 0.390000001 > 0.39` (`K_gate = 0x63e85bcd1b2d1e6bf75ec5c02a28be08`, `ir_gate = 16`, `VERIFY_CAP = 18*2^27`; zero nonuniform advice, zero passive-wire triggers, zero >64b addressing, zero unbilled hashing; `H-SC` strictly excluded from `p_run_lb`/`p_succ_lb`, live-verified identical across `eta in {0/1, 249/250, 1/1}`)

## 1. Challenge Reduction & Auxiliary-Input Handling

Given `G_1`, target `T = [s] G_1` (`1 <= s < r`), and auxiliary powers `A_i = [s^{i+1}] G_1` (`i = 0..n-1`, `n = 1,048,576`), recover canonical 32-byte `s` under `W(n)` (`aux_stream = n * 20,000 = 20,971,520,000 Ir` streaming scan of `A_1..A_n` via `wire_codec.py`, `< 64 KiB` RAM). Reject `T = O_{G_1}`, off-curve, cofactor, and duplicate-key inputs. Transfer via `g = e(G_1, G_2)`, `z = e(T, G_2) = g^s`, solve `g^s = z` in `G_T` (`1 <= s < r`), and verify `[s] G_1 == T` (`ir_setup_val_final = 200,000,000 Ir`). Normalized by `C_ref = 2,000` (`+3.321928` bits vs FAPI).

## 2. DAG `L24`, Projective Scaled-Set Uniqueness, Comb & Exact RAM

- **1-Mul 14-Node Sidon DAG `L24` (`L24_SZD1_M33_1MUL_CORE`, `M_g1 = 33`, `n_fb_blocks = 2`, `M_max = 47`):** Roots `V_0 = g^{a0} z^{b0}` (`[1,0]`) and `V_1 = g^{a1} z^{b1}` (`[0,1]`). Zero 1-parameter `O(d)` ratio collisions, `0` order-1 collisions, **`scaled_4set_dups == 0`**, **`scaled_3set_dups == 0`** across all `304` unique 4-sets and `106` unique 3-sets (enforced fail-closed in `ledger_prob.py::exact_4set_census()`), exact `55` deterministic `mu_6` pointwise collisions explicitly billed in `fp_cap_loss_ub`. Census `[243, 56, 5]`, `eF = 6.5861`, `eConj = 2.2391`, `eM = 10.3075`.
- **Comb, `H(2)` Routing & 128-bit 2-Universal Dietzfelbinger Chain-Hash:** 255-bit exponentiation uses `3` distributed windows + `1` local window (`W = 39`). Bucket hashing uses the 5-op 128-bit 2-universal Dietzfelbinger hash (`_chain_hash_probe_insert_v94_tracka_asm`, `u8`, `ch_base = 61.52 Ir/4e <= 61.55`, `walk = 5`), closing `F3` with **`Pr[bkt(u) == bkt(v)] <= 258 / (128 * 2^57)`**.
- **Exact Per-Node RAM (`15.9103 EiB < 16.0 EiB`):** `TAB3_B156 = 4644337115987968 B` (`4325376.0002 GiB`, `2*P1` guarded), `CRT10_CONST_BYTES_NODE = 960 B` (`alphas_1`, `alphas_2`, `alphas_m1`), `L2C-48b-Fused-T7 = 0.2500 EiB` (`8*2^48`, exact `max_row < 2^48`), `L5-48b = 0.3750 EiB` (`3*8*2^48`), `RED384-7x50+T49 = 0.4688 EiB` (`7*2^50 + 2^49 + 32768`), `V81_IDFT6_TW8` twiddles, and `PURE_R8_TILE_SCRATCH_BYTES = 512 MiB` all billed inside `peak_node_bytes` (`step = 16`, `u_live = 9`).

## 3. Inline Theorems: Covariance-Free `2x sig2` Hinge-Q2 (`G = W/32`), 4th-Moment Simple Tabulation & `CRT10-FRAC256`

**Theorem 1 (Covariance-Free `2x sig2` Hinge-Q2 Tail Bound with Zero-Half-`p` Widening).** Let `X_i = (C_i - E_i)` be the CRT10 fractional-reconstruction error for vertex `i in {1,2}` under run-wide uniform DC shift `c_0 in [0, p)` (live-verified by `_verify_wsd6_dc_shift_toy`, `unique_shifts == 1`, `max_d_ulp <= 18`). With Zero-Half-p Fused-`T_7`, `|xc| <= (p-1)/2 + 2^335 < (BLS_P + 2^336)/2`, so `Var(X_i) <= d * (BLS_P + 2^336)^2 * 2^384 / (144 * Pi_10^2)`. By Cauchy-Schwarz without independence, `E[(X_1 - X_2)^2] <= 2(E[X_1^2] + E[X_2^2]) <= 4 * d * (BLS_P + 2^336)^2 * 2^384 / (144 * Pi_10^2)`. For bucket width `W = 2^(192 - b_key) = 2^36` (`b_key = 156`), guard denominator `gd = 32` (`G = W/32 = 2^31`, `G_eff = G - 18`, `0`-extra-insn `ubfx #31,#5 / cmp #31` in `_crt10_tab3_b156_d32_h2_v93_{ls64,v80}_asm`), and uniform wrap distance `U ~ Uniform[0, W)`, conditioning on `|X_1 - X_2| = t` yields `Pr[miss] <= E[t^2] / (4 * W * G_eff)` (maximized at `t = 2 * G_eff`). Reserving `TV <= 2^-156` yields `1 - P_LSH_SURV - 2^-156 > E[(X_1-X_2)^2] / (4 * W * G_eff)`, verified in exact integers by `ledger_prob.py::_assert_cheb_exact()` at `c = [272,271,226,222,220,180,177,166,165,163]` (`P_LSH_SURV = 1455/1456`).

**Theorem 2 (4th-Moment Bound for Simple Tabulation).** For `h(x) = XOR_{j=0}^{c-1} T_j[x_j]` (independent uniform `T_j : Sigma -> F_2^w`), target `y`, subsets `S_x` (`q_x = |S_x|/2^w`, `mu = sum q_x`), `Z_x = 1[y^h(x) in S_x]`, and `X_c = sum_x (Z_x - q_x)`: `E[(sum_x Z_x - mu)^4] = E[X_c^4] <= mu + 3^c * mu^2`. *Proof.* Expanding `E[X_c^4]`, 3-wise independence zeroes all `3+1` and `2+1+1` terms. Single keys give `<= mu`; `2+2` pairs give `<= 3 * mu^2`. For 4 distinct keys, every coordinate `j` must pair into two equal pairs, giving `<= 3^c - 3` partitions; 3-wise independence, Cauchy-Schwarz, and `Tr((M^T M)^2) <= (Tr(M^T M))^2 = mu^2` bound their sum by `(3^c - 3) * mu^2`. Summing yields `mu + 3^c * mu^2`.

## 4. `H-SC(249/250 = 0.996)` Calibration (64-Curve `L24` Pool, `N = 13,304,268`, `triv_55_ok=36/36`)

- **Strict Separation:** `H-SC(eta)` (`eta = 249/250 = 0.996`, unchanged from `bls-v96-w28`) enters ONLY expected stopping time `E[M]`; `p_run_lb >= 0.999322869` and `p_succ_lb >= 0.390000001 > 0.39` are 100% unconditional and live-verified identical across `eta in {0/1, 249/250, 1/1}`.
- **64-curve Real-Prime BLS12 `L24` Pool (`28` prior + `20` W6B + `16` W8B on independent x86_64 host, `N = 13,304,268`, `triv_55_ok=36/36`, zero overlaps):**
  - `WLS 1/d ALL (k=64, N=13,304,268)`: `eta_inf = 0.999838 +/- 0.000329` Birge (`chi2/dof=77.584/62=1.2514`, slope `-10.598 +/- 0.142`, **`+11.68 sigma` vs `0.996`**)
  - `WLS 1/d HAZARD (k=50, N=10,878,976)`: `eta_inf = 0.999831 +/- 0.000456` (`chi2/dof=0.9717`, **`+8.39 sigma` vs `0.996`**)
  - `HAZARD d>=5412 (k=41, N=7,471,104)`: `0.998562 +/- 0.000369` Birge (`chi2/dof=1.0188`, **`+6.93 sigma` vs `0.996`**)
  - `HAZARD d>=10500 (k=25, N=3,080,192)`: `0.999119 +/- 0.000577` Birge (`chi2/dof=1.0232`, **`+5.41 sigma` vs `0.996`**)
  - `NEW 16 d>=6342 (k=16, N=3,407,872)`: `0.999189 +/- 0.000542` (`chi2/dof=0.6427`, **`+5.88 sigma` vs `0.996`**)
- **Calibration Receipts (SHA-256):** W8B `l24_hsc_w8_raw.log` `c7deabdeb8656343f084d952d8a7a7475aa63a61c0bd5be042e06bd3760ef661`, `run_l24_eta996.sh` `81a89fc7c269e2e37612fe24bb4fcdcc3d90b38ceea3051a463fdb72fed3fde5`, `sim_hsc_l24_v2.c` `4ba939772423affa3236f26f2d4561ed7f0161c66aebde1f172384aad5e398b9`; W6B `l24_hsc_5m_raw.log` `2e9d8dfb81f529c9e664bff343e3abb3181c14365235985a6fc25ec5fe884c4a`.
- **Sensitivities:** `eta=0.990` (`87.049634`), `eta=0.995 prior` (`87.047195`), `eta=0.996 primary` (`87.046709`), `eta=1.000 ideal` (`87.044770`), `no_ls64 = 87.346663`, `zero_hsc_uncond = 88.645500`.

## 5. Track AQ (`bls-v97-king`) Pure-Silicon ARMv8.7-A `+ls64` Upgrades (`-5.035 mbit` vs `bls-v96-w28`)

1. **Ping-Pong Twiddle-Reuse `r8_ct_u4` & `r8_ct_untw_u4` (`r8_v94_18x_ct_{bar,nobar,nobar_m}_u4_ls64.s`, `r8_v96_18x_untw_u4_ls64.s`, `-1.875 mbit` LOO):** Reorders the radix-8 CT butterfly DAG so `(t5,t7)` + `(w8a,w8b)` executes before Stage 3, alternating Phase 0 (`(0,4)` first reusing `w4_tw` in `(x25,x26)`, `(2,6)` last leaving `w6_tw`) and Phase 1 (`(2,6)` first reusing `w6_tw`, `(0,4)` last leaving `w4_tw`), keeping exact `20 ld64b / 20 st64b` while pinning `(w4, w4_sh)` in `(x17, x22)` for `bar` (`m_blocks = 32` fast path). Live-measured: `nobar_p/m 2,115.14` (`<= 2,115.15`), `bar 2,183.14` (`<= 2,183.15`), `m32 2,118.25 / 2,186.25`, `nv8 2,128.70 / 2,196.72` (`pro <= 72 <= 74`, `gi in (1, 31)` distinct-twiddle audited), `untw_u4 707.5 Ir/128e` (`pro = 63`).
2. **General-Stride Batched Twiddle-Pinned `bp2b_u16` (`dft12_v94_w23_ls64.s`, `inv12_v96_w28_ls64.s`, `-1.797 mbit` LOO, `-15.6 KiB` smaller):** Refactors `bp2b_{bar,nobar,nobar_m}_u16` to process `n_groups` across `n_blocks` at arbitrary `stride` bytes, pinning all 7 group twiddle pairs in `x8..x15, x19..x24` (`66 Ir/8e` bar, `64 Ir/8e` nobar). Live-measured at `K = 512`: `bar 529.78 <= 529.8`, `nobar/nobar_m 513.27 <= 513.3 Ir/64e` (`call_pro = 32 <= 36`, verified bit-exact across 10/10 primes, odd tail `K = 19`, 4/4 `SP % 64`, and single-call Seam B `K = 6, stride = 128`).
3. **Twiddle-Batched Ping-Pong `inv12` + Live-`os2` 7-Pointer `fwd12` (`inv12_v96_w28_ls64.s`, `dft12_v94_w23_ls64.s`, `-0.429 mbit` LOO):** Batches `k3 = 0,1,2` even pairs in `inv12` (loading `tw2` once), ping-pongs `(tw1, tw3)`, reuses `[sp]` for `t3`, chains `r[2][3]` live into `c4 = 3`, and loads `d3` directly (`999 -> 982 Ir/96e`, `pro = 35 <= 36`). Disjoint `(w4, d3)` + `x17 = sp + 768` + live `os2` cuts `fwd12` (`693 -> 686 Ir/96e`, `pro = 37 <= 38`).
4. **Live-`o0` + `x30 = tw8_ptr` Fused-Fold `idft6_tw8` (`ntt_v96_w28_pw_idft6_bar2_ls64.s`, `idft6_v96_w28_nobar_x0_ls64.s`, `-0.237 mbit` LOO):** Combines & folds `y0/y3` while `o0` is live in `x20..x27` (zero `o0` spill) and frees `x30` to pin `tw8_ptr` across all 5 segments (`bar2 813`, `nobar_x0 779 Ir/96e`, `s1..s5 = 322/374/394/813/421` and `305/357/377/779/404`, `pro = 43 <= 46`, all 6 modes `0/12/13/5/4/2` bit-exact + canary audited).
5. **Pre-Shifted `id << 36` `CRT10-TAB3` + 5-Insn Chain-Hash Walk + Leaf/DFT6 Cuts (`crt10_tab5_v91_ls64.s`, `aux_v94_tracka_ls64.s`, `fp381_v94_{eval5_leaf,red_kum}_ls64.s`, `dft6_fold36_v96_w28_ls64.s`, `-0.704 mbit` LOO sum):** Pre-shifting `id` left by 36 bits with `x16 = 1 << 36` removes all 8 `extr` instructions from `crt10_tab3` (`604.5 -> 600.93 <= 601 Ir/4e`, worst-case `emit2 = 26` incl. 2-insn guard check, `-0.160 mbit`); pre-offsetting `pool - 16` + writing the new node before walking directly in `x16` + out-of-line `2^-64` hit cuts `chain_hash` walk from `9 -> 5` (`walk_l1 = walk_l2 = 5`, `ch_base = 61.52 <= 61.55 Ir/4e`, `-0.349 mbit`); `eval5` `x16` hoist (`11,562 -> 11,555`), `cyclo_sqr_red8` dead-reload elimination (`4,881 -> 4,869`), and `dft6_3in` redundant-add removal (`625 -> 622`, `-0.195 mbit`).
6. **Single-Source 26-Stage 10-Prime Joint-DP Re-Verification (`c = [272,271,226,222,220,180,177,166,165,163]`, `G = W/32`, `B=177 (110B+67b)`, `U=30`, `min_margin = 0.4129q >= 0.40q`):** Re-verified under exact `v97` kernel costs (`0` feasible single-stage Barrett drops at `>= 0.40q` margin; `dc_pad_q = 0.5q`, `Bug A = Bug B = True`).

## 6. Integer Cost Breakdown, Sensitivity & Ablations

| Bucket | Share (%) | Expected Scalar Ir |
| --- | ---: | ---: |
| `inv_ntt` | `51.118%` | `163407185880981177230248319463` |
| `fwd_ntt` | `31.764%` | `101538504096055180035515577863` |
| `fwd_leaf` | `13.869%` | `44335603993019259662116643114` |
| `crt10_tab5` | `1.982%` | `6337299016088692317473781144` |
| `shard_route` | `0.218%` | `697607620797723500090139800` |
| `bpc_route` | `0.596%` | `1905016569166907918803215854` |
| `chain_hash` | `0.240%` | `767757917263610728523640332` |
| `preproc` | `0.177%` | `566147619533543559185768204` |
| `prologues` | `0.036%` | `113720011347445747902665604` |
| `aux_stream` | `0.000%` | `20971520000` |

| Sensitivity Variant | Claim | Delta (mbit) | `p_run_lb` | Peak Node RAM |
| --- | ---: | ---: | ---: | ---: |
| `primary_v97_king_hsc` | `87.046709` | `+0.000` | `0.999322869` | `15.9103 EiB` |
| `v81_v65_dag_p32_hsc0985` | `87.059473` | `+12.764` | `0.999468372` | `12.1921 EiB` |
| `v81_l24_p32_lowram_hsc0985` | `87.047760` | `+1.051` | `0.999552269` | `9.0712 EiB` |
| `v81_10p5x_b164_above_bday` | `87.130114` | `+83.405` | `0.999895627` | `9.1022 EiB` |
| `v81_6x_b172_above_bday` | `87.129295` | `+82.586` | `0.999863198` | `8.9667 EiB` |
| `v81_track_b_lt256tib_p48` | `87.197397` | `+150.688` | `0.999322736` | `0.0001 EiB` |
| `v81_no_ls64_armv80_0ls64` | `87.346663` | `+299.954` | `0.999322869` | `15.9103 EiB` |
| `v81_eta090_conservative` | `87.096031` | `+49.322` | `0.999322869` | `15.9103 EiB` |
| `v81_eta095_conservative` | `87.069650` | `+22.941` | `0.999322869` | `15.9103 EiB` |
| `v81_eta097_calibrated` | `87.059528` | `+12.819` | `0.999322869` | `15.9103 EiB` |
| `v81_eta098_calibrated` | `87.054553` | `+7.844` | `0.999322869` | `15.9103 EiB` |
| `v81_eta0985_calibrated` | `87.052086` | `+5.377` | `0.999322869` | `15.9103 EiB` |
| `v81_eta099_calibrated` | `87.049634` | `+2.925` | `0.999322869` | `15.9103 EiB` |
| `v81_eta0994_calibrated` | `87.047682` | `+0.973` | `0.999322869` | `15.9103 EiB` |
| `v81_eta0995_prior` | `87.047195` | `+0.486` | `0.999322869` | `15.9103 EiB` |
| `v81_eta0996_primary` | `87.046709` | `+0.000` | `0.999322869` | `15.9103 EiB` |
| `v81_eta100_ideal` | `87.044770` | `-1.939` | `0.999322869` | `15.9103 EiB` |
| `v81_zero_hsc_uncond` | `88.645500` | `+1598.791` | `0.999322869` | `15.9103 EiB` |

| Ablation | Claim | Delta (mbit) |
| --- | ---: | ---: |
| `abl_base_v80_wsd_ref` | `87.084244` | `+37.535` |
| `abl_no_l24_dag_p32` | `87.059473` | `+12.764` |
| `abl_no_p31_b156_g32` | `87.047760` | `+1.051` |
| `abl_no_gd32_d64_fallback` | `87.046500` | `-0.209` |
| `abl_no_pure_r8_m32_ct_tr8_fallback` | `87.050469` | `+3.760` |
| `abl_no_v89_red7x50_t49_mul_sqr` | `87.048577` | `+1.868` |
| `abl_no_v89_zerohalfp_l5_48b_cmq10` | `87.052254` | `+5.545` |
| `abl_no_j0_untw_bar5_bar7` | `87.047970` | `+1.261` |
| `abl_no_cmq10_nobar_fwd12_bar4` | `87.049199` | `+2.490` |
| `abl_no_zero_tr_bo2` | `87.047416` | `+0.707` |
| `abl_no_idft6_nobar_x0` | `87.047409` | `+0.700` |
| `abl_no_dft6_bar0_fusion` | `87.046783` | `+0.074` |
| `abl_no_w23_kernel_micro` | `87.052889` | `+6.180` |
| `abl_no_zero_f2_pure_r8_io` | `87.047744` | `+1.035` |
| `abl_no_v93_allct_ip2b_gs_fallback` | `87.053520` | `+6.811` |
| `abl_no_v95_nolsl_fold_fallback` | `87.048485` | `+1.776` |
| `abl_no_v95_x17_r8_regalloc` | `87.050133` | `+3.424` |
| `abl_no_w28_x17_idft6_ld64b` | `87.047357` | `+0.648` |
| `abl_no_w28_x17_untw_d6_i12` | `87.047404` | `+0.695` |
| `abl_no_bp2b_nobar_u16` | `87.047414` | `+0.705` |
| `abl_no_fast_tbld_v77` | `87.047254` | `+0.545` |
| `abl_no_v97_r8_pingpong` | `87.048584` | `+1.875` |
| `abl_no_v97_bp2b_strided` | `87.048507` | `+1.798` |
| `abl_no_v97_inv12_fwd12` | `87.047138` | `+0.429` |
| `abl_no_v97_idft6_live_o0` | `87.046946` | `+0.237` |
| `abl_no_v97_crt10_preshift` | `87.046869` | `+0.160` |
| `abl_no_v97_ch_walk5` | `87.047058` | `+0.349` |
| `abl_no_v97_leaf_dft6_opt` | `87.046904` | `+0.195` |

## 7. Assembly Manifest (`19` `.s` Files, Dual-Target `clang -Werror` & `ld -r` PASS)

| File | Bytes | Arch | SHA-256 (prefix) |
| --- | ---: | ---: | ---: |
| `aux_v94_tracka_ls64.s` | `33926` | `armv8.7-a+ls64` | `6548d021fcb2db1d...` |
| `cmq10_v94_w23_ls64.s` | `39848` | `armv8.7-a+ls64` | `e2ff6f9d19f94f5a...` |
| `crt10_tab5_v91_ls64.s` | `25636` | `armv8.7-a+ls64` | `c3d841a46144dce1...` |
| `crt10_tab5_v91_v80.s` | `14674` | `armv8-a` | `b10641599240ca59...` |
| `dft12_v94_w23_ls64.s` | `33330` | `armv8.7-a+ls64` | `fb04f4a6f4a0ad66...` |
| `dft6_fold36_v96_w28_ls64.s` | `29342` | `armv8.7-a+ls64` | `7a0e75ebfbf11112...` |
| `fp381_v94_eval5_leaf_ls64.s` | `49929` | `armv8.7-a+ls64` | `25cc70a49267417a...` |
| `fp381_v94_red_kum_ls64.s` | `56030` | `armv8.7-a+ls64` | `1229bbefdc7053e1...` |
| `fp381_w11_leaf_v80.s` | `58847` | `armv8-a` | `1764bd57a654cd4f...` |
| `idft6_v96_w28_nobar_x0_ls64.s` | `22000` | `armv8.7-a+ls64` | `f016f0ddaba54ebb...` |
| `inv12_v96_w28_ls64.s` | `57465` | `armv8.7-a+ls64` | `97587120d64acfbc...` |
| `ntt_v65_16x_v80.s` | `33614` | `armv8-a` | `8c592f14aa7b2780...` |
| `ntt_v96_w28_pw_idft6_bar2_ls64.s` | `49878` | `armv8.7-a+ls64` | `498242e16d761544...` |
| `ntt_w13_madd_v80.s` | `15719` | `armv8-a` | `c818f80a907c9a93...` |
| `r8_v94_18x_ct_bar_u4_ls64.s` | `49373` | `armv8.7-a+ls64` | `847a23463f775cb7...` |
| `r8_v94_18x_ct_nobar_m_u4_ls64.s` | `47833` | `armv8.7-a+ls64` | `a6e2c4423bc882dd...` |
| `r8_v94_18x_ct_nobar_u4_ls64.s` | `47827` | `armv8.7-a+ls64` | `1ba48d3fc8e429a9...` |
| `r8_v96_18x_untw_bar_u1_ls64.s` | `18205` | `armv8.7-a+ls64` | `4aa45e00693b296b...` |
| `r8_v96_18x_untw_u4_ls64.s` | `31876` | `armv8.7-a+ls64` | `ee6c345de0bf868f...` |

## 8. Reproducible Verification

```bash
echo '{"quick": true, "mode": "default"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
echo '{"quick": false, "mode": "verify"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
```
