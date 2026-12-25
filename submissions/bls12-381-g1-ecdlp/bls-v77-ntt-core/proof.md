# BLS12-381 `bls-v77-ntt-core` -- Self-Contained Proof & Audit Certificate (`bls12-381-g1-ecdlp`)

- **Author:** `odinfree`
- **Track:** `bls12-381-g1-ecdlp` (`G1 (C_ref=2,000)`, `n_aux = 1,048,576`)
- **Declared Claim:** **`<= 2^87.167984`** units (`87167984/1000000`, exact rational UB `2^87.167684`, reserve `+0.300 mbit`; `-16.640 mbit` vs prior live `#1` `bls-v75-ultra` `87.191868`, `-37.689 mbit` vs `bls-v69-ultra` `87.212917`, and `-43.772 mbit` vs `bls-v74-crt10-armored` `87.219000`)
- **Topology & Memory:** `P = 2^32` nodes on `H(2; 65536, 65536)`, per-node peak `2^63.485693 B` (`11.2021 EiB < 16.0000 EiB`), global `2^95.485693 B` (`<= 2^100 B`), cold preprocessing `2^79.215759 units` (in `G1` target-group-operation units)
- **Success Probability:** `p_run_lb >= 0.999464072`, `p_gate_lb >= 0.390209124`, `p_succ_lb >= 0.390000001 > 0.39` (zero nonuniform advice, zero passive-wire triggers, zero >64b addressing, zero unbilled hashing)

## 1. Challenge Reduction

Given generator `G1`, target `P = [s] G1`, and `n_aux = 2^20 = 1,048,576` auxiliary powers `([s^i] G1)_{i=1}^{2^20}`, stream-validate the canonical JSON input in O(1) RAM via `wire_codec.py` (100% billed at `20,000 Ir/entry` in `aux_stream`), map `g = e(G1, G2)` and `z = e(P, G2) = g^s` into `G_T`, solve `g^s = z`, and verify `[s] G1 == P`. Cheon's auxiliary-input lower bounds on `r - 1` (`2^117.5` ops) and `r + 1` (`2^118.0` ops) exceed our solver by `> 29` bits.

## 2. 18x-Tier `CRT10-FRAC256` + 5-Char Bijective Simple Tabulation & One-Sided `Cheb-43s` LSH

Let `q_0, ..., q_9` be the top-10 deterministic `18x`-tier primes `q_s = c_s * 3 * 2^49 + 1` with `c = [298, 292, 272, 271, 251, 248, 238, 226, 222, 220]`, `min_H = 18.3266x`, `Pi_10 = prod_{s=0}^9 q_s = 2^585.6447`. The 1-bit quotient-identifiability floor is `log2(p) + 0.5*log2(d) - 1.54 = 420.7555 b` (`+164.8892 b` headroom), whereas the zero-FP birthday floor is `~592.4 b`. All 10 primes satisfy `gcd(q_s, p) = 1` and `q_s < (2^63 - 1) / 18.32`.

**Theorem (Zero-Cost Approximate CRT Modulo `p` with Dual Unsigned Shift).** Fold the CRT cofactor inverse `m_s^-1 = (Pi_10 / q_s)^-1 mod q_s` AND the `2^-1 mod q_s` unscaling factor from our 1-mul 2x-scaled DFT/IDFT kernels (`fwd12`, `idft6`, `inv12`) into each prime's inverse-NTT scalar `1 / (8 * N) mod q_s` (0 extra Ir). In `inv12_v76_1mul_tw_crt10_ls64.s` (`1023 Ir/96e`, `-76 Ir` vs `v75` `1099`), adding dual unsigned shifts `+8*q_s` on `a_0` (`k_3=0, k_4=0`) and `+1*q_s` on `a_2` (`k_3=0, k_4=2`) shifts `c_4 in {0, 2}` outputs by `+18*q_s == 0 (mod q_s)` and `c_4 in {1, 3}` outputs by `+14*q_s == 0 (mod q_s)` into the strictly unsigned interval `[2.1673*q_s, 34.0604*q_s] subset [0, 2^64)` (live measured `[10.10*q_s, 27.96*q_s]`, margin `>= +3.0835*q_s` below `2^64`). With `R_crt = sum_s r_s' * (Pi_10 / q_s)` and `Q = (C_int - R_crt) / Pi_10 in Z`, multiplying `C_int = R_crt + Q * Pi_10` by `Pi_10^-1 mod p` gives:

`Pi_10^-1 * C_int == sum_{s=0}^9 r_s' * (q_s^-1 mod p) + Q (mod p)`.

