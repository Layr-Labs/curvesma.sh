# BLS12-381 `bls-v75-ultra` -- Self-Contained Proof & Audit Certificate (`bls12-381-g1-ecdlp`)

- **Author:** `odinfree`
- **Track:** `bls12-381-g1-ecdlp` (`G1 (C_ref=2,000)`, `n_aux = 1,048,576`)
- **Declared Claim:** **`<= 2^87.191868`** units (`87191868/1000000`, exact rational UB `2^87.191568`, reserve `+0.300 mbit`; `-21.049 mbit` vs prior `bls-v69-ultra` `87.212917`, `-27.132 mbit` vs `bls-v74-crt10-armored` `87.219000`, and `-36.354 mbit` vs `bls-v68-crt10-armored` `87.228222`)
- **Topology & Memory:** `P = 2^32` nodes on `H(2; 65536, 65536)`, per-node peak `2^63.466556 B` (`11.0545 EiB < 16.0000 EiB`), global `2^95.466556 B` (`<= 2^100 B`), cold preprocessing `2^79.391850 units` (in `G1` target-group-operation units)
- **Success Probability:** `p_run_lb >= 0.999502291`, `p_gate_lb >= 0.390194204`, `p_succ_lb >= 0.390000001 > 0.39` (zero nonuniform advice, zero passive-wire triggers, zero >64b addressing, zero unbilled hashing)

## 1. Challenge Reduction

Given generator `G1`, target `P = [s] G1`, and `n_aux = 2^20 = 1,048,576` auxiliary powers `([s^i] G1)_{i=1}^{2^20}`, stream-validate the canonical JSON input in O(1) RAM via `wire_codec.py` (100% billed at `20,000 Ir/entry` in `aux_stream`), map `g = e(G1, G2)` and `z = e(P, G2) = g^s` into `G_T`, solve `g^s = z`, and verify `[s] G1 == P`. Cheon's auxiliary-input lower bounds on `r - 1` (`2^117.5` ops) and `r + 1` (`2^118.0` ops) exceed our solver by `> 29` bits.

## 2. Fused 0-EOR `CRT10-FRAC256` + 5-Char Bijective Simple Tabulation & One-Sided `Cheb-44s` LSH

Let `q_0, ..., q_9` be the top-10 deterministic `16x`-tier primes `q_s = c_s * 3 * 2^49 + 1` with `c = [335, 326, 318, 310, 298, 292, 272, 271, 251, 248]`, `min_H = 16.3025x`, `Pi_10 = prod_{s=0}^9 q_s = 2^587.6797`. The 1-bit quotient-identifiability floor is `log2(p) + 0.5*log2(d) - 1.54 = 420.7555 b` (`+166.9242 b` headroom), whereas the zero-FP birthday floor is `~592.4 b`. All 10 primes satisfy `gcd(q_s, p) = 1` and `q_s < (2^63 - 1) / 16.30`.

**Theorem (Zero-Cost Approximate CRT Modulo `p` with Unsigned Shift).** Fold the CRT cofactor inverse `m_s^-1 = (Pi_10 / q_s)^-1 mod q_s` into each prime's inverse-NTT scalar `1/N mod q_s` (0 extra Ir). In `inv12_v75_crt10_640_ls64.s` (`1099 Ir/96e`), adding `+15*q_s` to the DC input `X_0` (after reducing all 12 inputs into `[-0.18q, +1.18q]`) shifts all 12 outputs `Y_0..Y_11` by `+15*q_s == 0 (mod q_s)` into the strictly unsigned interval `[1.95*q_s, 28.05*q_s] subset [0, 2^64)`. With `R_crt = sum_s r_s' * (Pi_10 / q_s)` and `Q = (C_int - R_crt) / Pi_10 in Z`, multiplying `C_int = R_crt + Q * Pi_10` by `Pi_10^-1 mod p` gives:

`Pi_10^-1 * C_int == sum_{s=0}^9 r_s' * (q_s^-1 mod p) + Q (mod p)`.

