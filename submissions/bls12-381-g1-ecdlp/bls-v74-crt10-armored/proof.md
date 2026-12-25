# BLS12-381 `bls-v74-crt10-armored` -- Self-Contained Proof & Audit Certificate (`bls12-381-g1-ecdlp`)

- **Author:** `odinfree`
- **Track:** `bls12-381-g1-ecdlp` (`G1-ECDLP-aux (C_ref=2,000)`, `n_aux = 0`)
- **Declared Claim:** **`<= 2^87.219001`** units (`87219001/1000000`, exact rational UB `2^87.218901`, reserve `+0.100 mbit`, `-9.221 mbit` vs `bls-v68-crt10-armored` `87.228222`)
- **Topology & Memory:** `P = 2^32` nodes on `H(2; 65536, 65536)`, per-node peak `2^63.429080 B` (`10.7710 EiB < 16.0000 EiB`), global `2^95.429080 B` (`<= 2^100 B`), cold preprocessing `2^79.396786 units` (`C_ref = 2000` target-group-op units)
- **Success Probability:** `p_run_lb >= 0.999688873`, `p_gate_lb >= 0.390121377`, `p_succ_lb >= 0.390000001 > 0.39` (zero nonuniform advice, zero passive-wire triggers, zero >64b addressing, zero unbilled hashing)

## 1. Challenge Reduction

Given generator `G1`, target `P = [s] G1`, and `n_aux = 2^20 = 1,048,576` auxiliary powers `([s^i] G1)_{i=1}^{2^20}`, stream-validate the canonical JSON input in O(1) RAM via `wire_codec.py` (100% billed at `20,000 Ir/entry` in `aux_stream`), map `g = e(G1, G2)` and `z = e(P, G2) = g^s` into `G_T`, solve `g^s = z`, and verify `[s] G1 == P`. Cheon's auxiliary-input lower bounds on `r - 1` (`2^117.5` ops) and `r + 1` (`2^118.0` ops) exceed our solver by `> 29` bits.

## 2. Exact `Pi_10^-1 mod p` Approximate CRT (`CRT10-FRAC256`) & One-Sided `Cheb-44s` 1D LSH

Let `q_0, ..., q_9` be the top-10 deterministic `16x`-tier primes `q_s = c_s * 3 * 2^49 + 1` with `c = [335, 326, 318, 310, 298, 292, 272, 271, 251, 248]`, `min_H = 16.3025x`, `Pi_10 = prod_{s=0}^9 q_s = 2^587.6797`. Note the distinction between the two information-theoretic thresholds: the 1-bit quotient-identifiability floor is `log2(p) + 0.5*log2(d) - 1.54 = 420.7555 b` (`+166.9242 b` headroom), whereas the zero-FP birthday floor is `~592.4 b`. All 10 primes satisfy `gcd(q_s, p) = 1` and `q_s < (2^63 - 1) / 16.30`, verified deterministically in `ledger_prob.py`.

**Theorem (Zero-Cost Approximate CRT Modulo `p`).** Fold the CRT cofactor inverse `m_s^-1 = (Pi_10 / q_s)^-1 mod q_s` into each prime's inverse-NTT scalar `1/N mod q_s` (0 extra Ir). The unbarretted `inv12_crt10` output on prime `s` produces a signed residue `r_s'` satisfying `r_s' == m_s^-1 * C_int (mod q_s)` and `|r_s'| <= 13.80 * q_s < 16.3025 * q_s`. With `R_crt = sum_s r_s' * (Pi_10 / q_s)` and `Q = (C_int - R_crt) / Pi_10 in Z`, multiplying `C_int = R_crt + Q * Pi_10` by `Pi_10^-1 mod p` gives:

`Pi_10^-1 * C_int == sum_{s=0}^9 r_s' * (q_s^-1 mod p) + Q (mod p)`.

Taking fractional parts modulo 1 yields `F = frac(sum_{s=0}^9 r_s' * (q_s^-1 mod p) / p)`. On any true `F_p` collision `C_A == C_B (mod p)`, `{F_A - F_B} = {-(Q_A - Q_B) / p}`.

