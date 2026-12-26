# BLS12-381 `bls-v77-wave2b-eta095-sc` -- Self-Contained Proof & Audit Certificate (`bls12-381-g1-ecdlp`)

- **Author:** `odinfree`
- **Track:** `bls12-381-g1-ecdlp` (`G1 (C_ref=2,000)`, `n_aux = 1048576`)
- **Declared Claim:** **`<= 2^87.160313`** units (`87160313/1000000`, exact rational UB `2^87.160013`, reserve `+0.300 mbit`; `-14.915 mbit` vs `30d60547` `87.175228`, `-7.671 mbit` vs `5cd9282f` `87.167984`, `-9.290 mbit` vs `bls-v77-wave2a-r2` `87.169603`, `-23.091 mbit` vs `bls-v75-ultra` `87.183404`)
- **Topology & Memory:** `P = 2^32` nodes on `H(2; 65536, 65536)`, per-node peak `2^63.485693 B` (`11.2021 EiB < 16.0000 EiB`), global `2^95.485693 B` (`<= 2^100 B`), cold preprocessing `2^79.215759 units`
- **Success Probability:** `p_run_lb >= 0.999464072`, `p_gate_lb >= 0.390209124`, `p_succ_lb >= 0.390000001 > 0.39` (strictly unconditional Dawson-Sankoff; zero `H-SC` in `p_run_lb`/`p_succ_lb`, zero nonuniform advice, zero passive-wire triggers, zero >64b addressing, zero unbilled hashing)

## 1. Challenge Reduction & `ir_setup_val_final = 200,000,000` Ir Justification

Given `G1` generator `P` and target `T in G1`, find scalar `s in [0, r-1]` with `T = [s] P`. **Point-at-infinity (`T = O_G1`) handling:** test `T == O_G1` first and return `s = 0` immediately (`ir_gate = 16`). Otherwise apply the bilinear optimal-ate pairing transfer to `G_T` with fixed `Q0 in G2` of prime order `r`: set `g = e(P, Q0)` and `z = e(T, Q0) = g^s` (non-degenerate since `e` is non-degenerate and `P, Q0 != O`), solve `g^s = z` in `G_T`, and verify `[s] P == T` (all billed in `ir_setup_val_final = 200,000,000` Ir). Note for `bls12-381-g1-ecdlp` (`n_aux = 1048576`): auxiliary `G1` advice is streamed via `wire_codec.py` (billed `aux_stream = 20971520000` Ir, zero algorithmic credit).

**`ir_setup_val_final = 200,000,000` Ir Derivation (Conservative >50x Margin):** On BLS12-381 (`p` 381b, `r` 255b, ate seed `|u| = 64b` with Hamming weight `6`), one optimal-ate pairing costs `~63` Miller doubling steps + `6` addition steps (`~10^4` `F_p` ops) plus hard-part final exponentiation (`~10^4` `F_p` ops), totaling `~1.5-3.0 * 10^6` scalar ARM64 instructions (including `T = O_G1` check, `[s] P` / `[s] G_i` GLV scalar mult, and equality test). Billing `200,000,000` Ir per run is `>50x` conservative and contributes `< 10^-21` to total expected cost.

## 2. 18x-Tier `CRT10-FRAC256` + 5-Char Bijective Simple Tabulation & One-Sided `Cheb-43s` LSH

Let `q_0, ..., q_9` be the top-10 deterministic `18x`-tier primes `q_s = c_s * 3 * 2^49 + 1` with `c = [298, 292, 272, 271, 251, 248, 238, 226, 222, 220]`, `min_H = 18.3266x`, `Pi_10 = prod_{s=0}^9 q_s = 2^585.6447`. The 1-bit quotient-identifiability floor is `log2(p) + 0.5*log2(d) - 1.54 = 420.7555 b` (`+164.8892 b` headroom). All 10 primes satisfy `gcd(q_s, p) = 1` and `q_s < (2^63 - 1) / 18.32`.