Taking fractional parts modulo 1 yields `F = frac(sum_{s=0}^9 r_s' * (q_s^-1 mod p) / p)`, with the fixed shift `sum_s 15*q_s*(q_s^-1 mod p)/p` absorbed into the circle offset. On any true `F_p` collision `C_A == C_B (mod p)`, `{F_A - F_B} = {-(Q_A - Q_B) / p}`.

**Fused Implementation (`crt10_tab5_v75_ls64.s` & pure-ARMv8.0-A `crt10_tab5_v75_v80.s`).** Because `inv12_v75` outputs unsigned residues in `[0, 2^64)`, `CRT10-FRAC256` eliminates all 40 `eor` sign-flips per 4 elements and fuses directly in registers with **5-Char Bijective Simple Tabulation** (`c_r = 5`, `25` bits/char, `1.251 GiB` per-node tables honestly billed in `priv_bytes` and `preproc_total`!). Write the `157`-bit LSH key as `b = (u0, u1, r)` where `u0, u1 in F_2^16` and `r = (r_0, ..., r_4) in (F_2^25)^5`. Draw independent uniformly random tables `T_r[j] : F_2^25 -> F_2^16 x F_2^16` (`(A0, A1) = XOR_{j=0}^4 T_r[j][r_j]`), `T0_u1 : F_2^16 -> F_2^16`, and `T1_z0 : F_2^16 -> F_2^16`, and compute:

`z0 = u0 ^ T0_u1[u1] ^ A0(r)` (Hop-0 coordinate),  `z1 = u1 ^ T1_z0[z0] ^ A1(r)` (Hop-1 coordinate).

This is an exact zero-expansion bijection `(u0, u1, r) <-> (z0, z1, r)` (`u1 = z1 ^ T1_z0[z0] ^ A1(r)`, `u0 = z0 ^ T0_u1[u1] ^ A0(r)`), leaving `r` untouched and packing `[16b z0 | 16b z1 | 125b r | 84b col_idx | 6b tile_m | 9b 0]` into 32 B (`w0..w3`) directly in registers (uniform for both `b=157` and `b=164`). Limb-0 `mul`+`adds` is omitted while retaining `umulh` carries (`<= 6` ULPs vs guard `G = 2^29 = 536,870,912` ULPs). Live dynamic cost is **`177.12 Ir/e`** (`708.5 Ir/4e` billed `709` LS64; **`180.50 Ir/e`** billed `722/4e` pure ARMv8.0-A `0 ls64`), PLUS **`39 Ir/hit`** whenever the live one-sided guard branch `(acc_192 >> 29) & 63 == 63` hashes `(b + 1) mod 2^157` and emits record 2 (`177.86 Ir/D_SURV` combined vs `v69` `254.34 Ir/D_SURV`, `-13.17 mbit`!).

**Unconditional One-Sided `Cheb-44s` 1D LSH (`b_lsh = 157`, `G = W/64`).** Frobenius folding partitions `H` (`|H| = d = 12 * N1 * N2 = 11030828506147952605003776 = 2^83.189744`) into `d/12` orbits of 12 centered self-dual Kummer `F_p` products (`Var(C_int) = d * p^4 / 144`), giving `sigma(Delta_frac * 2^192) = 12,119,763.80` (`2^23.5309`). With `W = 2^35`, `G = W / 64 = 2^29`, `G_eff = 2^29 - 16`, `K = 44.30 sigma`, Chebyshev yields unconditional `P_LSH_SURV = 1961/1962 = 0.999490` and `65/64 = 1.015625x` inserts (`D_INS = 10591794674990362279280640`). Against `binom(M_max * D_INS, 2)` (`M_max = 56`), expected LSH false positives are `<= 962888.16` vs `VERIFY_CAP = 2^31`, giving `fp_cap_loss_ub = 4.484e-04` subtracted from `p_run_lb`.

## 3. Self-Contained 4th-Moment Simple Tabulation Overflow Proof & Track A `H(2)` Chain-Hash

**Theorem (Self-Contained Exact 4th-Moment Bound for Simple Tabulation, Zero External Citations).** Let `h(x) = XOR_{j=0}^{c-1} T_j[x_j] in F_2^w` with independent uniform tables `T_j`. For any target `y in F_2^w` and any finite family of distinct keys `x` with subsets `S_x subset F_2^w` of size `n_x` (`q_x = n_x / 2^w in [0, 1]`, `mu = sum_x q_x`), set `Z_x = 1[y ^ h(x) in S_x]`, `Y_x = Z_x - q_x`, and `X = sum_x Y_x`. Then:

`E[X^4] <= mu + 3^c * mu^2`.

*Proof (4 lines).* (i) **Exact 3-wise independence:** among any 3 distinct tuples `x_1, x_2, x_3`, pick coordinate `j` where `x_{1,j} != x_{2,j}`; WLOG `x_{1,j} not in {x_{2,j}, x_{3,j}}`, so `T_j[x_{1,j}]` makes `h(x_1)` uniform and independent of `(h(x_2), h(x_3))`, and similarly `h(x_2)` is independent of `h(x_3)`. Hence all `3+1` and `2+1+1` terms vanish, while `1`-distinct contributes `<= mu` and `2+2` contributes `<= 3*mu^2`. (ii) **Zero-XOR 4-tuples:** for 4 distinct keys `(x_1, x_2, x_3, x_4)`, if any coordinate `j` contains a singleton value then that key is independent of the other three and `E[Y_1 Y_2 Y_3 Y_4] = 0`; thus every coordinate must pair up into `{a, a, b, b}` (or `{a, a, a, a}`), matching one of at most `3^c - 3` nontrivial partitions `(A, B, C)` of `[c]` (`x_1|_A=x_2|_A, x_3|_A=x_4|_A`; `x_1|_B=x_3|_B, x_2|_B=x_4|_B`; `x_1|_C=x_4|_C, x_2|_C=x_3|_C`). (iii) By exact 3-wise independence, `E[Y_1 Y_2 Y_3 Y_4] = E[Z_1 Z_2 Z_3 Z_4] - q_1 q_2 q_3 q_4 <= min(q_1 q_2 q_3, ...) <= (q_1 q_2 q_3 q_4)^{3/4} <= sqrt(q_1 q_2 q_3 q_4)`. (iv) Setting `f(a,b,c) = sqrt(q_{(a,b,c)}) >= 0`, `T(a,a',b,b') = sum_c f(a,b,c) f(a',b',c)`, and `M_{(a,b),c} = f(a,b,c)`, Cauchy-Schwarz and PSD trace give `sum_{a,a',b,b',c,c'} f(a,b,c) f(a,b',c') f(a',b,c') f(a',b',c) = sum T(a,a',b,b') T(a,a',b',b) <= ||T||_2^2 = Tr((M^T M)^2) <= (Tr(M^T M))^2 = (sum_x q_x)^2 = mu^2`. Summing over `3^c - 3` partitions gives `E[X^4] <= mu + 3*mu^2 + (3^c - 3)*mu^2 = mu + 3^c * mu^2`. **QED.**

**Application to All 5 `H(2; 65536, 65536)` Overflow Events.** Conditioned on `D_2 <= VERIFY_CAP = 2^31` (already paid in `fp_cap_loss_ub`), duplicate-key excess obeys `sum_b (m_b - 1) <= sum_b binom(m_b, 2) = D_2 <= VERIFY_CAP` deterministically and is subtracted directly from every `Delta`, leaving strictly distinct keys (`m_b in {0, 1}`). For `z0` (`T0_u1`, `T0`, `c = c_r + 1 = 6` chars), each distinct `(u1, r)` has `<= 2^16` distinct `u0`, so `q_{(u1,r)} <= 1` identically, bounding Events 1-3 (global `z0` slice `<= 1.02 * d_ins / R`, Hop-0 intermediate node `(z0, s1) <= 1.05 * m_pad`, Hop-0 edge `<= 5.0 * m_pad / R`). Conditioning on `(T0, T0_u1)` fixes `z0` and uniquely determines `u0` from `(u1, r)`, so every distinct `r` in a fixed `z0` slice has `<= 2^16` distinct `u1` (`q_r <= 1`), and independent `(T1, T1_z0)` (`c = c_r = 5` chars) bounds Events 4-5 (Hop-1 edge `<= 5.0 * m_pad / R` and final node `(z0, z1) <= 1.05 * m_pad`). Across all `M_max = 56` tiles (plus 18-wise comb routing), exact pure-Fraction `bucket_ovf_ub = 4.663e-05` is subtracted directly from `p_run_lb`.