Taking fractional parts modulo 1 yields `F = frac(sum_{s=0}^9 r_s' * (q_s^-1 mod p) / p)`, with the fixed shift absorbed into the per-lane circle offset. On any true `F_p` collision `C_A == C_B (mod p)`, `{F_A - F_B} = {-(Q_A - Q_B) / p}`.

**Fused Implementation (`crt10_tab5_v76_ls64.s` & pure-ARMv8.0-A `crt10_tab5_v76_v80.s`).** Because `inv12_v76` outputs strictly unsigned residues in `[0, 2^64)`, `CRT10-FRAC256` eliminates all 40 `eor` sign-flips per 4 elements and fuses directly in registers with **5-Char Bijective Simple Tabulation** (`c_r = 5`, `25` bits/char, `1.251 GiB` per-node tables honestly billed in `priv_bytes` and `preproc_total`!). Using pre-biased `x27 = x1 + 256` (`ldp` signed range), pre-XORed `u0 ^ a0`, and `ubfx #31,#4; cmp #15` for `G = W/16`, we write the `157`-bit LSH key as `b = (u0, u1, r)` where `u0, u1 in F_2^16` and `r = (r_0, ..., r_4) in (F_2^25)^5`, draw independent uniformly random tables `T_r[j] : F_2^25 -> F_2^16 x F_2^16` (`(A0, A1) = XOR_{j=0}^4 T_r[j][r_j]`), `T0_u1 : F_2^16 -> F_2^16`, and `T1_z0 : F_2^16 -> F_2^16`, and compute:

`z0 = u0 ^ T0_u1[u1] ^ A0(r)` (Hop-0 coordinate),  `z1 = u1 ^ T1_z0[z0] ^ A1(r)` (Hop-1 coordinate).

This is an exact zero-expansion bijection `(u0, u1, r) <-> (z0, z1, r)`, packing `[16b z0 | 16b z1 | 125b r | 84b col_idx | 6b tile_m | 9b 0]` into 32 B (`w0..w3`) directly in registers (uniform for both `b=157` and `b=164`). Limb-0 `mul`+`adds` is omitted while retaining `umulh` carries (live `max_ulp = 6 <= 8` ULPs vs guard `G = 2^31 = 2,147,483,648` ULPs). Live dynamic cost is **`173.88 Ir/e`** (`695.5 Ir/4e` billed `696` LS64 vs `v75` `709`; **`177.75 Ir/e`** billed `711/4e` pure ARMv8.0-A `0 ls64`), PLUS **`38 Ir/hit`** (`-1 Ir` vs `v75` `39`) whenever the live one-sided guard branch `(acc_192 >> 31) & 15 == 15` hashes `(b + 1) mod 2^157` and emits record 2.

**Unconditional One-Sided `Cheb-43s` 1D LSH (`b_lsh = 157`, `G = W/16`).** Frobenius folding partitions `H` (`|H| = d = 12 * N1 * N2 = 11030828506147952605003776 = 2^83.189744`) into `d/12` orbits of 12 centered self-dual Kummer `F_p` products (`Var(C_int) = d * p^4 / 144`), giving `sigma(Delta_frac * 2^192) = 49,668,875.3` (`2^25.5658`) at `Pi_10 = 2^585.6447`. With `W = 2^35`, `G = W / 16 = 2^31`, `G_eff = 2^31 - 16`, `K = 43.24 sigma`, Chebyshev yields unconditional `P_LSH_SURV = 1868/1869 = 0.999465` and `17/16 = 1.0625x` inserts (`D_INS = 11080646736912994384478208`). Against `binom(M_max * D_INS, 2)` (`M_max = 56`), expected LSH false positives are `<= 1053821.26` vs `VERIFY_CAP = 2^31`, giving `fp_cap_loss_ub = 4.907e-04` subtracted from `p_run_lb`.

## 3. Self-Contained 4th-Moment Simple Tabulation Overflow Proof & Track A `H(2)` Chain-Hash