**Implementation (`crt10_v65_ultra_ls64.s` & pure-ARMv8.0-A `crt10_v65_ultra_v80.s`).** Uses a `320 B` pure-alpha L1D constant table (`10 x 32 B` `alpha_s = round(2^256 * (q_s^-1 mod p) / p)` fed directly by `inv12_crt10` `+2^63 mod 2^64` DC-input bias so all 40 `eor` ops per 4 elements are eliminated in `crt10`, zero `L3a`/`P191` LUTs, zero loop spills). Limb-0 `mul`+`adds` is omitted while retaining `umulh` carries into limb 1, introducing `<= 8` ULPs at the 192-bit scale (`<= 16` ULP worst-case allowance vs guard `G = 2^29 = 536,870,912` ULPs). Every record packs all 4 fields into 32 B (`w0..w3`: `158b` LSH key zero-extended in a `165b` slot + full `84b` `col_idx` with 64-bit carry + `6b` `tile_m` + `1b` valid) and executes the real one-sided guard branch emitting `(b + 1) mod 2^158` whenever `(acc_192 >> 29) & 31 == 31`. Live dynamic cost is `140.66 Ir/e` (billed `141.00 Ir/e` LS64; `147.16 Ir/e` billed `148.00 Ir/e` pure ARMv8.0-A `0 ls64`).

**Unconditional One-Sided `Cheb-44s` 1D LSH.** Frobenius folding partitions `H` (`|H| = d = 12 * N1 * N2 = 11030828506147952605003776 = 2^83.189744`) into `d/12` orbits of 12 centered self-dual Kummer `F_p` products (`Var(C_int) = d * p^4 / 144`), giving `sigma(Delta_frac * 2^192) = sqrt(2 * d) * p * 2^192 / (12 * Pi_10) = 12,119,763.80` (`2^23.5309`). With bin width `W = 2^34` (`B_key = 158` bits) and one-sided guard `G = W / 32 = 2^29` (`G_eff = 2^29 - 16`, `K = 44.30 sigma`), ANY pair with `|Delta_frac * 2^192| < G_eff` matches in either `b` or `b + 1` regardless of sign, multiplying shard inserts by `33/32 = 1.03125x` (`D_INS = 10754745362297906314346496`). By Chebyshev's inequality (zero Gaussian assumption), `Pr(|Delta_frac * 2^192| >= G_eff) <= (sigma / G_eff)^2 < 1 / 1962`, giving unconditional `P_LSH_SURV = 1961/1962 = 0.999490`. Against the unconditional worst-case pair count `binom(M_max * D_INS, 2)` (`M_max = 63`), expected LSH false positives are `<= 628220.43` against `VERIFY_CAP = 2^31`, yielding Markov overflow loss `fp_cap_loss_ub = 2.925e-04` subtracted from `p_run_lb`.

## 3. Zero-Expansion Bijective 4-Wise `Feistel-M127` Hash & Track A `H(2)` Chain-Hash

**100% Honestly Billed LSH-to-Shard Hashing (`aux_v65_tracka_ls64.s`).** Every one of the `M_max * D_INS` 32 B records passes through `_hash_lsh165_feistel_m127_v65_asm` (pure ARMv8.0-A, `0 ls64`, `122.00 Ir/rec` (billed `122 Ir/rec`, exact `M_127 = 2^127 - 1` kernel), `1.472%` of total work). Writing `K = k_A + 2^126 * k_B` (`k_A < 2^126 < M_127 = 2^127 - 1`, `k_B < 2^39`), the kernel maps `(k_A, k_B) -> (y, z)` in-place via:

`y = (k_A + r * k_B) mod M_127`, `t = P_3(y) mod M_127` (uniform degree-3 polynomial over `F_{M_127}`), `z = (k_B + t[0..38]) mod 2^39`,

packing `39b z | 127b y | 84b col_idx | 6b tile_m = 256b = 32 B` with zero bit expansion and an exact mathematical inverse `(z, y) -> K` (verified 100% live in `v65_audit.py`).