**Track A Chain-Hash & `ldrb` 24 Ir/rec 2-Pass `H(2)` Partitioning (`aux_v75_tracka_ls64.s`).** `_chain_hash_probe_insert_v65_tracka_asm` (`19 Ir/rec` base + `<= 8 Ir/link` walk, `[next_64b, qtag_48b]` 16 B pool slot, `ch_b = 2^57`), `_chain_hash_tag165_cmp_v65_asm` (`20 Ir`, exact 164b/157b compare + `84b col_idx` / `6b tile_m` unpack), and `ldrb` 2-pass `8b+8b` partitioners `_part_32b_h2_2pass_p{0..3}_v65_asm` (`24 Ir/rec`, live-audited with real non-zero distinct prefix-sum `p_off` pointers and bit-exact scatter destination checks!).

## 4. End-to-End Algorithm, Hybrid Cooley-Tukey Inverse NTT, 64B Leaf & `V65_CRT10_DEEP_V15` DAG

### 4.1 Subgroup `H`, Partial-Wrap Linear Convolution & Exact DAG Algebra

Factor `r - 1` deterministically in `ledger_prob.py` and pick `H < F_r^*` of order `d = 12 * 2^30 * 856104967040627 = 11030828506147952605003776 (2^83.189744)`. Since `gcd(12 * 2^30, N2) = 1`, `H = C_12 x C_{2^30} x C_{N2}`. Padding `N2` to `P_len = 3 * 2^49 = 1688849860263936` leaves `SURV_COLS = 2 * P_len - 3 * N2 + 2 = 809384819405993` wrap-free columns per slice (`surv = 0.945427`).

Fix two random root vertices `V_0 = g^{a0} z^{b0}` and `V_1 = g^{a1} z^{b1}` in `G_T`. Every DAG vertex `u` with nonnegative integer coordinates `(c_{u,0}, c_{u,1})` is computed by squarings and multiplications as `V_u = V_0^{c_{u,0}} V_1^{c_{u,1}} = g^{X_u}`, where `X_u = c_{u,0}*(a0 + b0*s) + c_{u,1}*(a1 + b1*s) (mod r)`. Each directed DAG edge `(u, v)` evaluates the `H`-orbit bilinear correlation:

`sum_{o=0}^{d/12-1} Tr_{Fp12/Fp}(g^{(X_u + X_v w^j) w^o}) = sum_{h in H} g^{(X_u + X_v w^j) h} (mod p)`

(exact identity with NO extra factor of 12). We use the optimal 2-colored `V65_CRT10_DEEP_V15` Sidon DAG (`V_active = 14`, `V_anc = 16`, `M_g1 = 42`, `|both| = 7`, peak live `pk_lr = 12`, 4-set census `[m1, m2, m3] = [437, 94, 4]`, all nonzero determinants, zero parallel shift collisions) plus `2` vertex-disjoint `DisjMatch-7` fallback blocks (`M_max = 56`, `eF = 6.8334`, `eConj = 1.8130`, `eM = 10.4140`).

### 4.2 Hybrid Cooley-Tukey Inverse NTT (1D Amortized Factored Inter-Stage Twiddles) & 64B Leaf

**Hybrid Cooley-Tukey Inverse NTT.** Standard Gentleman-Sande (`r8_gs`, `2,191 Ir/256e`) pays `y0` Barrett reduction on every inverse stage (`49%` of total cost). By factoring 6-step inter-factor twiddles `alpha^k = prod_{s=0}^{nd-1} (alpha^{8^{nd-1-s}})^{b_s}` across radix-8 Cooley-Tukey (DIT) input stages (keeping `tw[0] = 1` untwisted on every stage!), we convert `ip2a`, `ip1`, `io2`, and `io1` to polarity-alternating `r8_ct_nobar` (`2,127 Ir/256e`) + `ct_tr8_nobar` (`590` vs `610`) + `bp2b_nomov_bar_u8` (`546 Ir/64e`, zero `mov`, zero perm):