**Theorem (Self-Contained Exact 4th-Moment Bound for Simple Tabulation, Zero External Citations).** Let `h(x) = XOR_{j=0}^{c-1} T_j[x_j] in F_2^w` with independent uniform tables `T_j`. For any target `y in F_2^w` and any finite family of distinct keys `x` with subsets `S_x subset F_2^w` of size `n_x` (`q_x = n_x / 2^w in [0, 1]`, `mu = sum_x q_x`), set `Z_x = 1[y ^ h(x) in S_x]`, `Y_x = Z_x - q_x`, and `X = sum_x Y_x`. Then:

`E[X^4] <= mu + 3^c * mu^2`.

*Proof (4 lines).* (i) **Exact 3-wise independence:** among any 3 distinct tuples `x_1, x_2, x_3`, pick coordinate `j` where `x_{1,j} != x_{2,j}`; WLOG `x_{1,j} not in {x_{2,j}, x_{3,j}}`, so `T_j[x_{1,j}]` makes `h(x_1)` uniform and independent of `(h(x_2), h(x_3))`, and similarly `h(x_2)` is independent of `h(x_3)`. Hence all `3+1` and `2+1+1` terms vanish, while `1`-distinct contributes `<= mu` and `2+2` contributes `<= 3*mu^2`. (ii) **Zero-XOR 4-tuples:** for 4 distinct keys `(x_1, x_2, x_3, x_4)`, if any coordinate `j` contains a singleton value then that key is independent of the other three and `E[Y_1 Y_2 Y_3 Y_4] = 0`; thus every coordinate must pair up into `{a, a, b, b}` (or `{a, a, a, a}`), matching one of at most `3^c - 3` nontrivial partitions `(A, B, C)` of `[c]` (`x_1|_A=x_2|_A, x_3|_A=x_4|_A`; `x_1|_B=x_3|_B, x_2|_B=x_4|_B`; `x_1|_C=x_4|_C, x_2|_C=x_3|_C`). (iii) By exact 3-wise independence, `E[Y_1 Y_2 Y_3 Y_4] = E[Z_1 Z_2 Z_3 Z_4] - q_1 q_2 q_3 q_4 <= min(q_1 q_2 q_3, ...) <= (q_1 q_2 q_3 q_4)^{3/4} <= sqrt(q_1 q_2 q_3 q_4)`. (iv) Setting `f(a,b,c) = sqrt(q_{(a,b,c)}) >= 0`, `T(a,a',b,b') = sum_c f(a,b,c) f(a',b',c)`, and `M_{(a,b),c} = f(a,b,c)`, Cauchy-Schwarz and PSD trace give `sum_{a,a',b,b',c,c'} f(a,b,c) f(a,b',c') f(a',b,c') f(a',b',c) = sum T(a,a',b,b') T(a,a',b',b) <= ||T||_2^2 = Tr((M^T M)^2) <= (Tr(M^T M))^2 = (sum_x q_x)^2 = mu^2`. Summing over `3^c - 3` partitions gives `E[X^4] <= mu + 3*mu^2 + (3^c - 3)*mu^2 = mu + 3^c * mu^2`. **QED.**

**Application to All 5 `H(2; 65536, 65536)` Overflow Events.** Conditioned on `D_2 <= VERIFY_CAP = 2^31` (already paid in `fp_cap_loss_ub`), duplicate-key excess obeys `sum_b (m_b - 1) <= sum_b binom(m_b, 2) = D_2 <= VERIFY_CAP` deterministically and is subtracted directly from every `Delta`, leaving strictly distinct keys (`m_b in {0, 1}`). For `z0` (`T0_u1`, `T0`, `c = c_r + 1 = 6` chars), each distinct `(u1, r)` has `<= 2^16` distinct `u0`, so `q_{(u1,r)} <= 1` identically, bounding Events 1-3 (global `z0` slice `<= 1.02 * d_ins / R`, Hop-0 intermediate node `(z0, s1) <= 1.05 * m_pad`, Hop-0 edge `<= 5.0 * m_pad / R`). Conditioning on `(T0, T0_u1)` fixes `z0` and uniquely determines `u0` from `(u1, r)`, so every distinct `r` in a fixed `z0` slice has `<= 2^16` distinct `u1` (`q_r <= 1`), and independent `(T1, T1_z0)` (`c = c_r = 5` chars) bounds Events 4-5 (Hop-1 edge `<= 5.0 * m_pad / R` and final node `(z0, z1) <= 1.05 * m_pad`). Across all `M_max = 56` tiles (plus 18-wise comb routing), exact pure-Fraction `bucket_ovf_ub = 4.250e-05` is subtracted directly from `p_run_lb`.

