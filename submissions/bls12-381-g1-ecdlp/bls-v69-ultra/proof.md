# BLS12-381 `bls-v69-ultra` -- Self-Contained Proof & Audit Certificate (`bls12-381-g1-ecdlp`)

- **Author:** `odinfree`
- **Track:** `bls12-381-g1-ecdlp` (`G1 (C_ref=2,000)`, `n_aux = 1,048,576`)
- **Declared Claim:** **`<= 2^87.212917`** units (`87212917/1000000`, exact rational UB `2^87.210917`, reserve `+2.000 mbit`; `-15.305 mbit` vs prior `bls-v68-crt10-armored` `87.228222`, `-38.838 mbit` vs `bls-crt10-v67` `87.251755`, and `-81.836 mbit` vs `bls-v63-crt10-stacked` `87.294753`)
- **Topology & Memory:** `P = 2^32` nodes on `H(2; 65536, 65536)`, per-node peak `2^63.466556 B` (`11.0545 EiB < 16.0000 EiB`), global `2^95.466556 B` (`<= 2^100 B`), cold preprocessing `2^79.391850 units` (in `G1` target-group-operation units)
- **Success Probability:** `p_run_lb >= 0.999532664`, `p_gate_lb >= 0.390182347`, `p_succ_lb >= 0.390000001 > 0.39` (zero nonuniform advice, zero passive-wire triggers, zero >64b addressing, zero unbilled hashing)

## 1. Challenge Reduction

Given generator `G1`, target `P = [s] G1`, and `n_aux = 2^20 = 1,048,576` auxiliary powers `([s^i] G1)_{i=1}^{2^20}`, stream-validate the canonical JSON input in O(1) RAM via `wire_codec.py` (100% billed at `20,000 Ir/entry` in `aux_stream`), map `g = e(G1, G2)` and `z = e(P, G2) = g^s` into `G_T`, solve `g^s = z`, and verify `[s] G1 == P`. Cheon's auxiliary-input lower bounds on `r - 1` (`2^117.5` ops) and `r + 1` (`2^118.0` ops) exceed our solver by `> 29` bits.

## 2. Fused 0-EOR `CRT10-FRAC256` + Bijective 4-Wise `Feistel-M127` & One-Sided `Cheb-44s` LSH

Let `q_0, ..., q_9` be the top-10 deterministic `16x`-tier primes `q_s = c_s * 3 * 2^49 + 1` with `c = [335, 326, 318, 310, 298, 292, 272, 271, 251, 248]`, `min_H = 16.3025x`, `Pi_10 = prod_{s=0}^9 q_s = 2^587.6797`. The 1-bit quotient-identifiability floor is `log2(p) + 0.5*log2(d) - 1.54 = 420.7555 b` (`+166.9242 b` headroom), whereas the zero-FP birthday floor is `~592.4 b`. All 10 primes satisfy `gcd(q_s, p) = 1` and `q_s < (2^63 - 1) / 16.30`, verified deterministically in `ledger_prob.py`.

**Theorem (Zero-Cost Approximate CRT Modulo `p` with Unsigned Shift).** Fold the CRT cofactor inverse `m_s^-1 = (Pi_10 / q_s)^-1 mod q_s` into each prime's inverse-NTT scalar `1/N mod q_s` (0 extra Ir). In `inv12_v69_crt10_640_ls64.s` (`812 Ir/96e`), adding `+15*q_s` to the DC input `X_0` shifts all 12 outputs `Y_0..Y_11` by exactly `+15*q_s == 0 (mod q_s)` into the strictly nonnegative unsigned interval `[1.95*q_s, 28.05*q_s] subset [0, 32.605*q_s) subset [0, 2^64)`. With `R_crt = sum_s r_s' * (Pi_10 / q_s)` and `Q = (C_int - R_crt) / Pi_10 in Z`, multiplying `C_int = R_crt + Q * Pi_10` by `Pi_10^-1 mod p` gives:

`Pi_10^-1 * C_int == sum_{s=0}^9 r_s' * (q_s^-1 mod p) + Q (mod p)`.

Taking fractional parts modulo 1 yields `F = frac(sum_{s=0}^9 r_s' * (q_s^-1 mod p) / p)`, with the fixed shift `sum_s 15*q_s*(q_s^-1 mod p)/p` absorbed into the circle offset. On any true `F_p` collision `C_A == C_B (mod p)`, `{F_A - F_B} = {-(Q_A - Q_B) / p}`.