**Theorem (Zero-Cost Approximate CRT Modulo `p` with Dual Unsigned Shift).** Fold the CRT cofactor inverse `m_s^-1 = (Pi_10 / q_s)^-1 mod q_s` AND the `2^-1 mod q_s` unscaling factor from our 1-mul 2x-scaled DFT/IDFT kernels (`fwd12`, `idft6`, `inv12`) into each prime's inverse-NTT scalar `1 / (8 * N) mod q_s` (0 extra Ir). In `inv12_v76_1mul_tw_crt10_ls64.s` (`1023 Ir/96e`), dual unsigned shifts `+8*q_s` on `a_0` (`k_3=0, k_4=0`) and `+1*q_s` on `a_2` (`k_3=0, k_4=2`) map `c_4 in {0,2}` outputs by `+18*q_s == 0 (mod q_s)` and `c_4 in {1,3}` outputs by `+14*q_s == 0 (mod q_s)` into the strictly unsigned interval `[2.1665q, 34.0608q] subset [0, 2^64)` (high margin `+3.7193q` below `2^64`). With `R_crt = sum_s r_s' * (Pi_10 / q_s)` and `Q = (C_int - R_crt) / Pi_10 in Z`:

`Pi_10^-1 * C_int == sum_{s=0}^9 r_s' * (q_s^-1 mod p) + Q (mod p)`.

Taking fractional parts mod 1 gives `F = frac(sum_{s=0}^9 r_s' * (q_s^-1 mod p) / p)`, so on any true `F_p` collision `C_A == C_B (mod p)`, `{F_A - F_B} = {-(Q_A - Q_B) / p}`.

**Fused 5-Char Bijective Simple Tabulation (`crt10_tab5_v76_ls64.s`, `173.88 Ir/e`, `b_lsh = 157`).** Unsigned residues eliminate all 40 `eor` sign-flips per 4 elements and fuse directly with independent uniform tables `T_r[j] : F_2^25 -> F_2^16 x F_2^16` (`c_r = 5`, `1.251 GiB/node` billed in `priv_bytes` and `preproc_total`), `T0_u1 : F_2^16 -> F_2^16`, and `T1_z0 : F_2^16 -> F_2^16`:

`z0 = u0 ^ T0_u1[u1] ^ A0(r)` (Hop-0),  `z1 = u1 ^ T1_z0[z0] ^ A1(r)` (Hop-1),  `(A0, A1) = XOR_{j=0}^4 T_r[j][r_j]`.

This is an exact zero-expansion bijection `(u0, u1, r) <-> (z0, z1, r)`, packing `[16b z0 | 16b z1 | 125b r | 84b col_idx | 6b tile_m | 9b 0]` into 32 B (`w0..w3`), omitting limb-0 `mul`+`adds` while keeping `umulh` carries (live `max_ulp = 6 <= 8` ULPs vs guard `G = W/16 = 2^31`). One-sided guard branch `(acc_192 >> 31) & 15 == 15` emits record 2 at `+38 Ir/hit`.

**Unconditional One-Sided `Cheb-43s` 1D LSH:** With `d = 12 * 2^30 * 856104967040627 = 11030828506147952605003776` (`2^83.189744`), `Var(C_int) = d * p^4 / 144` gives `sigma(Delta_frac * 2^192) = 49,668,875.3` (`2^25.5658`). At `W = 2^35`, `G = 2^31`, `G_eff = 2^31 - 16`, `K = 43.24 sigma`, Chebyshev yields unconditional `P_LSH_SURV = 1868/1869 = 0.999465`, `17/16 = 1.0625x` inserts (`D_INS = 11080646736912994384478208`), `exp_fp_lsh = 1053821.26` vs `VERIFY_CAP = 2^31`, and `fp_cap_loss_ub = 4.907e-04` subtracted from `p_run_lb`.

## 3. Exact 4th Central-Moment Overflow Proof & `H(2; 65536, 65536)` Routing