**Track A Chain-Hash, `ldrb` 24 Ir/rec 2-Pass `H(2)` Partitioning & Exact 10-Prime `53 Ir/row` CMQ10 Table Builder (`aux_v76_tracka_ls64.s`).** `_chain_hash_probe_insert_v65_tracka_asm` (`19 Ir/rec` base + `<= 8 Ir/link` walk, `[next_64b, qtag_48b]` 16 B pool slot, `ch_b = 2^57`), `_chain_hash_tag165_cmp_v65_asm` (`20 Ir`, exact 164b/157b compare + `84b col_idx` / `6b tile_m` unpack), `ldrb` 2-pass `8b+8b` partitioners `_part_32b_h2_2pass_p{0..3}_v65_asm` (`24 Ir/rec`, live-audited with real non-zero distinct prefix-sum `p_off` pointers and bit-exact scatter destination checks!), and exact 10-prime looped `_tbld_cmq10_128r_fill_ls64_asm` (`53 Ir/row` exact two-point delta, zero audit slop, bit-exact across all 10 `18x` primes on both positive and negative-`p` halves!).

## 4. End-to-End Algorithm, Zero-Shift `fp6_eval5` Leaf, 18x Stratified Hybrid CT-Inv NTT & Sidon DAG

### 4.1 Subgroup `H`, Partial-Wrap Linear Convolution & Exact DAG Algebra

Factor `r - 1` deterministically in `ledger_prob.py` and pick `H < F_r^*` of order `d = 12 * 2^30 * 856104967040627 = 11030828506147952605003776 (2^83.189744)`. Since `gcd(12 * 2^30, N2) = 1`, `H = C_12 x C_{2^30} x C_{N2}`. Padding `N2` to `P_len = 3 * 2^49 = 1688849860263936` leaves `SURV_COLS = 2 * P_len - 3 * N2 + 2 = 809384819405993` wrap-free columns per slice (`surv = 0.945427`).

Fix two random root vertices `V_0 = g^{a0} z^{b0}` and `V_1 = g^{a1} z^{b1}` in `G_T`. Every DAG vertex `u` with nonnegative integer coordinates `(c_{u,0}, c_{u,1})` is computed by squarings and multiplications as `V_u = V_0^{c_{u,0}} V_1^{c_{u,1}} = g^{X_u}`, where `X_u = c_{u,0}*(a0 + b0*s) + c_{u,1}*(a1 + b1*s) (mod r)`. Each directed DAG edge `(u, v)` evaluates the `H`-orbit bilinear correlation:

`sum_{o=0}^{d/12-1} Tr_{Fp12/Fp}(g^{(X_u + X_v w^j) w^o}) = sum_{h in H} g^{(X_u + X_v w^j) h} (mod p)`

(exact identity with NO extra factor of 12). We use the optimal 2-colored `V65_CRT10_DEEP_V15` Sidon DAG (`V_active = 14`, `V_anc = 16`, `M_g1 = 42`, `|both| = 7`, peak live `pk_lr = 12`, 4-set census `[m1, m2, m3] = [437, 94, 4]`, all nonzero determinants, zero parallel shift collisions) plus `2` vertex-disjoint `DisjMatch-7` fallback blocks (`M_max = 56`, `eF = 6.8335`, `eConj = 1.8130`, `eM = 10.4141`).

### 4.2 30/30-GPR Zero-Shift `fp6_eval5` Leaf & 18x Stratified 1-Mul Hybrid CT-Inverse NTT