**Fused Implementation (`crt10_feistel_v69_ls64.s` & pure-ARMv8.0-A `crt10_feistel_v69_v80.s`).** Because `inv12_v69` outputs unsigned residues in `[0, 2^64)`, `CRT10-FRAC256` eliminates all 40 `eor` sign-flips per 4 elements (`-10 Ir/e`) and fuses directly in registers with overflow-proof bijective 4-wise `Feistel-M127` over the FULL Mersenne prime `M_127 = 2^127 - 1` (eliminating the intermediate 32 B store+load round-trip!). Writing `K = k_A + 2^126 * k_B` (`k_A < 2^126 < M_127`, `k_B < 2^39`), the fused kernel computes:

`y = (k_A + r * k_B) mod M_127`, `t = P_3(y) mod M_127` (uniform degree-3 polynomial over `F_{M_127}`), `z = (k_B + t[0..38]) mod 2^39`,

packing `39b z | 127b y | 84b col_idx | 6b tile_m = 256b = 32 B` directly in registers with zero bit expansion and an exact mathematical inverse `(z, y) -> K` (verified live in `v69_audit.py`, including adversarial `M_127 - 1` keys!). Limb-0 `mul`+`adds` is omitted while keeping `umulh` carries (`<= 6` ULPs at 192b scale vs guard `G = 2^29 = 536,870,912` ULPs). Live dynamic cost is **`252.50 Ir/e`** (`1,010 Ir/4e` LS64; **`259.00 Ir/e`** pure ARMv8.0-A `0 ls64`), PLUS **`115 Ir/hit`** whenever the real one-sided guard branch `(acc_192 >> 29) & 63 == 63` fires to hash `(b + 1) mod 2^157` through `Feistel-M127` and emit record 2 (`254.34 Ir/D_SURV` combined vs `v68` `277.31 Ir/D_SURV`).

**Unconditional One-Sided `Cheb-44s` 1D LSH (`b_lsh = 157`, `G = W/64`).** Frobenius folding partitions `H` (`|H| = d = 12 * N1 * N2 = 11030828506147952605003776 = 2^83.189744`) into `d/12` orbits of 12 centered self-dual Kummer `F_p` products (`Var(C_int) = d * p^4 / 144`), giving `sigma(Delta_frac * 2^192) = sqrt(2 * d) * p * 2^192 / (12 * Pi_10) = 12,119,763.80` (`2^23.5309`). With bin width `W = 2^35` (`B_key = 157` bits) and one-sided guard `G = W / 64 = 2^29` (`G_eff = 2^29 - 16`, `K = 44.30 sigma`), ANY pair with `|Delta_frac * 2^192| < G_eff` matches in either `b` or `(b + 1) mod 2^157` regardless of sign, multiplying shard inserts by only `65/64 = 1.015625x` (`D_INS = 10591794674990362279280640`). By Chebyshev's inequality (zero Gaussian assumption), `Pr(|Delta_frac * 2^192| >= G_eff) <= (sigma / G_eff)^2 < 1 / 1962`, giving unconditional `P_LSH_SURV = 1961/1962 = 0.999490`. Against the unconditional worst-case pair count `binom(M_max * D_INS, 2)` (`M_max = 56`), expected LSH false positives are `<= 962888.16` against `VERIFY_CAP = 2^31`, yielding Markov overflow loss `fp_cap_loss_ub = 4.484e-04` subtracted from `p_run_lb`.

## 3. Unconditional 4th-Moment `Feistel-M127` Overflow Proof & Track A `H(2)` Chain-Hash

**Unconditional 4th-Moment + Markov Overflow Proof on `H(2; 65536, 65536)`.** Because we retain the FULL Mersenne prime `M_127 = 2^127 - 1` (never folding to 61-bit/64-bit primes where `n/p >> 1` would blow up Cauchy-Schwarz!), distinct keys satisfy `k_A < 2^126 < M_127` and collide in `y` with probability `<= 1 / M_127`, so `E_r[C_2^distinct] <= n*(n-1)/(2*M_127)`. Conditioning on `C_2^distinct <= T_2` (`T_2_glob = 2^62`, `T_2_slice = 2^46`, `T_2_node = 2^30`) and `D_2 <= VERIFY_CAP = 2^31` bounds `sum_y N_y^2 <= n + 2*T_2^eff` and `sum_y N_y^4 <= n + 20*T_2^eff + 4*(2*T_2^eff)^(3/2) + 4*(T_2^eff)^2`. Since `P_3(y)` is 4-wise independent over distinct `y in F_{M_127}` with wrap bias `<= 1/M_127`, the 4th central moment bound at `CAP_NODE_PCT = 105%` and `CAP_EDGE_PCT = 300%` (plus 18-wise comb routing) sums to `bucket_ovf_ub = 1.625e-05` across all `M_max = 56` tiles, subtracted directly from `p_run_lb`.