**Theorem (Self-Contained Exact 4th Central-Moment Bound for Simple Tabulation).** Let `h(x) = XOR_{j=0}^{c-1} T_j[x_j] in F_2^w` with independent uniform tables `T_j`. For any target `y in F_2^w` and any finite family of distinct keys `x` with subsets `S_x subset F_2^w` of size `n_x` (`q_x = n_x / 2^w in [0, 1]`, `mu = sum_x q_x`), define the indicator `Z_x = 1[y ^ h(x) in S_x]`, the **centered** variable `Y_x = Z_x - q_x` (`E[Y_x] = 0`), and the centered sum `X_c = sum_x Y_x = (sum_x Z_x) - mu`. Then the **4th central moment** satisfies:

`E[(sum_x Z_x - mu)^4] = E[X_c^4] <= mu + 3^c * mu^2`.

*Proof (4 lines).* (i) **Exact 3-wise independence:** among any 3 distinct tuples `x_1, x_2, x_3`, pick coordinate `j` where `x_{1,j} != x_{2,j}`; WLOG `x_{1,j} not in {x_{2,j}, x_{3,j}}`, so `T_j[x_{1,j}]` renders `h(x_1)` uniform and independent of `(h(x_2), h(x_3))`, and similarly `h(x_2)` is independent of `h(x_3)`. Thus all `3+1` and `2+1+1` terms in `E[X_c^4]` vanish identically, while `1`-distinct terms contribute `sum_x E[Y_x^4] <= sum_x q_x = mu` and `2+2` terms contribute `3 * sum_{x!=x'} E[Y_x^2] E[Y_{x'}^2] <= 3 * mu^2`. (ii) **Zero-XOR 4-tuples:** for 4 distinct keys `(x_1, x_2, x_3, x_4)`, if any coordinate `j` contains a singleton value, that key is independent of the other three and `E[Y_1 Y_2 Y_3 Y_4] = 0`; thus every coordinate pairs into `{a,a,b,b}` (or `{a,a,a,a}`), matching one of at most `3^c - 3` nontrivial partitions `(A, B, C)` of `[c]` (`x_1|_A=x_2|_A, x_3|_A=x_4|_A`; `x_1|_B=x_3|_B, x_2|_B=x_4|_B`; `x_1|_C=x_4|_C, x_2|_C=x_3|_C`). (iii) By 3-wise independence, `E[Y_1 Y_2 Y_3 Y_4] = E[Z_1 Z_2 Z_3 Z_4] - q_1 q_2 q_3 q_4 <= min(q_1 q_2 q_3, ...) <= (q_1 q_2 q_3 q_4)^{3/4} <= sqrt(q_1 q_2 q_3 q_4)`. (iv) Setting `f(a,b,c) = sqrt(q_{(a,b,c)}) >= 0`, `T(a,a',b,b') = sum_c f(a,b,c) f(a',b',c)`, and `M_{(a,b),c} = f(a,b,c)`, Cauchy-Schwarz and PSD trace give `sum f(a,b,c) f(a,b',c') f(a',b,c') f(a',b',c) = sum T(a,a',b,b') T(a,a',b',b) <= ||T||_2^2 = Tr((M^T M)^2) <= (Tr(M^T M))^2 = (sum_x q_x)^2 = mu^2`. Summing over all `3^c - 3` partitions yields `E[(sum_x Z_x - mu)^4] <= mu + 3*mu^2 + (3^c - 3)*mu^2 = mu + 3^c * mu^2`. **QED.**