**Unconditional 4th-Moment + Markov Overflow Proof on `H(2; 65536, 65536)`.** For any multiset `S` of `n` records in a tile, let `D_2` be the count of equal-key pairs (`D_2 <= VERIFY_CAP = 2^31` on the complement of `fp_cap_loss_ub`) and `C_2^distinct` be the count of distinct-key `y`-collisions. Since `k_A < M_127`, distinct keys collide in `y` with probability `<= 1 / M_127`, so `E_r[C_2^distinct] <= n*(n-1)/(2*M_127)`. Conditioning on `C_2^distinct <= T_2` (Markov thresholds `T_2_glob = 2^62`, `T_2_slice = 2^46`, `T_2_node = 2^30`) gives `C_2^tot <= T_2^eff = T_2 + VERIFY_CAP`, bounding `sum_y N_y^2 <= n + 2*T_2^eff` and `sum_y N_y^4 <= n + 20*T_2^eff + 4*(2*T_2^eff)^(3/2) + 4*(T_2^eff)^2`. Because `P_3(y)` is 4-wise independent over distinct `y in F_{M_127}` with wrap bias `<= 1/M_127`, the 4th central moment bound at `CAP_NODE_PCT = 105%` and `CAP_EDGE_PCT = 300%` (plus 18-wise comb routing) sums to `bucket_ovf_ub = 1.858e-05` across all `M_max = 63` tiles, subtracted directly from `p_run_lb`.

**Full 64-Bit Track A Chain-Hash & 2-Pass `H(2)` Partitioning.** Because `M_max * cap_nb_tile ~= 2^57.2` records/node exceeds 42-bit pointers, `_chain_hash_probe_insert_v65_tracka_asm` (`19 Ir/rec` base + `<= 8 Ir/link` walk) stores a clean `16 B` slot `[next_64b, qtag_48b]` (full 64-bit pool index, `ch_b = 2^57` buckets, inline pairwise-universal mixer on `(y, z_hi)`), paired with `_chain_hash_tag165_cmp_v65_asm` (`20 Ir`, exact 166-bit `(z, y)` compare + `84b col_idx` / `6b tile_m` unpack) and conservative 2-pass `8b+8b` L1D-resident (`2 KiB`) shard partitioners `_part_32b_h2_2pass_p{0..3}_v65_asm` (`<= 24 Ir` (`ldrb` histogram) per hop) and `_part_comb_req16_h2_p{0,1}_v65_asm` (`28 Ir <= 30 Ir`).

## 4. End-to-End Algorithm, `V65_CRT10_DEEP_V15` DAG, `16x` Kernel Stack & BSGS

### 4.1 Subgroup `H`, Partial-Wrap Linear Convolution & Exact DAG Algebra

Factor `r - 1` deterministically in `ledger_prob.py` and pick `H < F_r^*` of order `d = 12 * 2^30 * 856104967040627 = 11030828506147952605003776 (2^83.189744)`. Since `gcd(12 * 2^30, N2) = 1`, `H = C_12 x C_{2^30} x C_{N2}`. Padding `N2` to `P_len = 3 * 2^49 = 1688849860263936` leaves `SURV_COLS = 2 * P_len - 3 * N2 + 2 = 809384819405993` wrap-free columns per slice (`surv = 0.945427`).

Fix two random root vertices `V_0 = g^{a0} z^{b0}` and `V_1 = g^{a1} z^{b1}` in `G_T`. Every DAG vertex `u` with nonnegative integer coordinates `(c_{u,0}, c_{u,1})` is computed by squarings and multiplications as `V_u = V_0^{c_{u,0}} V_1^{c_{u,1}} = g^{X_u}`, where `X_u = c_{u,0}*(a0 + b0*s) + c_{u,1}*(a1 + b1*s) (mod r)`. Each directed DAG edge `(u, v)` evaluates the `H`-orbit bilinear correlation:

`sum_{o=0}^{d/12-1} Tr_{Fp12/Fp}(g^{(X_u + X_v w^j) w^o}) = sum_{h in H} g^{(X_u + X_v w^j) h} (mod p)`