- **30/30-GPR Zero-Shift `{0, 1, -1, u, inf}` 5-`F_{p^2}`-Mul `F_{p^6}` Leaf (`fp381_v76_eval5_leaf_ls64.s`):** Replaces `v75`'s 6-`F_{p^2}`-mul `fp6_karat_nobias` (`3,740 Ir`) with 5-point Toom-3 evaluation at `{0, 1, -1, u, inf}` (`_fp381_fp6_eval5_v76_ls64_asm`, **`3379 Ir`**, `-361 Ir` x3!) using `ld64b x20 + ld64b x10` across all 30 allocatable GPRs (`x18` strictly untouched), `ld64b`-reloaded `m0`, and `_fp381_fp12_pre_sums_modp_v76_ls64_asm` (`266 Ir` worst-case on all-zero corner, branch-selected `st64b` reducing `a_0+a_1` into `[0, p + 2^373 - 1]`). Proven by exact integer 4,096-vertex multilinear hypercube enumeration + 8,192-class mod-2 parity verification (`v76_audit.py`): `max(x0+x1) = 9.0145*p < 2^384`, `max|inter| = 48.1540*p^2`, `max|zero-bias glue| = 48.1347*p^2 < 48.4577*p^2 = 2^767` with **ZERO interpolation re-centering shifts**, chaining seamlessly into `RED384-8x48b` (`1232 Ir`). Net `Fp12_mul`: **`12064 Ir`** vs `v75` `13,042 Ir` (**`-978 Ir = -7.50%`**); `Cyclo_sqr` dynamically 64B-aligns both scratch frames (`and sp,x10,#-64`, live-audited across all four AAPCS64 `SP % 64 in {0, 16, 32, 48}` phases and chained lazy `g_gt^4`!) at **`5492 Ir`** (`-5 Ir` vs `v75` `5,497 Ir`).
- **18x-Tier Per-Prime Stratified CT De-Barretting & `bp2b_nomov_nobar_u8`:** Because `r8_ct_nobar` (`2,127 Ir/256e = 2.7695 Ir/(e*b)`) beats `r8_ct_bar` (`2,195 Ir/256e`) and `R16_CT` (`2.8047 Ir/(e*b)`), switching to `18x` primes (`H in [18.3266x .. 24.8242x]`) allows DP-optimal per-prime de-Barretting across `bo1/bo2/bp1/bp2a/bp2b/ip2a/ip1/io2/io1` (`V76_18X_PRIME_SCHEDS`, 1-for-1 shared between `ledger.py` billing and `v76_audit_ntt.py` interval proof!) plus zero-Barrett `_ntt60_v76_18x_bp2b_nomov_nobar_u8_ls64_asm` (`530 Ir/64e` vs `546`, `-16 Ir`).
- **1-Mul 2x-Scaled `idft6_hybrid` + `inv12_tw` + `fwd12_bar048` + 4x Contiguous `fold_mask`:** All three small-radix DFTs replace the `-1/2` / `-3/2` Shoup multiply with 3-op 2x-scaled integer arithmetic (absorbing `2^-1 mod q_s` at 0 Ir into the inverse NTT scalar!):
  - `_ntt60_v76_18x_idft6_1mul_hybrid_u2_ls64_asm` (**`286 Ir/48e`** vs `v75` `308`, `-22 Ir`): `k_2=0` uses `bar_pos(s_e) + bar_neg(X_0)` (`neg` + `madd`), while `k_2=1` **retains ALL 16 `sub2q` centering insns INTACT** (live extremal max `6.180q`).
  - `_ntt60_v76_18x_inv12_1mul_tw_crt10_aosoa8_640_ls64_asm` (**`1023 Ir/96e`** vs `v75` `1099`, `-76 Ir`): dual-shift unsigned `(+8q on a0, +1q on a2 at k3=0)`.
  - `_ntt60_v76_18x_fwd12_1mul_bar048_soa8_ls64_asm` (**`637 Ir/96e`** vs `v75` `709`, `-72 Ir`): self-dual 6+6 split-radix 1-mul 2x-scaled `bar048` (`CMQ10` worst-case `[0, 1]q` inputs peak at **`12.5333q`**).
  - `_ntt60_v76_18x_fold_mask_surv_cyc_soa8_ls64_asm` (**`30.50/0 Ir/8e`** billed `31/0` vs `v75` `32/10`): 4x-unrolled over the contiguous surviving slice `[0, SURV_COLS)`, zero dispatch on wrapped columns.
