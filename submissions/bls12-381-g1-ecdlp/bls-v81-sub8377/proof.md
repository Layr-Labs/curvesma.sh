# BLS12-381 `bls-v81-sub8377` -- Self-Contained Proof & Audit Certificate (`bls12-381-g1-ecdlp`)

- **Author:** `odinfree`
- **Track:** `bls12-381-g1-ecdlp` (`H-SC eta=0.985`, `C_ref = 2000`, `scoring_n = 1048576`)
- **Declared Claim:** **`<= 2^87.091574`** units (`87091574/1000000`, exact rational UB `2^87.091322`, outward reserve `+0.252 mbit`; `-12.934 mbit` vs `bls-v80-wsd-ntt-hsc e395f5dc` `87.104508`)
- **Topology & Memory:** `P = 2^31` nodes on `H(2; 32768, 65536)`, per-node peak `2^63.947299 B` (`15.4261 EiB < 16.0000 EiB`), global `2^94.947299 B` (`<= 2^100 B`), cold preprocessing `2^78.269654 units`
- **Success Probability:** `p_run_lb >= 0.999529961`, `p_gate_lb >= 0.390183402`, `p_succ_lb >= 0.390000001 > 0.39` (zero nonuniform advice, zero passive-wire triggers, zero >64b addressing, zero unbilled hashing; `H-SC` strictly excluded from `p_run_lb` and `p_succ_lb`; strict `F02C`/`F02B` Dawson-Sankoff closure)

## 1. Challenge Reduction & Auxiliary-Input Handling

Given BLS12-381 generator `G_1`, target `T = [s] G_1` (`1 <= s < r`), and auxiliary powers `A_i = [s^{i+1}] G_1` (`i = 0..n-1`, **`n = 1,048,576 = 2^20`**), return `s`. First check `T == O_{G_1}` (forbidden for `1 <= s < r`; strict JSON streaming codec rejects `T = null`, duplicate keys, off-curve points, and cofactor points with `< 64 KiB` peak RAM via `wire_codec.py`). Streaming and discarding `n = 2^20` auxiliary powers costs `aux_stream = 20,971,520,000 Ir` (`20,000 Ir/entry`, explicitly billed in bucket `aux_stream`; `0.000%` rounded). Transfer to `G_T` via `g = e(G_1, G_2)` and `z = e(T, G_2) = g^s`, solve `g^s = z` in `G_T`, and verify `[s] G_1 == T` (`ir_setup_val_final = 200,000,000 Ir`). Normalized by `C_ref = 2,000` (`+log2(10) = +3.321928` bits relative to FAPI normalization).

## 2. End-to-End Algorithm Specification (100% Self-Contained)

The core `G_T` solver targets the prime-order `r`-subgroup of `F_{p^12}^*` (`p = 381 b`, `r = 255 b`, embedding degree `k = 12`).

1. **Multiplicative Subgroup & Partial-Wrap Trace-Convolution:**
   - Choose `d = 12 * 2^30 * 856104967040627 = 2^83.189744` dividing `r - 1` (`d = K * N_1 * N_2`, `K = 12`, `N_1 = 2^30`).
   - For each active DAG vertex `V_i = g^{a_i} z^{b_i}`, evaluate `{V_i^{w^j} : j in Z_d}` via distributed radix-16 combs (`H(2; 32768, 65536)`), local `1,152 B` windows, and `Fp12_eval5x3 + RED384-7x50+T49` (`11781` Ir mul, `5273` Ir sqr).
   - Map each `G_T` element to `12` residues via WSD 6-mul 3-table `V_+ (+) V_-` Kummer-L5 + zero-half-`p` `CMQ10-48b` (`T_7 = 2^45` rows, `3001` Ir, unsigned `[0, q_s - 1]` tables matching `_tbld_cmq10_128r_fill_v77_ls64_asm`).
   - Compute `d`-point cyclic trace-correlation mod `10` deterministic `18x` NTT primes `q_s = c_s * 3 * 2^49 + 1` (`c in [298,292,272,271,251,248,238,226,222,220]`, `min_H = 18.3266x`, `Pi_10 = 2^585.6447 b`, `SURV_FRAC = 0.945427`).