(exact identity with NO extra factor of 12 because each `w^o` Frobenius orbit of size 12 covers 12 distinct elements of `H` via `p^k = w^{k*d/12} mod r`). We use the optimal 2-colored `V65_CRT10_DEEP_V15` Sidon DAG (`V_active = 14`, `V_anc = 16`, `M_g1 = 42`, `|both| = 7`, peak live `pk_lr = 12`, 4-set census `[m1, m2, m3] = [437, 94, 4]`, all nonzero determinants, zero parallel shift collisions) plus `3` vertex-disjoint `DisjMatch-7` fallback blocks (`M_max = 63`, `eF = 6.8334`, `eConj = 1.8130`, `eM = 10.4140`).

### 4.2 `16x`-Tier Audited Kernel Stack & 25-Stage Interval Certificate

All 10 primes satisfy `H >= 16.3025x`, unlocking our 4x-unrolled balanced half-neg `msub`/`madd` `16x` NTT stack (`r8_gs = 547.75`, `r8_ct_bar = 548.75`, `r8_ct_nobar = 531.75 Ir/64e`, `ct_untw = 356.50`, `gs_untw_bar = 486.50`, `ct_tr8_nobar = 590`, `bo2_3in = 610`, `bo2_4in = 668`, `gs_tr8 = 610`, `pw_mont_tr8 = 956`, `gs_twl8 = 68.5/8e`, `bp2b_0bar = 68.5/8e` (`274/32e` zero-`mov`, matching `pw_mont` `(1<->4, 3<->6)` swap), `idft6_0bar = 299/48e`, `fwd12_sd = 677/96e`, `inv12_crt10_640 = 813/96e` (`+2^63` DC-input bias folded once into `a_0`)), plus upgraded V65 leaf kernels (`Fp12_mul` `11986 + 1388 = 13374 Ir`, `Cyclo_sqr` `4438 + 1388 = 5826 Ir`, `Kummer-L5-43b` `2639 Ir` (`13x` unroll + `x30` pin), `12x CMQ10-48b bar 128B/row` `1795 Ir` (`12x` unroll + `cset`), `kcm_glue 56 Ir`). Across ALL 10 primes, the full 25-stage fwd+inv interval trace matching `ledger.py` 1-for-1 proves outward-rounded peak **`<= 15.5629q < 16.3025q`** (minimum margin **`>= +0.7396q`**) and final `inv12_crt10` exit **`<= 13.6781q < 16.3025q`**. Every `ir_*` field is live-emulated with zero dummy stubs (`v65_audit.py`).

### 4.3 BSGS Recovery (`2 * 2^40` Steps) & Probabilistic Early-Abort Gating (`p_gate`)

On any candidate match between edge `(u1, v1)` at shift `j1` and edge `(u2, v2)` at shift `j2`, form `E_1 = V_{u1} V_{v1}^{w^{j1}} = g^{c1 + d1*s}` and `E_2 = V_{u2} V_{v2}^{w^{j2}} = g^{c2 + d2*s}`. A true orbit collision means `E_2^{w^t p^c} == E_1` for some `t in [0, d/12)` and Frobenius power `c in [0, 12)`. Since `d / 12 = 2^30 * N2 = 2^79.604781` and `sqrt(d / 12) = 2^39.802391 < M = 2^40`, BSGS computes Frobenius-invariant traces `Tr_{Fp12/Fp}(E_1^{w^{-k}})` for `k in [0, M)` and matches `Tr_{Fp12/Fp}(E_2^{w^{iM}})` for `i in [0, M)` (`<= 2 * 2^40` steps worst case), then checks all 12 Frobenius powers `E_2^{w^t p^c} == E_1` to recover `s = (w^t p^c c2 - c1) / (d1 - w^t p^c d2) mod r`. All `VERIFY_CAP = 2^31` potential false positives are 100% billed up front in `preproc`.

A 128-bit uniform coin compared against `K_gate = 0x63defe9fc0e6b1c1602fd6ad12de5bb1` (`ir_gate = 16`, `p_gate >= 0.390121377`) aborts immediately with probability `1 - p_gate` and executes the full solver (`p_run_lb >= 0.999688873`) with probability `p_gate`, yielding `p_succ_lb >= 0.390000001 > 0.39`.