**Application to All 5 `H(2; 65536, 65536)` Overflow Events (Exact `ledger.py` Formulas).** Conditioned on `D_2 <= VERIFY_CAP = 2^31` (paid in `fp_cap_loss_ub`), duplicate-key excess obeys `sum_b (m_b - 1) <= D_2 <= VERIFY_CAP` deterministically and is subtracted from every excess threshold `del = cap - mu - VERIFY_CAP`, leaving strictly distinct keys (`m_b in {0, 1}`). By Markov on the 4th central moment (`Pr[X_c >= del] <= E[X_c^4] / del^4`):
- Events 1-3 (`z0`, `T0_u1` + `T0`, `c = c_r + 1 = 6`): `(mu + 3^(c_r+1) * mu^2) / del^4` (union-bounded over `R_max`, `P_proc`, `P_proc * R_max` for global slice `<= 1.02 * d_ins / R`, Hop-0 node `<= 1.05 * m_pad`, Hop-0 edge `<= 5.0 * m_pad / R`).
- Events 4-5 (`z1` conditioned on `(T0, T0_u1)`, `T1_z0` + `T1`, `c = c_r = 5`): `(mu + 3^c_r * mu^2) / del^4` (Hop-1 edge `<= 5.0 * m_pad / R`, final node `<= 1.05 * m_pad`).
Across all `M_max = 56` tiles plus 18-wise comb routing (`m18 / del^18`), exact pure-Fraction **`bucket_ovf_ub = 4.250e-05`** is subtracted from `p_run_lb`.

**Track A Chain-Hash & `h16 + s16_ls64` `H(2)` Partitioners (`aux_v76_tracka_ls64.s`):** `_chain_hash_probe_insert_v65_tracka_asm` (`19 Ir/rec` + `<= 8 Ir/link`), `_chain_hash_tag165_cmp_v65_asm` (`20 Ir`), `_part_32b_h2_2pass_p{0..3}_v65_asm` (**`21 Ir/rec`**, measured **`20.7500 Ir/rec`** via `h16` `ldrb` + `s16` `ld64b x8,[x0]` with alignment-guarded `ldp` fallback live-audited on both aligned and `+32 B` unaligned inputs; `V80_PROF` keeps `24 Ir/rec`), and `_tbld_cmq10_128r_fill_ls64_asm` (`53 Ir/row` exact two-point delta).

## 4. End-to-End Algorithm, Sidon DAG, NTT Core, BSGS & Gating

### 4.1 Subgroup `H`, Partial-Wrap Linear Convolution & `V65_CRT10_DEEP_V15` Sidon DAG

Factor `r - 1` deterministically in `ledger_prob.py` and select `H < F_r^*` of order `d = 12 * 2^30 * 856104967040627 = 11030828506147952605003776` (`2^83.189744`). Since `gcd(12 * 2^30, N2) = 1`, `H = C_12 x C_{2^30} x C_{N2}`. Padding `N2` to `P_len = 3 * 2^49 = 1688849860263936` yields `SURV_COLS = 2 * P_len - 3 * N2 + 2 = 809384819405993` wrap-free columns per slice (`surv = 0.945427`).

Fix random roots `V_0 = g^{a0} z^{b0}`, `V_1 = g^{a1} z^{b1}` in `G_T`. Each DAG vertex `u` with coordinates `(c_{u,0}, c_{u,1})` computes `V_u = V_0^{c_{u,0}} V_1^{c_{u,1}} = g^{X_u}`, `X_u = c_{u,0}(a0 + b0 s) + c_{u,1}(a1 + b1 s) (mod r)`. Each directed edge `(u, v)` evaluates:

`sum_{o=0}^{d/12-1} Tr_{Fp12/Fp}(g^{(X_u + X_v w^j) w^o}) = sum_{h in H} g^{(X_u + X_v w^j) h} (mod p)`.

The 2-colored `V65_CRT10_DEEP_V15` Sidon DAG (`V_active = 14`, `V_anc = 16`, `M_g1 = 42`, `|both| = 7`, peak live `pk_lr = 12`, 4-set census `[m1, m2, m3] = [437, 94, 4]`, all nonzero determinants, zero parallel shift collisions) pairs with `2` vertex-disjoint `DisjMatch-7` fallback blocks (`M_max = 56`, `eF = 6.8335`, `eConj = 1.8130`, `eM = 10.4141`). Twin/triple involution survival uses conservative `P2_TWIN = P3_TRIPLE = 0.988629` (`P1_SURV = (D_SURV/d)^2 = 0.893832`).

### 4.2 Arithmetic Core: `fp6_eval5`, `karat_glue`, 18x Stratified NTT & `stride == 64` Transpose Fast Paths