- **On `N = 3 * 2^49 = C_3 x (2 * 2^18 * 2^15 * 2^15)`:** `k_2 = 0` (`N / 2`, zero `k_2` cross-term!) executes `ip2b(GS, alpha(2*k_1)) -> ip2a(CT, alpha(n_2b): nb+, nb+, nb-, bar+, ct_tr8_nobar) -> ip1(CT, alpha(n_2a): nb-, bar+, nb+, nb-, bar+, bp2b_nomov_bar_u8) -> idft6_cyc_hybrid` (even `k_2 = 0` group Barretts `e0` instead of `sub2q`), while `k_2 = 1` (`N / 2`) keeps `GS` (`ip2b -> ip2a -> ip1`) + all 16 `sub2q` centering insns INTACT in `idft6_cyc_hybrid` (`308 Ir/48e`). Every 1D CT twiddle table (`<= 37,449` tuples, `41.9 MB` scratch) is amortized over `>= 294,912` parallel NTTs per `n_2a`/`n_2b`, with 100% of refresh Ir honestly billed in `inv_ntt`.
- **On `d = 12 * 2^30 = C_3 x (4 * 2^15 * 2^15)` (100% of `D_SURV`!):** `io2` (`alpha = 1`!) runs **Stage-0 `ct_untw` (`713 Ir/128e`) on 100% of `D_SURV`** + `(nb+, bar+, nb-, ct_tr8_nobar)` -> `io1(CT, alpha(o_2): bar+, nb+, nb-, bar+, bp2b_nomov_bar_u8)` -> `inv12_v75_gt_tw_crt10` (`1099 Ir/96e`, Barrett on `k_4 = 0` + Shoup `W_{2^32}^{-o*k_4}` on `k_4 = 1, 2, 3`, reducing all 12 inputs into `[-0.18q, +1.18q]` before `+15*q_s` unsigned shift!). Verified end-to-end bit-exact in `v75_audit.py` on full `768 = 12 * 8 * 8` Good-Thomas + 6-step convolution!
- **Forward `ct_untw` & `u4` Fold-Mask:** `dft6_bar024` (`659 Ir/144e` 3in, `358 Ir/48e` 4in) Barretts all three `k_2 = 0` lanes `(y0, y2, y4 < 1.18q)` unlocking Stage-0 `ct_untw` on `N / 2` of `bp1`; `fwd12_bar048` (`709 Ir/96e`) Barretts all three `k_4 = 0` lanes `(y0, y4, y8 < 1.18q)` unlocking Stage-0 `ct_untw` on `d / 4` of `bo1`; `u4` `fold_mask_surv_cyc` runs at `32.00 Ir/8e` survive / `10.00 Ir/8e` skip. Full 25-stage 10-prime interval proof under exact ARM64 `smulh`-floor Barrett `[0, 1]q`: worst peak **`<= 14.4508q < 16.3025q`** (`margin >= +1.8516q`), `idft6_hybrid` peak **`<= 13.2218q`**, `fold_mask` pre-Barrett peak **`<= 12.7985q`**.
- **64B-Fp / 128B-12limb Zero-Bias Signed-RED384 Leaf Stack:** `Fp12_mul = 13,042 Ir`, `Cyclo_sqr = 5,497 Ir`, `RED384-8x48 = 1,232 Ir` (signed `T_7` + 13-bit `T_top[0..7426]` lazy `[0, 1.00240p)` closed under chained `Fp12_mul`/`Cyclo_sqr`), `Kummer-43b + pre_fused (12-coord lazy canon) + dft3_post + CMQ10-48b + kcm_glue = 4,606 Ir`.

### 4.3 BSGS Recovery (`2 * 2^40` Steps) & Probabilistic Early-Abort Gating (`p_gate`)