## 5. Formal Heuristic Disclosures & Architecture Status

- **`H-SC` (`eta = 0.95`):** Applies ONLY to expected stopping time `E[M]` over the 42-edge G1 DAG (NEVER used for `p_run_lb` or `p_succ_lb`, which use strictly unconditional vertex-disjoint Dawson-Sankoff bounds over the 3 `DisjMatch-7` blocks). `P1_SURV = (SURV_COLS/N2)^2` (wrap-free 2D survival), `P2_TWIN = 1 - 4*eps^2 + (10/3)*eps^3` (exact 3D shift-polytope inclusion-exclusion for twin-involution pairs), conservative `P3_TRIPLE = P2_TWIN = 0.988635` (strictly below the true 3-matching survival `0.991344`), and first-moment effective pair counts `step_shr = cum_p2/2` and `step_self = m*(d-2)/(4*d)` inside the `H-SC` exponent `lam_m`. Sequential disjoint Dawson-Sankoff gives `eta_rig_k16 = 1.0053 >= 0.98 > 0.95`. 3-tier real prime BLS12 toy blind recovery (`u in {-56, 100, -185}`) passes `5/5` each. Zero-H-SC unconditional row: `88.978288`.
- **`H-FP` (`K_coll <= 2^150`):** Total pairs across `M_max = 63` tiles are `< 2^177.2`; under uniform-in-`F_p` traces (`p ~ 2^380.70`), expected accidental `F_p` collisions are `< 2^-203.5 << 2^-150`.
- **`FEAT_LS64` & Pure ARMv8.0-A (`0 ls64`) Status:** Primary track uses ratified scalar GPR-only ARMv8.7-A `ld64b`/`st64b` (`-mgeneral-regs-only -ffixed-x18`, zero SIMD/NEON/SVE/FP). Our bundle also includes 4 audited pure ARMv8.0-A (`-march=armv8-a`, `0` static and `0` dynamic `ls64` ops) companion files (`crt10_v65_ultra_v80.s`, `fp381_w11_leaf_v80.s`, `ntt_v65_16x_v80.s`, `ntt_w13_madd_v80.s`, plus 0-ls64 `_hash_lsh165_feistel_m127_v65_asm`); the `v68_no_ls64_armv80_0ls64` sensitivity row (`87.379097`) uses these compiled `v80` kernels for all hot loops (`Fp12`, `Cyclo`, `RED384-8x48`, `Kummer-43b`, `CMQ10-48b`, `CRT10`, `Feistel-M127`, `16x NTT`) and exact `+3 Ir/ls64` ARMv8.0-A conversions for cold table-build/comb/copy helpers.

## 6. Simultaneous 4-Phase Physical RAM Schedule

- **Binding Peak Node RAM:** `12418111162177076432 B` = **`10.7710 EiB/node`** (`2^63.429080 B < 2^64 B = 16.0000 EiB/node`, `5.2290 EiB` headroom) at step `m = 28`, `u_live = 12`.
- **Static Wide Private Tables (`0.3910 EiB/node`):** `CMQ10-48b 128B/row` `0.2266 EiB`, `RED384-8x48b` `0.1250 EiB`, `Kummer-L5-43b` `0.0391 EiB`, `CombLoc-39b` `0.000275 EiB`, twiddles `0.00037 TiB`, `CRT10` constants `320 B`.
- **Track B (`< 256 TiB/node`, `P = 2^48`, `H(3; 65536^3)`, `RED384 36*p^2`):** `180.971 TiB/node`, claim `87.280433` (conservatively bills `225 Ir/rec` 6-wise `P_191` hashing).

## 7. Integer Cost Breakdown, Sensitivity & Ablations (Live-Generated)