- **Full 26-Stage 10-Prime Exact ARM64 `smulh`-Floor Interval Proof (`v76_audit_ntt.py`, Zero Stage Bypasses):** Chains exact instruction-level transfer functions across ALL 26 stages (`CMQ10 -> fwd12 -> bo1 -> bo2_3in/4in_b04s137 -> dft6_3in/4in_bar024 [conservative odd-lane hull <= 13.1499q] -> bp1 -> bp2a -> bp2b -> pw_mont -> ip2b -> ip2a/ip1 [CT k_2=0 & GS k_2=1] -> idft6 -> fold_mask -> io2 -> io1 -> inv12`) with zero hardcoded intervals and **`min_margin_q_floor4 >= +1.2511q`** across all 10/10 `18x` primes (`idft6 <= 19.8136q`, `fold_mask <= 15.5193q`, `inv12` unsigned in `[2.1673q, 34.0604q]`). Verified end-to-end bit-exact on `dft6_3in/4in`, `768 = 12 * 8 * 8`, AND `3072 = 6 * 8 * 8 * 8` Hybrid CT/GS cyclic convolutions!

### 4.3 BSGS Recovery (`2 * 2^40` Steps) & Probabilistic Early-Abort Gating (`p_gate`)

On any candidate match between edge `(u1, v1)` at shift `j1` and edge `(u2, v2)` at shift `j2`, form `E_1 = V_{u1} V_{v1}^{w^{j1}} = g^{c1 + d1*s}` and `E_2 = V_{u2} V_{v2}^{w^{j2}} = g^{c2 + d2*s}`. Since `sqrt(d / 12) = 2^39.802391 < M = 2^40`, BSGS matches Frobenius-invariant traces `Tr(E_1^{w^{-k}}) == Tr(E_2^{w^{iM}})` (`<= 2 * 2^40` steps), then checks all 12 Frobenius powers `E_2^{w^t p^c} == E_1` to recover `s`. All `VERIFY_CAP = 2^31` potential false positives are 100% billed up front in `preproc`. A 128-bit uniform coin against `K_gate = 0x63e4bec58fc2ef262966a1f76dc88743` (`ir_gate = 16`, `p_gate >= 0.390209124`) yields `p_succ_lb >= 0.390000001 > 0.39`.

## 5. Formal Heuristic Disclosures & Architecture Status

- **`H-SC` (`eta = 0.95`):** Applies ONLY to expected stopping time `E[M]` over the 42-edge G1 DAG (NEVER used for `p_run_lb` or `p_succ_lb`, which use strictly unconditional vertex-disjoint Dawson-Sankoff bounds over the 2 `DisjMatch-7` blocks). Conservative `P3_TRIPLE = P2_TWIN = 0.988635`. Sequential disjoint Dawson-Sankoff gives `eta_rig_k16 = 1.0053 >= 0.98 > 0.95`. 3-tier multi-scale `d`-scaling calibration on real prime BLS12 toy curves (`u in {-56, 100, -185}`, `d in {48, 60}`, exact RMS ratio + blind scalar recovery) passes `5/5` each. Zero-H-SC unconditional row: `88.933664`.
- **`H-FP` (`K_coll <= 2^150`):** Total pairs across `M_max = 56` tiles are `< 2^177.0`; expected accidental `F_p` collisions are `< 2^-203.7 << 2^-150`.
- **`FEAT_LS64` & Pure ARMv8.0-A (`0 ls64`) Status:** Primary track uses ratified scalar GPR-only ARMv8.7-A `ld64b`/`st64b` (`-mgeneral-regs-only -ffixed-x18`, zero SIMD/NEON/SVE/FP), live-audited across all `86/86` exported `.globl` symbols under legal AAPCS64 `SP % 64 == 48`. Our bundle includes 4 audited pure ARMv8.0-A (`-march=armv8-a`, `0` static and `0` dynamic `ls64` ops) companion files (`crt10_tab5_v76_v80.s`, `fp381_w11_leaf_v80.s`, `ntt_v65_16x_v80.s`, `ntt_w13_madd_v80.s`); all `27/27` shipped `v80` leaf, `CRT10-Tab5`, `CMQ10`, and NTT hot-loop symbols are live-emulated with zero slop in `v76_audit*.py`, while the 6 small auxiliary copy/table-build `v80` fields (`< 1.5%` of `v80` cost) are audited against exact `live_ls64_ir + 3 * live_ls64_ops` (`4x ldp/stp` replacement) for the `v76_no_ls64_armv80_0ls64` sensitivity row (`87.369432`).