2. **Fractional-Part `CRT10-FRAC256` LSH (`b_key = 156`, `G = W/32`) & Bijective `Tab3-Fused` (`P = 2^31`):**
   - Reconstruct fractional part mod `p` via 10 256-bit reciprocals `alpha_s = round(2^256 * q_s^{-1} mod p / p)` (`CRT10-FRAC256`) and apply one-sided `Cheb-43s` 1D LSH (`b_lsh = 156 b`, `W = 2^36`, `G = W/32 = 2^31`, `K = 43.24s`, `P_LSH_SURV = 1868/1869`, rate `33/32`).
   - Hash `156`-bit keys via 3-table bijective simple tabulation `h(x) = T_0[c_0]^T_1[c_1]^T_2[c_2]^x_0` (`48+48+44b`, `c_r=3`, `R_0=32768`, `R_1=65536`, `4.125 PiB/node`, `622.38 <= 623` Ir/4e CI, `+25.00 <= 27` Ir `emit2`), scatter across `H(2;32768,65536)` (`Hop-1` `50.38 <= 51` Ir/8e CI), and probe the 2-universal 128-bit Dietzfelbinger chain-hash (`62.52 <= 63` Ir/4e CI, `L=1` walk `8 <= 9` Ir).
3. **Lane-24 1-Mul Sidon Core DAG (`L24_SZD1_M33_1MUL_CORE`) & Trivial-Collision Audit:**
   - Roots `V_0 = g^{a0} z^{b0}`, `V_1 = g^{a1} z^{b1}` generate `14` vertices (`12` active, `6`-vtx `9`-edge `1`-mul Sidon core) and **`33` `G_1` edges** (`M_max = 47` with `2` `DisjMatch-7` fallback blocks, 4-set census `c = [243, 56, 5]`, `eF = 6.6018`, `eConj = 2.2524`, `eM = 10.3595`).
   - **Exact Trivial-Collision Audit (528 edge pairs):** `verify_dag_algebra_cert()` verifies **`0` 1-parameter `O(d)` shift-ratio collisions** and exactly **`41` `mu_2` + `14` strictly `mu_6` = `55` permanent `mu_6/mu_60` pointwise shifted-sum collisions** across `48` edge pairs (e.g. `[1,2]+[4,0]` at `w^0=1`); all `+55` deterministic collisions are explicitly billed in `fp_cap_loss_ub` (with `K_gate` adjusted so `p_succ_lb >= 0.390000001`). `v81_audit.py` replays live `F_r^*/H` uniformity (`u=-56, d=960`) and the 19-curve non-saturated WLS calibration.
4. **BSGS Recovery & Randomized Gating:**
   - Candidate hits undergo exact `G_T` equality checks and `2^40`-step BSGS recovery (`VERIFY_CAP = 28 * 2^27`, billed in `preproc`); output gating uses `K_gate = 0x63e30f37c6c980d57d342b8a930f40bb` (`ir_gate = 16`, `p_gate_lb >= 0.390183402`, `p_succ_lb >= 0.390000001 > 0.39`).

## 3. Scalar ARM64 Kernels, Spell 02 (`F1`-`F5`) Closures & Call-Inclusive Verification

- **Zero-Shift `fp6_eval5` + `RED384-7x50+T49` Leaf (`11781` Ir mul, `5273` Ir sqr):**
  - 7-table `RED384-7x50+T49` (`22*2^48` main rows built via `_tbld_modp6_fill_v77_ls64_asm` at `17.53<=18` Ir/row + `T_top49` `2^49+3584` rows built via `_tbld_top49_fill_v77_ls64_asm` at real `13.12` / worst-case `26.55<=27` Ir/row; `0.3750 EiB/node`). Exhaustive `4,096`-vertex exact integer proof (`max_inter <= 48.1540 p^2 < 48.4577 p^2`).
- **WSD 6-Mul 3-Table `V_+ (+) V_-` Kummer-L5 + Zero-Half-`p` `CMQ10-48b` (`3001` Ir LS64, `4055` Ir v80):**
  - Folds `x > half_p` into `T_7` (`2^45` rows, `-64 Ir` vs `3,065 Ir`), outputting centered residues (`|xc| <= half_p + 2^336`, variance shift `< 2^-87`) using exact unsigned `[0, q_s - 1]` rows matching `_tbld_cmq10_128r_fill_v77_ls64_asm`.