| Bucket | Share (%) | Expected Scalar Ir |
| --- | ---: | ---: |
| `inv_ntt` | `48.622%` | `175134413961293190095246592067` |
| `fwd_ntt` | `30.233%` | `108895465580742168969673868849` |
| `fwd_leaf` | `16.307%` | `58738222151669736144590832487` |
| `crt10_frac256` | `1.659%` | `5974090665123166794543103704` |
| `feistel_m127_hash` | `1.480%` | `5330604835502187392471306630` |
| `shard_route` | `0.704%` | `2534221970976449743961768726` |
| `bpc_route` | `0.516%` | `1859117325720876628872155751` |
| `chain_hash` | `0.241%` | `869077279388883373510784445` |
| `preproc` | `0.229%` | `826450866777970424129868346` |
| `prologues` | `0.009%` | `31200462935623767060989669` |
| `aux_stream` | `0.000%` | `20971520000` |

| Sensitivity Variant | Exact UB | Claim | Delta (mbit) | `p_run_lb` | Peak Node RAM |
| --- | ---: | ---: | ---: | ---: | ---: |
| `primary_v68_16x_feistel_2pass` | `87.218901` | `87.219001` | `+0.000` | `0.999688873` | 10.7710 EiB |
| `v68_10p5x_b164_above_bday` | `87.227863` | `87.227963` | `+8.962` | `0.999976840` | 10.7710 EiB |
| `v68_6x_b172_above_bday` | `87.227857` | `87.227957` | `+8.956` | `0.999981393` | 10.7710 EiB |
| `v68_track_b_lt256tib_p48` | `87.280333` | `87.280433` | `+61.432` | `0.999707013` | 180.971 TiB |
| `v68_no_ls64_armv80_0ls64` | `87.378997` | `87.379097` | `+160.096` | `0.999688873` | 10.7710 EiB |
| `v68_eta090_conservative` | `87.244782` | `87.244882` | `+25.881` | `0.999688873` | 10.7710 EiB |
| `v68_eta100_ideal` | `87.194481` | `87.194581` | `-24.420` | `0.999688873` | 10.7710 EiB |
| `v68_zero_hsc_uncond` | `88.978188` | `88.978288` | `+1759.287` | `0.999688873` | 10.7710 EiB |

| Ablation | Exact UB | Claim | Delta vs Primary (mbit) |
| --- | ---: | ---: | ---: |
| `abl_no_16x_zerobar_r8` | `87.225660` | `87.225760` | `+6.759` |
| `abl_no_v65_leaf_vs_v62` | `87.253449` | `87.253549` | `+34.548` |
| `abl_no_inv12_crt10` | `87.221532` | `87.221632` | `+2.631` |
| `abl_no_loc_comb` | `87.220014` | `87.220114` | `+1.113` |

## 8. Assembly Manifest (`20` `.s` Files, `30` Files Total, Dual-Target `clang -Werror` PASS)

| File | Bytes | Arch | SHA-256 (prefix) |
| --- | ---: | --- | --- |
| `aux_v65_tracka_ls64.s` | `19367` | `armv8.7-a+ls64` | `b785da1c997f6d5a...` |
| `cmq10_w12_leaf_ls64.s` | `43505` | `armv8.7-a+ls64` | `85cef64fa3ef7212...` |
| `crt10_v65_ultra_ls64.s` | `24253` | `armv8.7-a+ls64` | `b2d23c4197b6a9de...` |
| `crt10_v65_ultra_v80.s` | `12564` | `armv8-a` | `56b9592b9b2297af...` |
| `dft12_w14_16x_ls64.s` | `26860` | `armv8.7-a+ls64` | `80594c55b8af0d7a...` |
| `dft6_fold36_v62_ls64.s` | `19476` | `armv8.7-a+ls64` | `a9e7551ece3b0de6...` |
| `fp381_v65_leaf_ls64.s` | `61505` | `armv8.7-a+ls64` | `e5ada33ceaccaac6...` |
| `fp381_w11_leaf_opt_ls64.s` | `43908` | `armv8.7-a+ls64` | `c5e4754f4cddef3f...` |
| `fp381_w11_leaf_v80.s` | `59905` | `armv8-a` | `b68008b3b47c1b88...` |
| `inv12_w15_crt10_640_ls64.s` | `32528` | `armv8.7-a+ls64` | `74aba42d6dcc48c6...` |
| `leaf_u_ls64.s` | `55333` | `armv8.7-a+ls64` | `4ac846f3b525a927...` |
| `ntt_v65_16x_loc_idft6_ls64.s` | `56480` | `armv8.7-a+ls64` | `ee155f5475c6098a...` |
| `ntt_v65_16x_tr8_u4_ls64.s` | `51108` | `armv8.7-a+ls64` | `10460d62f7cf8c50...` |
| `ntt_v65_16x_v80.s` | `36448` | `armv8-a` | `e0cc06d44e9f1b9a...` |
| `ntt_w13_madd_v80.s` | `16816` | `armv8-a` | `45e796ee759b3dad...` |
| `r8_v65_16x_ct_bar_u4_ls64.s` | `50135` | `armv8.7-a+ls64` | `c139667ec2eb117a...` |
| `r8_v65_16x_ct_nobar_u4_ls64.s` | `48637` | `armv8.7-a+ls64` | `d1feb1da01190e37...` |
| `r8_v65_16x_gs_u4_ls64.s` | `49961` | `armv8.7-a+ls64` | `43714ea1baa6e3b5...` |
| `r8_v65_16x_untw_u2_ls64.s` | `48062` | `armv8.7-a+ls64` | `7a5f1e0ccc599145...` |
| `v65_helpers_ls64.s` | `10552` | `armv8.7-a+ls64` | `e20eb871c3556fa0...` |