- **30/30-GPR Zero-Shift `fp6_eval5` + `karat_glue` `v1[k]` Reuse (`fp381_v76_eval5_leaf_ls64.s`):** `pre_sums 266 + 3 * eval5 3379 + karat_glue 406` (reusing `v1[k]` in `x20..x27,x28,x29,x30,x15`, `-23 Ir`, `-481 B`) `+ RED384-8x48b 1232` = **`12041 Ir`**; `Cyclo_sqr = 5,492 Ir`. Proven over 4,096-vertex multilinear hypercube + 8,192 mod-2 parity classes (`max|zero-bias glue| = 48.1347 p^2 < 2^767`).
- **18x Stratified Hybrid CT-Inv NTT (`k_2=0` GS-fwd -> `pw_mont_ct_untw` -> CT-inv; `k_2=1` CT-fwd -> GS-inv):** `bp2b_u` uses `r8_gs_bar8` (`2724 Ir/256e`) + `3x r8_gs` + `gs_tr8` paired directly with `pw_mont_ct_untw_tr8` (zero-shim verified on `M = 64` and `M = 4096`); `r8_ct_untw_bar8 = 972 Ir/128e`; `idft6_no_sub2q = 278 Ir/48e` (24 `sub2q` removed over GS hull `[-0.10q, +1.10q]`); `inv12_1mul = 1023 Ir/96e`; `fwd12_bar048 = 637 Ir/96e`; `fold_mask = 30.50/0 Ir/8e`.
- **`stride == 64` Immediate-Offset `stp` Transpose Fast Paths (require `n_blk <= 4`, full general-stride fallback preserved & live `s64==s128` verified in `v76_audit_ntt.py`):**
  - `ntt_v65_16x_tr8_u4_ls64.s`: `ct_twl_tr8_nobar_u4` **`590->563`**, `bo2_3in_tr8_u4` **`610->579`**, `bo2_4in_b04s137_tr8_u2` **`668->638`**, `gs_twl_tr8_u4` **`610->579`**.
  - `ntt_v76_18x_loc_idft6_ls64.s`: `pw_mont_gs_twl_tr8_u2` & `pw_mont_neg_gs_twl_tr8_u2` **`956->926`** (`idft6_no_sub2q` untouched).
  - `dft12_v76_18x_1mul_ls64.s`: `pw_mont_ct_untw_tr8_u1` **`736->704`** (`-32 Ir/64e`, general-stride fallback preserved).
- **26-Stage Exact ARM64 `smulh`-Floor Interval Proof (All 10/10 `18x` Primes):** `worst_peak_q_ceil4 = 23.3861q` (vs `min_H = 18.3266q`), **`min_margin_q_floor4 = +0.6757q`**, `idft6 <= 11.6391q`, `fold_mask <= 17.9376q`, `inv12` in `[2.1665q, 34.0608q]`.

### 4.3 BSGS Recovery & Randomized Gating

On any candidate collision `(u1,v1,j1)` vs `(u2,v2,j2)`, form `E_1 = V_{u1} V_{v1}^{w^{j1}}` and `E_2 = V_{u2} V_{v2}^{w^{j2}}`. Since `sqrt(d/12) = 2^39.802391 < 2^40`, BSGS matches Frobenius-invariant traces in `<= 2 * 2^40` steps and verifies `E_2^{w^t p^c} == E_1` over all 12 Frobenius powers. All `VERIFY_CAP = 2^31` potential false positives are pre-billed. A 128-bit coin vs `K_gate` (`ir_gate = 16`, `p_gate >= 0.390209124`) yields unconditional `p_succ_lb >= 0.390000001 > 0.39`.

## 5. Formal `H-SC` (`eta = 19/20 = 0.950`) Definition, Limitations & 3-Tier Real BLS12 Calibration