- **Zero-`F1`/Zero-`F2` All-CT 3D Inverse NTT + Per-Lane `idft6_tw8`:**
  - `F1`: Clean `r8_v65` + `ct_tr8` with honest `nv = 8` Stage-3 group-header billing (`2209.52/2141.52/2205.52 <= 2210/2142/2206` Ir/256e CI) on every `nv_batch=1` block (`bp2a`, `bp2b`, `ip2a`, `ip2b`).
  - `F2`: `bo1`/`io2`/`io1` run pure `r8_ct` across `nv>=64` contiguous `n_2` cache lines for `inv12_1mul_tw`; `ip1->idft6` uses per-lane 8-twiddle `_ntt60_v81_18x_idft6_1mul_allct_tw8_u2_ls64_asm` (`345.69<=346` Ir/48e CI, `max_q=6.213q`, `80 MiB/node` billed). Both zero-shim seams (`io2->io1->inv12` 6,144e; `ip1->idft6_tw8` 96e) are live-verified bit-exact.
  - `F4`/`F5`: 100% call-inclusive `total(n_real)` timing on all active kernels (zero delta subtraction; `bp2b t1` verified at `n=9`); `inv12` (`3*2^30`) + `idft6` (`2*2^32`) twiddle refreshes, `idft6_tw8` RAM, `T_top49`, and SplitMix64 `Tab3` (`77.44<=78` Ir/8e CI) are billed and guarded.
  - **26-Stage Exact `smulh`-Floor Interval Proof (Unsigned `[0, 8q]` CMQ10):** All `10/10` `18x` primes pass (`min_margin=1.2669q >= 1.25q`, `fold_peak=13.5685q < 18.3266q`, `worst_peak=23.2365q`, `inv12_hi_margin=3.0835q`).

## 4. `FEAT_LS64`, `273/256` Hop Model, 2-Universal 128-Bit Chain-Hash & 4th-Moment Theorems

- **`FEAT_LS64` Scalar GPR:** ARMv8.7-A `ld64b`/`st64b` scalar GPR-only (`-mgeneral-regs-only -ffixed-x18`, zero NEON/SVE/FP/SIMD, zero `x18`), live-emulated under legal AAPCS64 `SP % 64 == 48` (and all 4 `SP % 64` phases). Pure ARMv8.0-A (`0 ls64`) companion: `v81_no_ls64_armv80_0ls64` (`87.339054`).
- **Dawson-Sankoff Closure:** `p_run_lb >= 0.999529961`, `seq_disjoint_ds_eta_rig_k16 = 0.9869 >= 0.98`, `p_succ_lb >= 0.390000001 > 0.39`.

**Theorem 1 (2-Universality of the 5-Op 128-Bit Dietzfelbinger Chain-Hash -- Spell 02 `F3` Closure).** Let non-shard 125-bit keys be split as `(u_0, u_1) in [0, 2^64) x [0, 2^61)`, with independent uniform 128-bit multipliers `A_0, A_1 in [0, 2^128)`. Define `qtag(u) = (floor(A_0 u_0 / 2^64) + floor(A_1 u_1 / 2^64)) mod 2^64` and `bkt(u) = qtag(u) >> (64 - B)` (`B = 57` for `P = 2^31`). Then for every distinct `u != v`, `Pr[qtag(u) == qtag(v)] <= 4 / 2^64` and `Pr[bkt(u) == bkt(v)] <= 258 / (128 * 2^57)`.