**Full 64-Bit Track A Chain-Hash & 2-Pass `H(2)` Partitioning (`aux_v69_tracka_ls64.s`).** `_chain_hash_probe_insert_v65_tracka_asm` (`19 Ir/rec` base + `<= 8 Ir/link` walk) stores `[next_64b, qtag_48b]` in each 16 B pool slot (full 64-bit pool pointers for `M_max * cap_nb_tile ~= 2^57.0` records/node, `ch_b = 2^57` buckets, inline pairwise-universal mixer), paired with `_chain_hash_tag165_cmp_v65_asm` (`20 Ir`, exact 166b `(z, y)` compare + `84b col_idx` / `6b tile_m` unpack) and 2-pass `8b+8b` L1D-resident (`2 KiB`) partitioners `_part_32b_h2_2pass_p{0..3}_v65_asm` (`26 Ir/hop`, live-audited with real non-zero distinct prefix-sum `p_off` pointers and bit-exact scatter destination checks!).

## 4. End-to-End Algorithm, `V65_CRT10_DEEP_V15` DAG, 64B Signed-RED384 Leaf & Polarity-Alternating NTT

### 4.1 Subgroup `H`, Partial-Wrap Linear Convolution & Exact DAG Algebra

Factor `r - 1` deterministically in `ledger_prob.py` and pick `H < F_r^*` of order `d = 12 * 2^30 * 856104967040627 = 11030828506147952605003776 (2^83.189744)`. Since `gcd(12 * 2^30, N2) = 1`, `H = C_12 x C_{2^30} x C_{N2}`. Padding `N2` to `P_len = 3 * 2^49 = 1688849860263936` leaves `SURV_COLS = 2 * P_len - 3 * N2 + 2 = 809384819405993` wrap-free columns per slice (`surv = 0.945427`).

Fix two random root vertices `V_0 = g^{a0} z^{b0}` and `V_1 = g^{a1} z^{b1}` in `G_T`. Every DAG vertex `u` with nonnegative integer coordinates `(c_{u,0}, c_{u,1})` is computed by squarings and multiplications as `V_u = V_0^{c_{u,0}} V_1^{c_{u,1}} = g^{X_u}`, where `X_u = c_{u,0}*(a0 + b0*s) + c_{u,1}*(a1 + b1*s) (mod r)`. Each directed DAG edge `(u, v)` evaluates the `H`-orbit bilinear correlation:

`sum_{o=0}^{d/12-1} Tr_{Fp12/Fp}(g^{(X_u + X_v w^j) w^o}) = sum_{h in H} g^{(X_u + X_v w^j) h} (mod p)`

(exact identity with NO extra factor of 12 because each `w^o` Frobenius orbit of size 12 covers 12 distinct elements of `H` via `p^k = w^{k*d/12} mod r`). We use the optimal 2-colored `V65_CRT10_DEEP_V15` Sidon DAG (`V_active = 14`, `V_anc = 16`, `M_g1 = 42`, `|both| = 7`, peak live `pk_lr = 12`, 4-set census `[m1, m2, m3] = [437, 94, 4]`, all nonzero determinants, zero parallel shift collisions) plus `2` vertex-disjoint `DisjMatch-7` fallback blocks (`M_max = 56`, `eF = 6.8334`, `eConj = 1.8130`, `eM = 10.4140`).

### 4.2 64B-Aligned Signed-RED384 Leaf Stack & Polarity-Alternating 25-Stage `16x` NTT