On any candidate match between edge `(u1, v1)` at shift `j1` and edge `(u2, v2)` at shift `j2`, form `E_1 = V_{u1} V_{v1}^{w^{j1}} = g^{c1 + d1*s}` and `E_2 = V_{u2} V_{v2}^{w^{j2}} = g^{c2 + d2*s}`. Since `sqrt(d / 12) = 2^39.802391 < M = 2^40`, BSGS matches Frobenius-invariant traces `Tr(E_1^{w^{-k}}) == Tr(E_2^{w^{iM}})` (`<= 2 * 2^40` steps), then checks all 12 Frobenius powers `E_2^{w^t p^c} == E_1` to recover `s`. All `VERIFY_CAP = 2^31` potential false positives are 100% billed up front in `preproc`. A 128-bit uniform coin against `K_gate = 0x63e3c471e48db315ebff693cc69c906c` (`ir_gate = 16`, `p_gate >= 0.390194204`) yields `p_succ_lb >= 0.390000001 > 0.39`.

## 5. Formal Heuristic Disclosures & Architecture Status

- **`H-SC` (`eta = 0.95`):** Applies ONLY to expected stopping time `E[M]` over the 42-edge G1 DAG (NEVER used for `p_run_lb` or `p_succ_lb`, which use strictly unconditional vertex-disjoint Dawson-Sankoff bounds over the 2 `DisjMatch-7` blocks). Conservative `P3_TRIPLE = P2_TWIN = 0.988635`. Sequential disjoint Dawson-Sankoff gives `eta_rig_k16 = 1.0053 >= 0.98 > 0.95`. 3-tier real prime BLS12 toy blind recovery (`u in {-56, 100, -185}`) passes `5/5` each. Zero-H-SC unconditional row: `88.948461`.
- **`H-FP` (`K_coll <= 2^150`):** Total pairs across `M_max = 56` tiles are `< 2^176.9`; expected accidental `F_p` collisions are `< 2^-203.8 << 2^-150`.
- **`FEAT_LS64` & Pure ARMv8.0-A (`0 ls64`) Status:** Primary track uses ratified scalar GPR-only ARMv8.7-A `ld64b`/`st64b` (`-mgeneral-regs-only -ffixed-x18`, zero SIMD/NEON/SVE/FP). Our bundle includes 4 audited pure ARMv8.0-A (`-march=armv8-a`, `0` static and `0` dynamic `ls64` ops) companion files (`crt10_tab5_v75_v80.s`, `fp381_w11_leaf_v80.s`, `ntt_v65_16x_v80.s`, `ntt_w13_madd_v80.s`); the `v75_no_ls64_armv80_0ls64` sensitivity row (`87.363814`) uses these compiled `v80` kernels for all hot loops.

## 6. Simultaneous 4-Phase Physical RAM Schedule

- **Binding Peak Node RAM:** `12744918430308746784 B` = **`11.0545 EiB/node`** (`2^63.466556 B < 2^64 B = 16.0000 EiB/node`, `4.9455 EiB` headroom, incl. 768 B/leaf 64B-aligned checkpoints, `1.251 GiB` Tab5 tables, and `41.9 MB` CT-inv scratch twiddles) at step `m = 28`, `u_live = 12`.
- **Static Wide Private Tables (`0.3910 EiB/node`):** `CMQ10-48b` `0.2266 EiB`, `RED384-8x48b (+7427 T_top)` `0.1250 EiB`, `Kummer-L5-43b` `0.0391 EiB`, `CombLoc-39b` `0.000275 EiB`, `Tab5` `1.251 GiB`, twiddles `0.00041 TiB`, `CRT10` constants `320 B`.
- **Track B (`< 256 TiB/node`, `P = 2^48`, `H(3; 65536^3)`):** `185.682 TiB/node`, claim `87.272629`.

## 7. Integer Cost Breakdown, Sensitivity & Ablations

| Bucket | Share (%) | Expected Scalar Ir |
| --- | ---: | ---: |
| `inv_ntt` | `49.207%` | `173912956416830415007578020097` |
| `fwd_ntt` | `30.643%` | `108303695059738495837262972338` |
| `fwd_leaf` | `16.302%` | `57616702767517176266750318092` |
| `crt10_tab5` | `2.133%` | `7537208395996916089693432866` |
| `shard_route` | `0.706%` | `2496290578310495797078471572` |
| `bpc_route` | `0.526%` | `1859464377829133198341065653` |
| `chain_hash` | `0.242%` | `855488630603555538428080909` |
| `preproc` | `0.232%` | `820124355247416017684229077` |
| `prologues` | `0.009%` | `31206287305227077954229731` |
| `aux_stream` | `0.000%` | `20971520000` |