*Proof.* (i) Write `A_i u_i = 2^64 q_i + r_i` (`0 <= r_i < 2^64`); then `2^64 qtag(u) == (A_0 u_0 + A_1 u_1) - c(u) (mod 2^128)` with carry `c(u) = r_0 + r_1 in [0, 2^65 - 2]`, so `c(u) - c(v) in [-(2^65 - 2), +(2^65 - 2)]`. (ii) Since `u != v`, some `k in {0, 1}` has `delta = (u_k - v_k) mod 2^64 = 2^t m != 0` with `m` odd and `0 <= t <= 63` (`k=0`) or `t <= 60` (`k=1`). (iii) Conditioning on the other multiplier, `X = (A_0(u_0 - v_0) + A_1(u_1 - v_1)) mod 2^128` is uniform over a coset of the `2^(128-t)` multiples of `2^t` in `Z / 2^128 Z`. (iv) A `qtag` collision forces `X == c(u) - c(v) (mod 2^128)`, an integer interval of length `2*(2^65 - 2) + 1 = 2^66 - 3 < 2^66` containing `<= 2^(66-t)` coset points (since `t <= 63 < 66`), giving `Pr[qtag(u) == qtag(v)] <= 2^(66-t) / 2^(128-t) = 4 / 2^64`. (v) A `B`-bit bucket collision implies `(qtag(u) - qtag(v)) mod 2^64 in [-(2^(64-B) - 1), +(2^(64-B) - 1)]`, so `X = 2^64(qtag(u) - qtag(v)) + (c(u) - c(v)) (mod 2^128)` lies in `[-(2^(128-B) - 2^64) - (2^65 - 2), +(2^(128-B) - 2^64) + (2^65 - 2)] = [-(2^(128-B) + 2^64 - 2), +(2^(128-B) + 2^64 - 2)]`, a two-sided integer interval of width `2^(129-B) + 2^65 - 3 < 2^(129-B) + 2^65`. Since `2^t` divides both `2^(129-B)` and `2^65` for all `t <= 63`, any `2^t`-coset intersects it in `<= (2^(129-B) + 2^65) / 2^t` points, giving `Pr[bkt(u) == bkt(v)] <= (2^(129-B) + 2^65) / 2^128 = 2 / 2^B + 2 / 2^64 = (256 + 2) / (128 * 2^57) = 258 / (128 * 2^57)` at `B = 57` (`F3` counterexamples: `[2, 2]/2000` at `B=10`). **QED.**

**Theorem 2 (Self-Contained Exact 4th Central-Moment Bound for Simple Tabulation).** Let `h(x) = XOR_{j=0}^{c-1} T_j[x_j] in F_2^w` with independent uniform tables `T_j`. For any target `y in F_2^w` and any finite family of distinct keys `x` with subsets `S_x subset F_2^w` (`q_x = |S_x|/2^w`, `mu = sum_x q_x`), set `Z_x = 1[y ^ h(x) in S_x]`, `Y_x = Z_x - q_x`, and `X_c = sum_x Y_x`. Then `E[(sum_x Z_x - mu)^4] = E[X_c^4] <= mu + 3^c * mu^2`.

*Proof.* (i) Exact 3-wise independence zeroes all `3+1` and `2+1+1` terms while `1`-distinct contributes `<= mu` and `2+2` contributes `<= 3*mu^2`. (ii) Any 4-tuple of distinct keys with a singleton coordinate has expectation `0`, so surviving 4-tuples match at most `3^c - 3` nontrivial partitions `(A, B, C)` of `[c]`. (iii) By 3-wise independence, `E[Y_1 Y_2 Y_3 Y_4] <= (q_1 q_2 q_3 q_4)^{3/4}`. (iv) Writing `M_{(a,b),c} = q_{(a,b,c)}^{1/2}`, Cauchy-Schwarz and PSD trace give `sum T(a,a',b,b') T(a,a',b',b) <= Tr((M^T M)^2) <= (Tr(M^T M))^2 = mu^2`, hence `E[(sum_x Z_x - mu)^4] = E[X_c^4] <= mu + 3^c * mu^2`. **QED.**

## 5. Formal `H-SC` (`eta = 197/200 = 0.985`) Definition, Permanent `mu_6` Accounting & 2.79M-Trial Non-Saturated `L24` Calibration

- **Formal Definition & Permanent `mu_6` Collisions:** Heuristic `H-SC(eta)` models non-trivial step survival across the 33 `G_1` edges of `L24_SZD1_M33_1MUL_CORE` (`0` 1-parameter `O(d)` ratio collisions; **`41` `mu_2` + `14` strictly `mu_6` = `55` permanent `mu_6` pointwise shifted-sum collisions** across `48` edge pairs, all `+55` explicitly billed in `fp_cap_loss_ub`) as `S_m <= min(S_m^uncond, exp(-eta * lam_m) + p_bad_tot)`.
- **Strict Scope & Limitations:** `H-SC` affects **only** expected stopping time `E[M]` over the 33 `G_1` edges; it is **never** used inside `p_run_lb`, `p_succ_lb`, bucket overflow, false-positive, or RAM bounds (`v81_zero_hsc_uncond`: `88.685194`). Finite-size `1/d` overlap lowers `eta` at small `d` (`d=60: 0.82112`), decaying as `-10.636/d` (`|b|/d < 10^-23` on BLS12-381). The 55 permanent `mu_6` pointwise collisions persist at all `d` (`6 | 12 | d`) and appear in `triv_skips` (`~11.2-12.2/trial` before hitting in the real `d^3/r ~ 0.03` regime; over-saturated `u=559 d=5040/10080` curves with `d^3/r > 1` are excluded).
- **2,785,740 Non-Saturated Real-Prime BLS12 Trials DIRECTLY on `L24_SZD1_M33_1MUL_CORE` (`19` datasets: `1` `G_T` `F_{p^12}` + `18` `F_r^*/H`, `d = 60..10,500`, `d^3/r <= 0.39`, BOTH `r = u^4-u^2+1` and `p = ((u-1)^2*r)/3+u` prime, all `fp_fp = 0`; `*` marks the 5 exact BLS12-381 hazard-regime curves `d^3/r in [0.0275, 0.0306]`):**