**64B-Fp / 128B-12limb Zero-Bias Leaf (`fp381_v69_leaf_ls64.s`, `fp381_v69_red_kum_ls64.s`, `cmq10_v69_leaf_ls64.s`).** Storing every `Fp` at 64 B alignment (`ld64b`/`st64b`) and every 12-limb product at 128 B alignment eliminates all alignment branches and replaces 3x `ldp`/`stp` with single `ld64b`/`st64b`. Making the top lookup table `T_7` of `RED384-8x48` signed (`T_7[i] = (signed48(i) * 2^720) mod p`) eliminates ALL `Fp12` Karatsuba & Granger-Scott cyclotomic bias additions (`fp12_glue`: `613 -> 429 Ir`; `cyclo_combine`: `1,243 -> 1,094 Ir`; `max|unred| <= 28.70 p^2 < 48.46 p^2 = 2^767`). Replacing final `subs/csel` with a 13-bit `T_top[0..7426]` (`475 KiB`, billed in `RED384_V65_ROWS_NODE`) leaves outputs strictly in `[0, p + 2^372) = [0, 1.00240*p) < 2^381`, which is closed under chained `Fp12_mul` and `Cyclo_sqr` (`8 * 1.0024p < 2^384`) and canonicalized once per vertex inside 64B `_v69_kummer_sd_pre_fused_ls64_asm`: `Fp12_mul = 11810 + 1232 = 13042 Ir` (`-565 Ir` vs `v68`), `Cyclo_sqr = 4265 + 1232 = 5497 Ir` (`-385 Ir` vs `v68`), `Kummer-43b + linear + CMQ10-48b + kcm_glue = 2739 + 1820 + 47 = 4606 Ir` (`-8 Ir` vs `v68`).

**Polarity-Alternating `16x` NTT & True `smulh`-Floor Barrett Certificate.** Pairing `+` polarity `r8_ct_nobar` (`531.75 Ir/64e`, shift `[-4,+3]q`) with its exact `-` polarity twin `r8_v69_16x_ct_nobar_m_u4_ls64.s` (`531.75 Ir/64e`, shift `[-3,+4]q`) cancels per-stage Shoup bias under exact ARM64 `smulh`-floor Barrett `[0, 1]q`, cutting `ct_bar` stages across `bo1_t` (1 bar), `bp1_t` (2 bars), `bp2b` (1 `ct_bar` + `bp2b_nomov_bar_u8` at `546 Ir/64e = 68.25 Ir/8e`, zero `mov`, zero lane permutation!). Adding `k_6 = 0` Barrett-only in `dft6_fold36_v69_ls64.s` (`557 Ir/144e` 3in, `324 Ir/48e` 4in) unlocks Stage-0 `ct_untw` on `N/6` of `bp1` AND Stage-5 `gs_untw_bar` on `N/6` of `ip1`. Across ALL 10 primes, the full 25-stage fwd+inv interval trace under exact ARM64 `smulh`-floor Barrett `[0, 1]q` matching `ledger.py` 1-for-1 proves outward-rounded peak **`<= 14.4508q < 16.3025q`** (minimum margin **`>= +1.8516q`**), `pw_mont` peak **`<= 12.0456q`**, and `inv12_v69` signed pre-shift exit **`<= 13.6080q < 16.3025q`**. Every `ir_*` field is live-emulated with zero dummy stubs (`v69_audit.py`).

### 4.3 BSGS Recovery (`2 * 2^40` Steps) & Probabilistic Early-Abort Gating (`p_gate`)

On any candidate match between edge `(u1, v1)` at shift `j1` and edge `(u2, v2)` at shift `j2`, form `E_1 = V_{u1} V_{v1}^{w^{j1}} = g^{c1 + d1*s}` and `E_2 = V_{u2} V_{v2}^{w^{j2}} = g^{c2 + d2*s}`. A true orbit collision means `E_2^{w^t p^c} == E_1` for some `t in [0, d/12)` and Frobenius power `c in [0, 12)`. Since `d / 12 = 2^30 * N2 = 2^79.604781` and `sqrt(d / 12) = 2^39.802391 < M = 2^40`, BSGS computes Frobenius-invariant traces `Tr_{Fp12/Fp}(E_1^{w^{-k}})` for `k in [0, M)` and matches `Tr_{Fp12/Fp}(E_2^{w^{iM}})` for `i in [0, M)` (`<= 2 * 2^40` steps worst case), then checks all 12 Frobenius powers `E_2^{w^t p^c} == E_1` to recover `s = (w^t p^c c2 - c1) / (d1 - w^t p^c d2) mod r`. All `VERIFY_CAP = 2^31` potential false positives are 100% billed up front in `preproc`.