## 6. Simultaneous 4-Phase Physical RAM Schedule

- **Binding Peak Node RAM:** `12915101705899100592 B` = **`11.2021 EiB/node`** (`2^63.485693 B < 2^64 B = 16.0000 EiB/node`, `4.7979 EiB` headroom, incl. 768 B/leaf 64B-aligned checkpoints, `1.251 GiB` Tab5 tables, and `41.9 MB` CT-inv scratch twiddles) at step `m = 28`, `u_live = 12`.
- **Static Wide Private Tables (`0.3910 EiB/node`):** `CMQ10-48b` `0.2266 EiB`, `RED384-8x48b (+7427 T_top)` `0.1250 EiB`, `Kummer-L5-43b` `0.0391 EiB`, `CombLoc-39b` `0.000275 EiB`, `Tab5` `1.251 GiB`, twiddles `0.00041 TiB`, `CRT10` constants `320 B`.
- **Track B (`< 256 TiB/node`, `P = 2^48`, `H(3; 65536^3)`):** `187.991 TiB/node`, claim `87.262777`.

## 7. Integer Cost Breakdown, Sensitivity & Ablations

| Bucket | Share (%) | Expected Scalar Ir |
| --- | ---: | ---: |
| `inv_ntt` | `49.417%` | `172782251344601762353425551420` |
| `fwd_ntt` | `30.819%` | `107891012245102971414584631437` |
| `fwd_leaf` | `15.849%` | `55096486114241929058736907762` |
| `crt10_tab5` | `2.150%` | `7474677419665077465454091143` |
| `shard_route` | `0.751%` | `2611634279160087307206851123` |
| `bpc_route` | `0.535%` | `1859552536097673452369198503` |
| `chain_hash` | `0.258%` | `896840120502702725001854063` |
| `preproc` | `0.212%` | `736421541681340364458633986` |
| `prologues` | `0.009%` | `31207770027299064034627541` |
| `aux_stream` | `0.000%` | `20971520000` |

| Sensitivity Variant | Exact UB | Claim | Delta (mbit) | `p_run_lb` | Peak Node RAM |
| --- | ---: | ---: | ---: | ---: | ---: |
| `primary_v76_18x_eval5` | `87.167684` | `87.167984` | `+0.000` | `0.999464072` | 11.2021 EiB |
| `v76_10p5x_b164_above_bday` | `87.196520` | `87.196820` | `+21.592` | `0.999950963` | 11.2021 EiB |
| `v76_6x_b172_above_bday` | `87.195577` | `87.195877` | `+20.649` | `0.999950657` | 11.0545 EiB |
| `v76_track_b_lt256tib_p48` | `87.262477` | `87.262777` | `+87.549` | `0.999506226` | 187.991 TiB |
| `v76_no_ls64_armv80_0ls64` | `87.369132` | `87.369432` | `+194.204` | `0.999464072` | 11.2021 EiB |
| `v76_eta090_conservative` | `87.200882` | `87.201182` | `+25.954` | `0.999464072` | 11.2021 EiB |
| `v76_eta100_ideal` | `87.150438` | `87.150738` | `-24.490` | `0.999464072` | 11.2021 EiB |
| `v76_zero_hsc_uncond` | `88.933364` | `88.933664` | `+1758.436` | `0.999464072` | 11.2021 EiB |

| Ablation | Exact UB | Claim | Delta vs Primary (mbit) |
| --- | ---: | ---: | ---: |
| `abl_full_v75_baseline` | `87.191568` | `87.191868` | `+23.884` |
| `abl_no_v77_tr8_s64` | `87.174928` | `87.175228` | `+7.244` |
| `abl_no_v76_fp6_eval5_leaf` | `87.178193` | `87.178493` | `+10.509` |
| `abl_no_v76_18x_stratified_debar` | `87.168778` | `87.169078` | `+1.094` |
| `abl_no_v76_idft6_1mul` | `87.169365` | `87.169665` | `+1.681` |
| `abl_no_v76_inv12_1mul` | `87.169076` | `87.169376` | `+1.392` |
| `abl_no_v76_fwd12_fold_tab5` | `87.169797` | `87.170097` | `+2.113` |