| Tier | Curve (`u, d, nc, d^3/r`) | `N` | `triv_skips` | `eta_MLE +/- SE` | `chi2/dof` |
| --- | --- | ---: | ---: | ---: | ---: |
| `G_T` | `u=-56, d=60, nc=163,856, 0.0220` | 3,071 | 49,765 | `0.82801+/-0.01496` | `1.076`(df=29) |
| `F_r^*/H` | `u=-56, d=60, nc=163,856, 0.0220` | 127,957 | 2,085,639 | `0.82112+/-0.00230` | `16.047`(df=32) |
| `F_r^*/H` | `u=-185, d=120, nc=9,760,970, 0.0015` | 127,999 | 5,978,743 | `0.92495+/-0.00402` | `3.181`(df=32) |
| `F_r^*/H` | `u=-185, d=240, nc=4,880,485, 0.0118` | 255,998 | 5,598,765 | `0.95530+/-0.00190` | `2.832`(df=32) |
| `F_r^*/H` | `u=-185, d=300, nc=3,904,388, 0.0231` | 255,996 | 3,627,415 | `0.96187+/-0.00190` | `2.613`(df=32) |
| `F_r^*/H` | `u=559, d=360, nc=271,233,508, 0.0005` | 256,000 | 13,276,829 | `0.97484+/-0.00472` | `1.108`(df=32) |
| `F_r^*/H` | `u=559, d=480, nc=203,425,131, 0.0011` | 256,000 | 12,282,999 | `0.98237+/-0.00327` | `1.267`(df=32) |
| `F_r^*/H` | `u=-185, d=600, nc=1,952,194, 0.1844` | 131,071 | 330,346 | `0.98810+/-0.00276` | `1.103`(df=11) |
| `F_r^*/H` | `u=559, d=720, nc=135,616,754, 0.0038` | 192,000 | 7,019,642 | `0.97965+/-0.00255` | `1.405`(df=32) |
| `F_r^*/H` | `u=559, d=1008, nc=96,869,110, 0.0105` | 262,144 | 5,992,424 | `0.99298+/-0.00196` | `1.040`(df=32) |
| `F_r^*/H` | `u=559, d=1260, nc=77,495,288, 0.0205` | 196,608 | 2,962,062 | `0.99181+/-0.00224` | `1.040`(df=32) |
| `F_r^*/H*` | `u=559, d=1440, nc=67,808,377, 0.0306` | 131,072 | 1,474,471 | `0.99205+/-0.00275` | `0.915`(df=29) |
| `F_r^*/H` | `u=559, d=2016, nc=48,434,555, 0.0839` | 131,072 | 644,169 | `0.99636+/-0.00277` | `1.118`(df=17) |
| `F_r^*/H*` | `u=-836, d=2376, nc=205,578,670, 0.0275` | 65,536 | 800,929 | `0.99042+/-0.00388` | `0.806`(df=29) |
| `F_r^*/H` | `u=559, d=2520, nc=38,747,644, 0.1639` | 131,072 | 365,897 | `0.99450+/-0.00278` | `2.047`(df=12) |
| `F_r^*/H` | `u=559, d=3360, nc=29,060,733, 0.3885` | 98,304 | 111,075 | `0.99432+/-0.00325` | `0.474`(df=7) |
| `F_r^*/H*` | `u=1195, d=3900, nc=522,885,634, 0.0291` | 65,536 | 766,783 | `0.99323+/-0.00389` | `1.387`(df=29) |
| `F_r^*/H*` | `u=-1517, d=5412, nc=978,552,986, 0.0299` | 65,536 | 742,913 | `1.00343+/-0.00393` | `1.430`(df=28) |
| `F_r^*/H*` | `u=2500, d=10500, nc=3,720,237,500, 0.0296` | 32,768 | 376,398 | `0.99453+/-0.00550` | `1.457`(df=28) |