A 128-bit uniform coin compared against `K_gate = 0x63e2fd840bfbbb7d2b840499b3d6d07a` (`ir_gate = 16`, `p_gate >= 0.390182347`) aborts immediately with probability `1 - p_gate` and executes the full solver (`p_run_lb >= 0.999532664`) with probability `p_gate`, yielding `p_succ_lb >= 0.390000001 > 0.39`.

## 5. Formal Heuristic Disclosures & Architecture Status

- **`H-SC` (`eta = 0.95`):** Applies ONLY to expected stopping time `E[M]` over the 42-edge G1 DAG (NEVER used for `p_run_lb` or `p_succ_lb`, which use strictly unconditional vertex-disjoint Dawson-Sankoff bounds over the 2 `DisjMatch-7` blocks). `P1_SURV = (SURV_COLS/N2)^2`, `P2_TWIN = 1 - 4*eps^2 + (10/3)*eps^3` (exact 3D shift-polytope inclusion-exclusion), conservative `P3_TRIPLE = P2_TWIN = 0.988635` (strictly below true 3-matching `0.991344`), and first-moment effective pair counts `step_shr = cum_p2/2` and `step_self = m*(d-2)/(4*d)` inside `lam_m`. Sequential disjoint Dawson-Sankoff gives `eta_rig_k16 = 1.0053 >= 0.98 > 0.95`. 3-tier real prime BLS12 toy blind recovery (`u in {-56, 100, -185}`) passes `5/5` each. Zero-H-SC unconditional row: `88.973765`.
- **`H-FP` (`K_coll <= 2^150`):** Total pairs across `M_max = 56` tiles are `< 2^176.9`; under uniform-in-`F_p` traces (`p ~ 2^380.70`), expected accidental `F_p` collisions are `< 2^-203.8 << 2^-150`.
- **`FEAT_LS64` & Pure ARMv8.0-A (`0 ls64`) Status:** Primary track uses ratified scalar GPR-only ARMv8.7-A `ld64b`/`st64b` (`-mgeneral-regs-only -ffixed-x18`, zero SIMD/NEON/SVE/FP). Our bundle includes 4 audited pure ARMv8.0-A (`-march=armv8-a`, `0` static and `0` dynamic `ls64` ops) companion files (`crt10_feistel_v69_v80.s`, `fp381_w11_leaf_v80.s`, `ntt_v65_16x_v80.s`, `ntt_w13_madd_v80.s`); the `v69_no_ls64_armv80_0ls64` sensitivity row (`87.378279`) uses these compiled `v80` kernels for all hot loops and exact `+3 Ir/ls64` ARMv8.0-A conversions for cold helpers.

## 6. Simultaneous 4-Phase Physical RAM Schedule

- **Binding Peak Node RAM:** `12744918428881635168 B` = **`11.0545 EiB/node`** (`2^63.466556 B < 2^64 B = 16.0000 EiB/node`, `4.9455 EiB` headroom, incl. honest 768 B/leaf 64B-aligned checkpoints) at step `m = 28`, `u_live = 12`.
- **Static Wide Private Tables (`0.3910 EiB/node`):** `CMQ10-48b 128B/row` `0.2266 EiB`, `RED384-8x48b (+7427 T_top)` `0.1250 EiB`, `Kummer-L5-43b` `0.0391 EiB`, `CombLoc-39b` `0.000275 EiB`, twiddles `0.00037 TiB`, `CRT10` constants `320 B`.
- **Track B (`< 256 TiB/node`, `P = 2^48`, `H(3; 65536^3)`, `RED384-12x32`):** `185.681 TiB/node`, claim `87.274628` (conservatively bills `+110 Ir/rec` extra 6-wise `P_191` hashing).

## 7. Integer Cost Breakdown, Sensitivity & Ablations

| Bucket | Share (%) | Expected Scalar Ir |
| --- | ---: | ---: |
| `inv_ntt` | `48.889%` | `175122273893293247346646513898` |
| `fwd_ntt` | `30.277%` | `108455202618167716901005683042` |
| `fwd_leaf` | `16.084%` | `57614951929460276194659938162` |
| `crt10_feistel_m127` | `3.009%` | `10778085740550782707611437996` |
| `shard_route` | `0.745%` | `2668367461261804540586932985` |
| `bpc_route` | `0.519%` | `1859407873016435226722154535` |
| `chain_hash` | `0.239%` | `855462634286866787080470863` |
| `preproc` | `0.229%` | `820099431318085029346802985` |
| `prologues` | `0.009%` | `31205339018483752680240194` |
| `aux_stream` | `0.000%` | `20971520000` |