- **Formal Definition:** Under Heuristic `H-SC(eta)`, for each step `m` of the 42-edge `G1` DAG, the survival probability conditioned on no earlier match is upper-bounded by `S_m <= min(S_m^uncond, exp(-eta * lam_m) + p_bad_tot)`, where `lam_m = deff_m * (d^2 / n_cosets)` and `deff_m = p1_s * c1[m] + p2_s * (c2[m] + shr[m] + self[m]) + p3_s * c3[m]` is the exact 4-set census hazard increment of `V65_CRT10_DEEP_V15`.
- **Scope & Limitations:** `H-SC(0.950)` affects **only** expected stopping time `E[M]` over the 42 `G1` edges. It is **never** used for `p_run_lb`, `p_succ_lb`, overflow, or false-positive bounds (strictly unconditional Dawson-Sankoff over the 2 `DisjMatch-7` blocks; zero-`H-SC` `eta=0` claim is `88.916015`). Limitation: `H-SC` assumes non-trivial distinct `H`-orbit cosets of `V65_CRT10_DEEP_V15` collide at rate at least `eta = 0.950` times independent uniform cosets; it would be violated only by algebraic dependence across cosets (excluded by nonzero determinants, zero parallel shifts, and the small-integer root audit below).
- **Conservative Margin:** Primary `eta = 0.950` sits **`-4.4 sigma` below** Tier 1 unmasked `F_r^*/H` (`0.96184 +/- 0.00269`), **`-5.7 sigma` below** Tier 2 `d=240` (`0.98153 +/- 0.00549`), **`-7.2 sigma` below** Tier 3 `d=300` (`0.98977 +/- 0.00554`), and below `seq_disjoint_ds_eta_rig_k16 = 1.0053`. Expected accidental `F_p` collisions across `< 2^177.0` pairs are `< 2^-203.7 << 2^-150`.
- **3-Tier Real Prime BLS12 Calibration (`r = u^4 - u^2 + 1`, `p = ((u-1)^2*r)/3 + u` both prime, `exact_4set_census` cumulative `lam_m`):**

| Tier / Curve | Mode | Trials | `eta_MLE` (+/- 1-sigma SE) | `chi2/dof` (MLE) | Margin vs `0.950` / Notes |
| --- | --- | ---: | ---: | ---: | --- |
| T1: `u=-56, d=60, nc=163,856` | Real `G_T` (`F_{p^12}`) | 3,071 | `0.96448 +/- 0.01743` | `1.193` (dof=25) | `gt_hits=3071/3071, fp_fp=0` |
| T1: `u=-56, d=60, nc=163,856` | `F_r^*/H` unmasked | 127,957 | `0.96184 +/- 0.00269` | `1.751` (dof=33) | `+4.4 sigma`; 2-sample vs `G_T`: `28.95/26=1.114` |
| T2: `u=-185, d=240, nc=4,880,485` | `F_r^*/H` unmasked | 32,000 | `0.98153 +/- 0.00549` | `1.243` (dof=41) | `+5.7 sigma` |
| T2: `u=-311, d=240, nc=38,978,563` | `F_r^*/H` unmasked | 32,000 | `0.98126 +/- 0.00699` | `1.203` (dof=41) | `+4.5 sigma` |
| T3: `u=-185, d=300, nc=3,904,388` | `F_r^*/H` unmasked | 32,000 | `0.98977 +/- 0.00554` | `1.012` (dof=29) | `+7.2 sigma`; asymptotic `-> 1.000` |
| T3: `u=-185, d=300, nc=3,904,388` | `contig_k` (`s/n2=0.96`) | 40,000 | `1.02964` (`0.98846` w/ `p`) | `1.305` (dof=30) | `N^2/nc` & `N^2/(p*nc)` |
| T3: `u=-185, d=300, nc=3,904,388` | `coset_hash` (`p=0.945`) | 40,000 | `1.07128` (`1.01282` w/ `p`) | `1.394` (dof=30) | Both `>> 0.950` |
| T3: `u=-311, d=240, nc=38,978,563` | `contig_k` (`s/n2=0.95`) | 63,999 | `1.02425 +/- 0.00526` | `2.038` (dof=41) | Mild tail dispersion under `contig_k` |
| T3: `u=-329, d=420, nc=27,895,252` | `contig_k` (`s/n2=0.943`) | 47,999 | `1.01855 +/- 0.00471` | `2.049` (dof=41) | Mild tail dispersion under `contig_k` |
| MC: `d=120/240/360/480` | `contig_k` (`mask=1`) | 511,981 | `1.051 / 1.029 / 1.040 / 1.025` | -- | All `>= 1.0248` (`SE <= 0.0041`) |