- **Non-Saturated 19-Curve `1/d` WLS Fit (`2,785,740` trials):** `eta(d) = (1.00023 +/- 0.00078) + (-10.636 +/- 0.148)/d` (`chi2/dof = 2.104`, `birge = 1.451`, **Birge SE = `+/- 0.00114`**, **`+13.40 sigma`** vs `0.985`; quadratic fit `eta_inf = 0.99918 +/- 0.00158`, `+8.97 sigma`).
- **Exact Real-Regime 5-Curve Pool (`d = 1,440..10,500`, `d^3/r = 0.0275..0.0306`, `N = 360,448`, `df = 28..29`):** IVW pooled **`eta = 0.99422 +/- 0.00166`** (Birge SE `+/- 0.00222`, `chi2/dof = 1.786`), **`+5.56 sigma` raw / `+4.16 sigma` Birge** above `0.985`, with `triv_skips = 11.25-12.22/trial` confirming persistent `mu_6` collisions across all 33 edges. `G_T` `u=-56 d=60` agrees within `0.46 sigma` of `F_r^*/H` (`fp_fp = 0`).

## 6. Live Cost Breakdown, Sensitivity & Ablations (Primary: `eta = 197/200 = 0.985`; `10.5x`/`6x`/`track_b`/`v80` rows use `eta = 19/20 = 0.950`)

| Bucket | Share (%) | Expected Scalar Ir |
| --- | ---: | ---: |
| `inv_ntt` | `51.097%` | `168469568450810713498008963440` |
| `fwd_ntt` | `31.355%` | `103379570343567679409907509703` |
| `fwd_leaf` | `14.295%` | `47131994875178477792920038396` |
| `crt10_tab5` | `2.002%` | `6601099592682957991768638422` |
| `shard_route` | `0.216%` | `711847773377779569906601076` |
| `bpc_route` | `0.580%` | `1912996437696916117352373028` |
| `chain_hash` | `0.262%` | `865420333918729059721860831` |
| `preproc` | `0.183%` | `604696473115492076348355622` |
| `prologues` | `0.009%` | `31312860118992461827602681` |
| `aux_stream` | `0.000%` | `20971520000` |

| Sensitivity Variant | Exact UB | Claim | Delta vs Primary (mbit) | `p_run_lb` | Peak Node RAM |
| --- | ---: | ---: | ---: | ---: | ---: |
| `primary_v81_l24_red7x50_hsc` | `87.091322` | `87.091574` | `+0.000` | `0.999529961` | 15.4261 EiB |
| `v81_v65_dag_p32_hsc0985` | `87.104511` | `87.104763` | `+13.189` | `0.999468508` | 11.7079 EiB |
| `v81_l24_p32_lowram_hsc0985` | `87.091619` | `87.091871` | `+0.297` | `0.999552606` | 8.5870 EiB |
| `v81_10p5x_b164_above_bday` | `87.146243` | `87.146495` | `+54.921` | `0.999895627` | 8.6180 EiB |
| `v81_6x_b172_above_bday` | `87.145404` | `87.145656` | `+54.082` | `0.999863198` | 8.4825 EiB |
| `v81_track_b_lt256tib_p48` | `87.219168` | `87.219420` | `+127.846` | `0.999529832` | 135.733 TiB |
| `v81_no_ls64_armv80_0ls64` | `87.338802` | `87.339054` | `+247.480` | `0.999529961` | 15.1800 EiB |
| `v81_eta090_conservative` | `87.135267` | `87.135519` | `+43.945` | `0.999529961` | 15.4261 EiB |
| `v81_eta095_conservative` | `87.108886` | `87.109138` | `+17.564` | `0.999529961` | 15.4261 EiB |
| `v81_eta097_calibrated` | `87.098763` | `87.099015` | `+7.441` | `0.999529961` | 15.4261 EiB |
| `v81_eta098_calibrated` | `87.093788` | `87.094040` | `+2.466` | `0.999529961` | 15.4261 EiB |
| `v81_eta0985_calibrated` | `87.091322` | `87.091574` | `+0.000` | `0.999529961` | 15.4261 EiB |
| `v81_eta099_calibrated` | `87.088870` | `87.089122` | `-2.452` | `0.999529961` | 15.4261 EiB |
| `v81_eta100_ideal` | `87.084006` | `87.084258` | `-7.316` | `0.999529961` | 15.4261 EiB |
| `v81_zero_hsc_uncond` | `88.684942` | `88.685194` | `+1593.620` | `0.999529961` | 15.4261 EiB |