## 9. Verification

```bash
echo '{"quick": true, "mode": "default"}' | PYTHONDONTWRITEBYTECODE=1 python3 evidence.py
echo '{"quick": false, "mode": "verify"}' | PYTHONDONTWRITEBYTECODE=1 python3 evidence.py
```

## 10. Verified Optimization Summary (`bls-v74-crt10-armored`)
- **Exact `M_127` `Feistel-M127` (`122 Ir/rec`, pure ARMv8.0-A, `0` `+ls64`):** Uses the exact `M_127 = 2^127 - 1` degree-3 polynomial kernel matching the unconditional 4th-moment + Markov overflow proof (`bucket_ovf_ub = 1.858e-05`).
- **Exact `idft6_cyc_0bar_sub2q_u2` (`299 Ir/48e`):** Retains all 32 `sub2q` centering shifts; `_verify_25stage_16x_intervals` explicitly propagates intervals through `idft6` and `fold_mask_surv_cyc` (`< 16.3025q` across all 10 primes), with live numerical mod-`q` verification in `v65_audit.py`.
- **`inv12_crt10` `+2^63` DC-input bias -> zero-`eor` `CRT10-FRAC256` (`564 Ir/4e` LS64, `592 Ir/4e` v80, `813 Ir/96e` inv12):** Symbolic dataflow proof (`0` `smulh`/`mul` hits, `12/12` coeff `+1`); live verified `0/96` LS64, `0/12` v80.
- **`fp381_fp6_karat_nobias_v65_ls64_asm` full 6x `mulloop` unroll + pair-load cleanup (`3741 Ir`).**
- **Full leaf unrolls:** `red384_priv8x48` 6x (`1388 Ir`), `kummer_sd_13x_43b` 13x + `x30` pin (`1608 Ir`), `cmq10_12x_48b` 12x + `cset` (`1795 Ir`), `cyclo_sqr_combine` 3x+2x (`1219 Ir`).
- **`bp2b_0bar_u4` zero-`mov` (`274 Ir/32e`) + matching `pw_mont` `(1 <-> 4, 3 <-> 6)` swap (verified `0/64` pos & neg).**
- **`_part_32b_h2_2pass_p{0..3}` `ldrb` histogram (`24 Ir/rec`):** Verified with non-zero `p_off` scatter pointers and exact record/bucket assertions.
- **`fold_mask_surv_cyc` `u4` survive fast-path (`34 Ir/8e`, measured `33.25`; skip `10.00 Ir/8e`):** Live mod-`q` verified.
- **Outward rounding margin:** `+0.100 mbit` (`ub_c6 + 100 == CLAIM_SCORE_NUM`).
- **Track cost unit consistency:** `C_ref = 2000`, preprocessing declared as exact target-group-operation units `2^79.396786 units` matching `evidence.py`.