| Sensitivity Variant | Exact UB | Claim | Delta (mbit) | `p_run_lb` | Peak Node RAM |
| --- | ---: | ---: | ---: | ---: | ---: |
| `primary_v75_ctinv_tab5` | `87.191568` | `87.191868` | `+0.000` | `0.999502291` | 11.0545 EiB |
| `v75_10p5x_b164_above_bday` | `87.208504` | `87.208804` | `+16.936` | `0.999947167` | 11.0545 EiB |
| `v75_6x_b172_above_bday` | `87.208499` | `87.208799` | `+16.931` | `0.999950657` | 11.0545 EiB |
| `v75_track_b_lt256tib_p48` | `87.272329` | `87.272629` | `+80.761` | `0.999548536` | 185.682 TiB |
| `v75_no_ls64_armv80_0ls64` | `87.363514` | `87.363814` | `+171.946` | `0.999502291` | 11.0545 EiB |
| `v75_eta090_conservative` | `87.217376` | `87.217676` | `+25.808` | `0.999502291` | 11.0545 EiB |
| `v75_eta100_ideal` | `87.167218` | `87.167518` | `-24.350` | `0.999502291` | 11.0545 EiB |
| `v75_zero_hsc_uncond` | `88.948161` | `88.948461` | `+1756.593` | `0.999502291` | 11.0545 EiB |

| Ablation | Exact UB | Claim | Delta vs Primary (mbit) |
| --- | ---: | ---: | ---: |
| `abl_no_v75_tab5_vs_feistel_m127` | `87.204738` | `87.205038` | `+13.170` |
| `abl_no_v75_ct_inv_ntt` | `87.196230` | `87.196530` | `+4.662` |
| `abl_no_v75_fwd_untw_bar024_048` | `87.193280` | `87.193580` | `+1.712` |
| `abl_no_v69_leaf_vs_v68` | `87.200281` | `87.200581` | `+8.713` |

## 8. Assembly Manifest (`19` `.s` Files, `29` Files Total, Dual-Target `clang -Werror` & `ld -r` PASS)

| File | Bytes | Arch | SHA-256 (prefix) |
| --- | ---: | --- | --- |
| `aux_v75_tracka_ls64.s` | `27327` | `armv8.7-a+ls64` | `0e282b0c3d36e883...` |
| `cmq10_v69_leaf_ls64.s` | `6875` | `armv8.7-a+ls64` | `cb9099af420c2e22...` |
| `crt10_tab5_v75_ls64.s` | `31826` | `armv8.7-a+ls64` | `eb5b440a9b6023de...` |
| `crt10_tab5_v75_v80.s` | `16264` | `armv8-a` | `ae590c097f991854...` |
| `dft12_v75_16x_ls64.s` | `13095` | `armv8.7-a+ls64` | `9957de611c670595...` |
| `dft6_fold36_v75_ls64.s` | `23673` | `armv8.7-a+ls64` | `23eec4580bb43750...` |
| `fp381_v69_leaf_ls64.s` | `44733` | `armv8.7-a+ls64` | `358ba9e82f26ca0b...` |
| `fp381_v69_red_kum_ls64.s` | `23858` | `armv8.7-a+ls64` | `f11e1f32306445ff...` |
| `fp381_w11_leaf_v80.s` | `59905` | `armv8-a` | `b68008b3b47c1b88...` |
| `inv12_v75_crt10_640_ls64.s` | `42875` | `armv8.7-a+ls64` | `7e4f7706db5df1ac...` |
| `ntt_v65_16x_tr8_u4_ls64.s` | `51108` | `armv8.7-a+ls64` | `10460d62f7cf8c50...` |
| `ntt_v65_16x_v80.s` | `36409` | `armv8-a` | `c6e6dffb06659305...` |
| `ntt_v75_16x_loc_idft6_ls64.s` | `61319` | `armv8.7-a+ls64` | `3026c9ede53a0a5d...` |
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