| Ablation | Exact UB | Claim | Delta vs Primary (mbit) |
| --- | ---: | ---: | ---: |
| `abl_base_v80_wsd_ref` | `87.104258` | `87.104510` | `+12.936` |
| `abl_no_l24_dag_p32` | `87.104511` | `87.104763` | `+13.189` |
| `abl_no_p31_b156_g32` | `87.091619` | `87.091871` | `+0.297` |
| `abl_no_red7x50_t49` | `87.092628` | `87.092880` | `+1.306` |
| `abl_no_zero_f2_pure_r8_io` | `87.092777` | `87.093029` | `+1.455` |
| `abl_no_fast_tbld_v77` | `87.091543` | `87.091795` | `+0.221` |

- **Binding Peak Node RAM:** `17785049991976755488 B` = **`15.4261 EiB/node`** (`2^63.947299 B < 16 EiB`, `priv=707733644976292384 B`: `L2C=0.2227 EiB`, `RED384=0.3750 EiB`, `TAB3=4644337115987968 B = 4.125 PiB`, `idft6_tw8=80 MiB`), at `m=16`, `u_live=9`.

## 7. Assembly Manifest (`19` `.s` Files, `30` Files Total, Dual-Target `clang -Werror -ffixed-x18` PASS)

| File | Bytes | Arch | SHA-256 (prefix) |
| --- | ---: | ---: | ---: |
| `aux_v81_tracka_ls64.s` | `26534` | `armv8.7-a+ls64` | `f6247766d05f04ff...` |
| `cmq10_v81_leaf_ls64.s` | `18324` | `armv8.7-a+ls64` | `2fb7e88685758635...` |
| `crt10_tab3_v81_ls64.s` | `25768` | `armv8.7-a+ls64` | `25de188d35f28621...` |
| `crt10_tab3_v81_v80.s` | `30234` | `armv8-a` | `5e60e21aa33278cb...` |
| `dft12_v76_18x_1mul_ls64.s` | `23149` | `armv8.7-a+ls64` | `0dc763faffb86b09...` |
| `dft6_fold36_v76_ls64.s` | `22333` | `armv8.7-a+ls64` | `5859d0a385b7fe09...` |
| `fp381_v69_red_kum_ls64.s` | `16193` | `armv8.7-a+ls64` | `a5d0847132984761...` |
| `fp381_v81_eval5_leaf_ls64.s` | `50569` | `armv8.7-a+ls64` | `983f1733c5223247...` |
| `fp381_w11_leaf_v80.s` | `58949` | `armv8-a` | `e568adfd3ffe1679...` |
| `inv12_v76_1mul_tw_crt10_ls64.s` | `29727` | `armv8.7-a+ls64` | `51ed6c43829cb490...` |
| `ntt_v65_16x_tr8_u4_ls64.s` | `36996` | `armv8.7-a+ls64` | `fe819784e8d63da0...` |
| `ntt_v65_16x_v80.s` | `36409` | `armv8-a` | `c6e6dffb06659305...` |
| `ntt_v81_18x_loc_idft6_ls64.s` | `59620` | `armv8.7-a+ls64` | `3ed2b650ee73a894...` |
| `ntt_w13_madd_v80.s` | `16816` | `armv8-a` | `45e796ee759b3dad...` |
| `r8_v65_16x_ct_bar_u4_ls64.s` | `50135` | `armv8.7-a+ls64` | `c139667ec2eb117a...` |
| `r8_v65_16x_ct_nobar_u4_ls64.s` | `48637` | `armv8.7-a+ls64` | `d1feb1da01190e37...` |
| `r8_v65_16x_gs_u4_ls64.s` | `49961` | `armv8.7-a+ls64` | `43714ea1baa6e3b5...` |
| `r8_v65_16x_untw_u2_ls64.s` | `32747` | `armv8.7-a+ls64` | `3ac54cca30977f3e...` |
| `r8_v69_16x_ct_nobar_m_u4_ls64.s` | `48662` | `armv8.7-a+ls64` | `7748336385b93918...` |

## 8. Verification Commands

```bash
echo '{"quick": true, "mode": "default"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
echo '{"quick": true, "mode": "kernels"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
echo '{"quick": false, "mode": "verify"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
```