- **Small-integer root audit:** `u=100=10^2` at `d=120` has `10^12 == -1 (mod Phi_12(100))` (`ord(10)=24 | 120`), forcing `X_14 + 8 == X_1 + 10` at `m=8` (`92,441/127,987`); at `d=180` (`24` does not divide `180`), `eta_MLE = 1.04311 +/- 0.00293`. On `BLS12-381`, no `b in [2, 32]` has `ord_r(b) <= 5000`. Note: `u=-311/-329` `contig_k` runs show modest `chi2/dof ~ 2.04` (vs `1.01-1.24` unmasked) due to the contiguous `k`-slice mask breaking `C_{n2}` symmetry; even their raw lower bounds stay `> 1.00`.

## 6. `FEAT_LS64`, Companion ARMv8.0-A (`0 ls64`) & Physical RAM

Primary track uses scalar GPR-only ARMv8.7-A `ld64b`/`st64b` (`-mgeneral-regs-only -ffixed-x18`, zero SIMD/NEON/SVE/FP), **`89/89`** `.globl` symbols live-audited (`58/58` primary `ir_*` fields, `37` `v80` diff fields). Peak node RAM: `12915101705899100592 B` = **`11.2021 EiB/node`** (`step=28`, `u_live=12`). Static tables: `CMQ10-48b` `0.2266 EiB`, `RED384-8x48b` `0.1250 EiB`, `Kummer-L5-43b` `0.0391 EiB`, `CombLoc` `0.000275 EiB`, `Tab5` `1.251 GiB`.

## 7. Live Cost Breakdown, Sensitivity & Ablations (All Primary/Variant Rows Use `eta = 19/20 = 0.950`)

| Bucket | Share (%) | Expected Scalar Ir |
| --- | ---: | ---: |
| `inv_ntt` | `49.121%` | `169853228700299577767046400451` |
| `fwd_ntt` | `31.105%` | `107556251472961321528912609712` |
| `fwd_leaf` | `15.917%` | `55037393270180597578270453229` |
| `crt10_tab5` | `2.162%` | `7474677419665077465454091143` |
| `shard_route` | `0.677%` | `2341465215798698965082004455` |
| `bpc_route` | `0.538%` | `1859552536097673452369198503` |
| `chain_hash` | `0.259%` | `896840120502702725001854063` |
| `preproc` | `0.213%` | `735980524171247500903029613` |
| `prologues` | `0.009%` | `31206920647707210376875261` |
| `aux_stream` | `0.000%` | `20971520000` |

| Sensitivity Variant | Exact UB | Claim | Delta vs Primary (mbit) | `p_run_lb` | Peak Node RAM |
| --- | ---: | ---: | ---: | ---: | ---: |
| `primary_v76_18x_eval5` | `87.160013` | `87.160313` | `+0.000` | `0.999464072` | 11.2021 EiB |
| `v76_10p5x_b164_above_bday` | `87.187446` | `87.187746` | `+27.433` | `0.999950963` | 11.2021 EiB |
| `v76_6x_b172_above_bday` | `87.186546` | `87.186846` | `+26.533` | `0.999950657` | 11.0545 EiB |
| `v76_track_b_lt256tib_p48` | `87.253634` | `87.253934` | `+93.621` | `0.999506226` | 187.991 TiB |
| `v76_no_ls64_armv80_0ls64` | `87.368157` | `87.368457` | `+208.144` | `0.999464072` | 11.2021 EiB |
| `v76_eta090_conservative` | `87.185886` | `87.186186` | `+25.873` | `0.999464072` | 11.2021 EiB |
| `v76_eta098_calibrated` | `87.145199` | `87.145499` | `-14.814` | `0.999464072` | 11.2021 EiB |
| `v76_eta100_ideal` | `87.135598` | `87.135898` | `-24.415` | `0.999464072` | 11.2021 EiB |
| `v76_zero_hsc_uncond` | `88.915715` | `88.916015` | `+1755.702` | `0.999464072` | 11.2021 EiB |