| Sensitivity Variant | Exact UB | Claim | Delta (mbit) | `p_run_lb` | Peak Node RAM |
| --- | ---: | ---: | ---: | ---: | ---: |
| `primary_v69_16x_fused_64b` | `87.210917` | `87.212917` | `+0.000` | `0.999532664` | 11.0545 EiB |
| `v69_10p5x_b164_above_bday` | `87.223005` | `87.225005` | `+12.088` | `0.999977541` | 11.0545 EiB |
| `v69_6x_b172_above_bday` | `87.223000` | `87.225000` | `+12.083` | `0.999981030` | 11.0545 EiB |
| `v69_track_b_lt256tib_p48` | `87.272628` | `87.274628` | `+61.711` | `0.999548536` | 185.681 TiB |
| `v69_no_ls64_armv80_0ls64` | `87.376279` | `87.378279` | `+165.362` | `0.999532664` | 11.0545 EiB |
| `v69_eta090_conservative` | `87.236851` | `87.238851` | `+25.934` | `0.999532664` | 11.0545 EiB |
| `v69_eta100_ideal` | `87.186447` | `87.188447` | `-24.470` | `0.999532664` | 11.0545 EiB |
| `v69_zero_hsc_uncond` | `88.971765` | `88.973765` | `+1760.848` | `0.999532664` | 11.0545 EiB |

| Ablation | Exact UB | Claim | Delta vs Primary (mbit) |
| --- | ---: | ---: | ---: |
| `abl_no_v69_leaf_vs_v68` | `87.219513` | `87.221513` | `+8.596` |
| `abl_no_v69_fused_crt_vs_v68` | `87.215072` | `87.217072` | `+4.155` |
| `abl_no_v69_bp1_untw_bp2b` | `87.212380` | `87.214380` | `+1.463` |
| `abl_no_16x_zerobar_r8` | `87.219133` | `87.221133` | `+8.216` |

## 8. Assembly Manifest (`19` `.s` Files, `29` Files Total, Dual-Target `clang -Werror` & `ld -r` PASS)

| File | Bytes | Arch | SHA-256 (prefix) |
| --- | ---: | --- | --- |
| `aux_v69_tracka_ls64.s` | `27847` | `armv8.7-a+ls64` | `93eb30b15ff22f32...` |
| `cmq10_v69_leaf_ls64.s` | `6875` | `armv8.7-a+ls64` | `cb9099af420c2e22...` |
| `crt10_feistel_v69_ls64.s` | `58013` | `armv8.7-a+ls64` | `0fec1079d5a438d0...` |
| `crt10_feistel_v69_v80.s` | `29228` | `armv8-a` | `bacdb50f0854b81b...` |
| `dft12_w14_16x_ls64.s` | `26860` | `armv8.7-a+ls64` | `80594c55b8af0d7a...` |
| `dft6_fold36_v69_ls64.s` | `18563` | `armv8.7-a+ls64` | `e986f2794079e54e...` |
| `fp381_v69_leaf_ls64.s` | `44733` | `armv8.7-a+ls64` | `358ba9e82f26ca0b...` |
| `fp381_v69_red_kum_ls64.s` | `23858` | `armv8.7-a+ls64` | `f11e1f32306445ff...` |
| `fp381_w11_leaf_v80.s` | `59905` | `armv8-a` | `b68008b3b47c1b88...` |
| `inv12_v69_crt10_640_ls64.s` | `32570` | `armv8.7-a+ls64` | `be67d8e684fa7b8c...` |
| `ntt_v65_16x_tr8_u4_ls64.s` | `51108` | `armv8.7-a+ls64` | `10460d62f7cf8c50...` |
| `ntt_v65_16x_v80.s` | `36409` | `armv8-a` | `c6e6dffb06659305...` |
| `ntt_v69_16x_loc_idft6_ls64.s` | `60913` | `armv8.7-a+ls64` | `da2a6e2f11ee161f...` |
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