- **V77 Stride-64 Immediate-Offset `tr8` / `pw_mont` Transpose (`ntt_v65_16x_tr8_u4_ls64.s`, `ntt_v76_18x_loc_idft6_ls64.s`):** When `stride == 64` (8x8 AoSoA8 transpose tiles), replaces the 7 serial `add x16` pointer steps per 8e with immediate-offset `stp [x27, #64..#448]` and drops redundant `ldr x17, [sp, #168]` inside `bo2_3in`/`bo2_4in`/`gs_tr8`/`pw_mont` loops while keeping a 100% general-stride fallback (`cmp stride, #64; b.ne L_gens`) for arbitrary `stride != 64`: `ct_twl_tr8_nobar_u4` `590 -> 563` (`-27`), `bo2_3in_tr8_u4` `610 -> 579` (`-31`), `bo2_4in_b04s137_tr8_u2` `668 -> 638` (`-30`), `gs_twl_tr8_u4` `610 -> 579` (`-31`), and `pw_mont(_neg)_gs_twl_tr8_u2` `956 -> 926` (`-30`).

## 8. Assembly Manifest (`19` `.s` Files, `30` Files Total, Dual-Target `clang -Werror` & `ld -r` PASS)

| File | Bytes | Arch | SHA-256 (prefix) |
| --- | ---: | ---: | ---: |
| `aux_v76_tracka_ls64.s` | `27246` | `armv8.7-a+ls64` | `235904d05ca7eed1...` |
| `cmq10_v69_leaf_ls64.s` | `6875` | `armv8.7-a+ls64` | `cb9099af420c2e22...` |
| `crt10_tab5_v76_ls64.s` | `31219` | `armv8.7-a+ls64` | `57761856a5299888...` |
| `crt10_tab5_v76_v80.s` | `15984` | `armv8-a` | `bff8b2c066c2ecfa...` |
| `dft12_v76_18x_1mul_ls64.s` | `11995` | `armv8.7-a+ls64` | `be0ec1fb2ab347c1...` |
| `dft6_fold36_v76_ls64.s` | `22629` | `armv8.7-a+ls64` | `2735a8e58699614c...` |
| `fp381_v69_red_kum_ls64.s` | `23858` | `armv8.7-a+ls64` | `f11e1f32306445ff...` |
| `fp381_v76_eval5_leaf_ls64.s` | `47769` | `armv8.7-a+ls64` | `8ef81119f8712e4e...` |
| `fp381_w11_leaf_v80.s` | `59905` | `armv8-a` | `b68008b3b47c1b88...` |
| `inv12_v76_1mul_tw_crt10_ls64.s` | `29763` | `armv8.7-a+ls64` | `1100bd8103b34047...` |
| `ntt_v65_16x_tr8_u4_ls64.s` | `50799` | `armv8.7-a+ls64` | `97a1823f1a24506d...` |
| `ntt_v65_16x_v80.s` | `36409` | `armv8-a` | `c6e6dffb06659305...` |
| `ntt_v76_18x_loc_idft6_ls64.s` | `60500` | `armv8.7-a+ls64` | `0c7b970256794455...` |
| `ntt_w13_madd_v80.s` | `16816` | `armv8-a` | `45e796ee759b3dad...` |
| `r8_v65_16x_ct_bar_u4_ls64.s` | `50135` | `armv8.7-a+ls64` | `c139667ec2eb117a...` |
| `r8_v65_16x_ct_nobar_u4_ls64.s` | `48637` | `armv8.7-a+ls64` | `d1feb1da01190e37...` |
| `r8_v65_16x_gs_u4_ls64.s` | `49961` | `armv8.7-a+ls64` | `43714ea1baa6e3b5...` |
| `r8_v65_16x_untw_u2_ls64.s` | `48062` | `armv8.7-a+ls64` | `7a5f1e0ccc599145...` |
| `r8_v69_16x_ct_nobar_m_u4_ls64.s` | `48662` | `armv8.7-a+ls64` | `7748336385b93918...` |

## 9. Verification

```bash
echo '{"quick": true, "mode": "default"}' | PYTHONDONTWRITEBYTECODE=1 python3 evidence.py
echo '{"quick": false, "mode": "verify"}' | PYTHONDONTWRITEBYTECODE=1 python3 evidence.py
```