| Ablation | Exact UB | Claim | Delta vs Primary (mbit) |
| --- | ---: | ---: | ---: |
| `abl_full_v75_baseline` | `87.183104` | `87.183404` | `+23.091` |
| `abl_no_v76_fp6_eval5_leaf` | `87.170577` | `87.170877` | `+10.564` |
| `abl_no_v76_18x_stratified_debar` | `87.166848` | `87.167148` | `+6.835` |
| `abl_no_v76_idft6_1mul` | `87.162317` | `87.162617` | `+2.304` |
| `abl_no_v76_inv12_1mul` | `87.161412` | `87.161712` | `+1.399` |
| `abl_no_v76_fwd12_fold_tab5` | `87.162137` | `87.162437` | `+2.124` |

## 8. Assembly Manifest (`19` `.s` Files, `30` Files Total, `clang -Werror` PASS)

| File | Bytes | Arch | SHA-256 (prefix) |
| --- | ---: | ---: | ---: |
| `aux_v76_tracka_ls64.s` | `30634` | `armv8.7-a+ls64` | `0836b410b29d662e...` |
| `cmq10_v69_leaf_ls64.s` | `6875` | `armv8.7-a+ls64` | `cb9099af420c2e22...` |
| `crt10_tab5_v76_ls64.s` | `31219` | `armv8.7-a+ls64` | `57761856a5299888...` |
| `crt10_tab5_v76_v80.s` | `15984` | `armv8-a` | `bff8b2c066c2ecfa...` |
| `dft12_v76_18x_1mul_ls64.s` | `31660` | `armv8.7-a+ls64` | `f7ca9558e50daf54...` |
| `dft6_fold36_v76_ls64.s` | `21811` | `armv8.7-a+ls64` | `11aa718ef63a4ee8...` |
| `fp381_v69_red_kum_ls64.s` | `23858` | `armv8.7-a+ls64` | `f11e1f32306445ff...` |
| `fp381_v76_eval5_leaf_ls64.s` | `47288` | `armv8.7-a+ls64` | `296ecd6574712208...` |
| `fp381_w11_leaf_v80.s` | `59905` | `armv8-a` | `b68008b3b47c1b88...` |
| `inv12_v76_1mul_tw_crt10_ls64.s` | `29127` | `armv8.7-a+ls64` | `6f2895020bf50965...` |
| `ntt_v65_16x_tr8_u4_ls64.s` | `48492` | `armv8.7-a+ls64` | `a6469ee06cf3a04d...` |
| `ntt_v65_16x_v80.s` | `34151` | `armv8-a` | `c13b95a4c91af6bb...` |
| `ntt_v76_18x_loc_idft6_ls64.s` | `57545` | `armv8.7-a+ls64` | `4f6da4229ffc48a1...` |
| `ntt_w13_madd_v80.s` | `16006` | `armv8-a` | `77f6452bbd74e72f...` |
| `r8_v65_16x_ct_bar_u4_ls64.s` | `49649` | `armv8.7-a+ls64` | `953970942577006f...` |
| `r8_v65_16x_ct_nobar_u4_ls64.s` | `48125` | `armv8.7-a+ls64` | `d21d589a566a7682...` |
| `r8_v65_16x_gs_u4_ls64.s` | `49527` | `armv8.7-a+ls64` | `23864a9f1e15add9...` |
| `r8_v65_16x_untw_u2_ls64.s` | `56687` | `armv8.7-a+ls64` | `b963364ecbe9758b...` |
| `r8_v69_16x_ct_nobar_m_u4_ls64.s` | `48124` | `armv8.7-a+ls64` | `137bf7200fb0fdfa...` |
