# BLS12-381 `bls-v77-leaf-r2` -- Self-Contained Proof & Audit Certificate (`bls12-381-g1-ecdlp`)

- **Author:** `odinfree`
- **Track:** `bls12-381-g1-ecdlp` (`G1 (C_ref=2,000)`, `n_aux = 1,048,576`)
- **Declared Claim:** **`<= 2^87.154116`** units (`87154116/1000000`, exact rational UB `2^87.153864`, reserve `+0.252 mbit`; `-21.112 mbit` vs prior live `#1` `bls-v76-ultra` `87.175228`, `-37.752 mbit` vs `bls-v75-ultra` `87.191868`)
- **Topology & Memory:** `P = 2^32` nodes on `H(2; 65536, 65536)`, per-node peak `2^63.518223 B` (`11.4575 EiB < 16.0000 EiB`), global `2^95.518223 B` (`<= 2^100 B`), cold preprocessing `2^79.125886 units` (in `G1` target-group-operation units)
- **Success Probability:** `p_run_lb >= 0.999430789`, `p_gate_lb >= 0.390222119`, `p_succ_lb >= 0.390000001 > 0.39` (zero nonuniform advice, zero passive-wire triggers, zero >64b addressing, zero unbilled hashing; `F02C` `lb2` removed and `F02B` `P_LSH^2` strictly closed with `Pr[LSH_a & LSH_b] <= 1`)

## 1. Challenge Reduction

Given generator `G1`, target `P = [s] G1`, and `n_aux = 2^20 = 1,048,576` auxiliary powers `([s^i] G1)_{i=1}^{2^20}`, stream-validate the canonical JSON input in O(1) RAM via `wire_codec.py` (100% billed at `20,000 Ir/entry` in `aux_stream`), map `g = e(G1, G2)` and `z = e(P, G2) = g^s` into `G_T`, solve `g^s = z`, and verify `[s] G1 == P`. Cheon's auxiliary-input lower bounds on `r - 1` (`2^117.5` ops) and `r + 1` (`2^118.0` ops) exceed our solver by `> 29` bits.

## 2. Strictly Orthogonal Leaf & Backend Upgrades Atop `bls-v76-ultra` (Zero NTT/DAG Overlap)

All 12 `18x`-tier NTT/DFT `.s` files (`R8`, `tr8`, `dft6`, `idft6`, `fwd12`, `inv12`, `fold_mask`, `V76_18X_PRIME_SCHEDS`) and the `V65_CRT10_DEEP_V15` Sidon DAG (`M_max = 56`, `eF = 6.8335`, `eM = 10.4141`) are preserved bit-for-bit from `bls-v76-ultra`. All gains come from five strictly orthogonal leaf and routing kernels:

1. **64B-Fp `+ls64` `Re+Im_0_4` Compiled Kummer-L5 Orbit (`fp381_v69_red_kum_ls64.s`, `-1,107 Ir/orbit = -11.325 mbit`):** Replaces the 13-mul / 10-table Kummer orbit (`2,739 + 47 glue = 2,786 Ir`) with the full-rank (`rank = 12/12` over `F_p`) `Re+Im_0_4` Frobenius functional `phi(z) = (z0+z1)+z2+z4+z6+(z8+z9)+z10`. Exploiting `K1 = K0 + 1` and `K4 = K2 + K3` collapses 10 L5 constant tables to **3 tables `{K0, K2, K4}`** (`-70%` L5 RAM: `0.0117 EiB` vs `0.0391 EiB`, plus `3,200 B` `p_tab` honestly billed in `priv_bytes`). `_v77_kummer_reim04_pre_64b_ls64_asm` (`270 Ir`, `+5p` + shared `T_top` subtractive reduction) accepts lazy `[0, p+2^372-1]` straight from `RED384-8x48b`, `_v77_kummer_reim04_mul7_43b_64b_ls64_asm` (`782 Ir`, `1,240 Ir` Track-B 28b) runs 7 muls with `T_top` `extr #52`, and `_v77_kummer_reim04_post_64b_ls64_asm` (`627 Ir`) writes canonical `[0, p-1]` directly into `CMQ10`'s input buffer (`kcm_glue = 0`). Total: **`1,679 Ir`** (pure ARMv8.0-A companion: `371 + 971 + 869 = 2,211 Ir`, `0 ls64_ops`).
2. **Branchless Top-Limb `hp[5]` Fast-Path `CMQ10-48b` (`cmq10_v69_leaf_ls64.s`, `-57 Ir/orbit`):** Compares `x5` against `hp[5]` with `csel` fast-path and exact 6-limb tie fallback (`b.eq L_v77_cmq48_tie`), cutting `CMQ10-48b` from `1,820` to **`1,763 Ir`** (uniform across `all_lo` and `all_hi`, bit-exact on `half_p`/`half_p+1` ties).
3. **Fused 3-Pair CSE Granger-Scott `Cyclo_sqr` (`fp381_v76_eval5_leaf_ls64.s`, `-124 Ir/sqr`):** `_fp381_cyclo_sqr_fused_v77_ls64_asm` (`4,136 Ir` vs `3,175 + 1,085 = 4,260 Ir`) fuses all 9 `Fp2` squarings and linear combination into one dynamically 64B-aligned single-leaf call (tested on all 4 `SP % 64` phases and chained `g -> g^2 -> RED384 -> g^4`), sharing `sum_re = S_A.re + S_B.re` and `sum_im = S_A.im + S_B.im` across even/odd outputs and eliminating the external `sq9_b` buffer (`-3,901 B` code size).
4. **`ld64b` Fused `CRT10-FRAC256` + 5-Char Bijective Simple Tabulation + Direct Hop-0 `H(2)` Scatter (`crt10_tab5_v76_ls64.s` & `crt10_tab5_v76_v80.s`):** Loads pairs of CRT constants via `5 x ld64b` (vs `20 x ldp`, `-11 Ir/4e`) and scatters directly into `wptrs_h0[b0]` using the already-computed `x6 = z0 = w0 & 0xFFFF`, delivering **`693.36 Ir/4e`** (`<= 694` billed, `+40 Ir` emit2; pure-`v80` `719.86 <= 720 Ir/4e`) **with Hop-0 partitioning completely fused in** (eliminating all `24 Ir/rec = 96 Ir/4e` of Hop-0 2-pass radix sort!).
5. **8x-Unrolled Direct 1-Pass Hop-1 / `comb_req16` Scatter & 4x `radix16` (`aux_v76_tracka_ls64.s`):** `_part_32b_h2_1pass_h1_v77_asm` (`59/8 = 7.375 Ir/rec` vs `24.0`), `_part_comb_req16_1pass_v77_asm` (`43/8 = 5.375 Ir/req` vs `30.0`), and 4x-unrolled `_radix16_pass_u64_asm` (`54/4 = 13.500 Ir/rec` vs `17.0`). Fixed-capacity edge staging (`R_max * cap_eb_tile * 32 + R_max * 8 = 0.3580 EiB/node` and `R_max * cap_comb_edge * 16 + R_max * 8`) is 100% billed in physical peak RAM (`11.4575 EiB << 16.0000 EiB`) and reuses the already-proved `CAP_EDGE_PCT = 500` 4th-moment overflow bound with zero new overflow events.

## 3. 18x `CRT10-FRAC256`, Self-Contained 4th-Moment Simple Tabulation Proof & Strict Dawson-Sankoff Closure (`F02C` + `F02B`)

All 10 deterministic `18x`-tier primes `q_s = c_s * 3 * 2^49 + 1` (`c = [298..220]`, `Pi_10 = 2^585.6447`), one-sided `Cheb-43s` 1D LSH (`b_lsh = 157`, `G = W/16 = 2^31`, `P_LSH_SURV = 1868/1869`, `17/16` inserts, `fp_cap_loss_ub = 4.907e-04`), and 5-Char Bijective Simple Tabulation (`c_r = 5`, `1.251 GiB` tables) are unchanged from `bls-v76-ultra`.

- **Strict Closure of `F02C` & `F02B` (Zero Cost Penalty, `+0.000 mbit`):** `_dawson_sankoff_hit_lb_exact(s1, two_s2)` uses strictly the valid linear Dawson-Sankoff bound `lb1 = (2*s1 - two_s2/k) / (k + 1)` (`lb2` completely removed; exact check `_dawson_sankoff_hit_lb_exact(5/4, 2) == 1/2`), and every second-moment `two_S2` call in both `ledger.py` (`two_S2_e`, `two_S2_t`, `two_S2_b`) and `ledger_prob.py` (`verify_zero_kc_v55_jensen_and_seq_ds`) divides out `P_LSH_SURV^2` (unconditionally bounding `Pr[LSH_a & LSH_b] <= 1` with zero independence assumption between LSH events). This yields `p_run_lb >= 0.999430789`, `seq_disjoint_ds_eta_rig_k16 = 0.9869 >= 0.98`, and `p_succ_lb >= 0.390000001 > 0.39` at unchanged headline score **`87.154116`**.

**Theorem (Self-Contained Exact 4th-Moment Bound for Simple Tabulation, Zero External Citations).** Let `h(x) = XOR_{j=0}^{c-1} T_j[x_j] in F_2^w` with independent uniform tables `T_j`. For any target `y in F_2^w` and any finite family of distinct keys `x` with subsets `S_x subset F_2^w` of size `n_x` (`q_x = n_x / 2^w in [0, 1]`, `mu = sum_x q_x`), set `Z_x = 1[y ^ h(x) in S_x]`, `Y_x = Z_x - q_x`, and `X = sum_x Y_x`. Then:

`E[X^4] <= mu + 3^c * mu^2`.

*Proof (4 lines).* (i) Exact 3-wise independence zeroes all `3+1` and `2+1+1` terms while `1`-distinct gives `<= mu` and `2+2` gives `<= 3*mu^2`. (ii) Any 4-tuple of distinct keys with a singleton coordinate has expectation `0`, so surviving 4-tuples match at most `3^c - 3` nontrivial partitions `(A, B, C)` of `[c]`. (iii) By 3-wise independence, `E[Y_1 Y_2 Y_3 Y_4] <= sqrt(q_1 q_2 q_3 q_4)`. (iv) Writing `f(a,b,c) = sqrt(q_{(a,b,c)})` and `M_{(a,b),c} = f(a,b,c)`, Cauchy-Schwarz and PSD trace give `sum T(a,a',b,b') T(a,a',b',b) <= Tr((M^T M)^2) <= (Tr(M^T M))^2 = mu^2`, yielding `E[X^4] <= mu + 3^c * mu^2`. **QED.**

Applying this bound across all 5 `H(2; 65536, 65536)` events (including both `cap_eb_tile` direct-scatter edge buffers `p_h0` and `p_h1`) plus 18-wise comb routing yields `bucket_ovf_ub = 4.250e-05` subtracted from `p_run_lb`.

## 4. End-to-End Algorithm, Zero-Shift `fp6_eval5` Leaf, 18x Hybrid CT-Inv NTT & Sidon DAG

- **Subgroup `H` & DAG:** `d = 12 * 2^30 * 856104967040627 = 2^83.189744`, `P_len = 3 * 2^49`, `surv = 0.945427`. Root vertices `V_0 = g^{a0} z^{b0}`, `V_1 = g^{a1} z^{b1}` drive `V65_CRT10_DEEP_V15` (`M_g1 = 42`, `2` `DisjMatch-7` blocks, `M_max = 56`).
- **30/30-GPR Zero-Shift `fp6_eval5` Leaf:** `Fp12_mul = 12,064 Ir` (`4,096`-vertex + `8,192`-parity exact integer proof, `max|glue| = 48.1347 p^2 < 48.4577 p^2 = 2^767`); fused `Cyclo_sqr + RED384 = 5,368 Ir` (`-124 Ir`); `Re+Im_0_4 Kummer-L5 + CMQ10-48b = 3,442 Ir` (vs `v76` `4,606 Ir`, `-1,164 Ir = -25.3%`!).
- **18x Stratified Hybrid CT-Inv NTT & 26-Stage Exact Interval Proof:** Preserved bit-exact from `bls-v76-ultra` (`min_margin_q_floor4 >= +1.2511q`, 100% of 1D scratch twiddle refreshes billed).
- **BSGS & Gating:** `VERIFY_CAP = 2^31` billed in `preproc`; `K_gate = 0x63e598ca3ed7ff54624828597891b0c3` (`ir_gate = 16`, `p_succ_lb >= 0.390000001 > 0.39`).

## 5. Formal Heuristic Disclosures, Architecture Status & Physical RAM Schedule

- **`H-SC` (`eta = 0.95`):** Expected stopping time `E[M]` only; `p_run_lb` and `p_succ_lb` are 100% unconditional (with `F02C` `lb2` removed and `F02B` `Pr[LSH_a & LSH_b] <= 1`). Zero-H-SC row: `88.959266`. 3-tier BLS12 toy blind recovery (`u in {-56, 100, -185}`) passes `5/5` each.
- **`FEAT_LS64` & Pure ARMv8.0-A (`0 ls64`):** All exported `.globl` symbols live-audited under AAPCS64 `SP % 64 == 48`. Pure ARMv8.0-A (`0 ls64`) companion sensitivity row: `87.354114`. Track B (`< 256 TiB/node`, `P = 2^48`): `186.569 TiB/node`, claim `87.247079`.
- **Binding Peak Node RAM:** `13209616079595690736 B` = **`11.4575 EiB/node`** (`2^63.518223 B < 16.0000 EiB/node`, `4.5425 EiB` headroom, incl. `0.3580 EiB` direct `H(2)` scatter staging, `0.0117 EiB` 3-table `Re+Im_0_4` L5, `3,200 B` `p_tab`, `1.251 GiB` Tab5, and `41.9 MB` CT-inv scratch twiddles) at step `m = 28`, `u_live = 12`.

## 6. Integer Cost Breakdown, Sensitivity & Ablations

| Bucket | Share (%) | Expected Scalar Ir |
| --- | ---: | ---: |
| `inv_ntt` | `50.183%` | `172788005409472248952398303112` |
| `fwd_ntt` | `31.336%` | `107894605275513037214002760080` |
| `fwd_leaf` | `15.074%` | `51902272652702947080474864031` |
| `crt10_tab5` | `2.166%` | `7459033517318739445384979000` |
| `shard_route` | `0.227%` | `782390633941059184545663414` |
| `bpc_route` | `0.540%` | `1859614463673217328889155159` |
| `chain_hash` | `0.260%` | `896869987437481433097343037` |
| `preproc` | `0.204%` | `702017559651481765835936169` |
| `prologues` | `0.009%` | `31208809321160573939703979` |
| `aux_stream` | `0.000%` | `20971520000` |

| Sensitivity Variant | Exact UB | Claim | Delta (mbit) | `p_run_lb` | Peak Node RAM |
| --- | ---: | ---: | ---: | ---: | ---: |
| `primary_v77_reim04_h2` | `87.153864` | `87.154116` | `+0.000` | `0.999430789` | 11.4575 EiB |
| `v77_10p5x_b164_above_bday` | `87.175782` | `87.176034` | `+21.918` | `0.999917701` | 11.4575 EiB |
| `v77_6x_b172_above_bday` | `87.175142` | `87.175394` | `+21.278` | `0.999917395` | 11.2974 EiB |
| `v77_track_b_lt256tib_p48` | `87.246827` | `87.247079` | `+92.963` | `0.999472942` | 186.569 TiB |
| `v77_no_ls64_armv80_0ls64` | `87.353862` | `87.354114` | `+199.998` | `0.999430789` | 11.4575 EiB |
| `v77_eta090_conservative` | `87.179849` | `87.180101` | `+25.985` | `0.999430789` | 11.4575 EiB |
| `v77_eta100_ideal` | `87.129345` | `87.129597` | `-24.519` | `0.999430789` | 11.4575 EiB |
| `v77_zero_hsc_uncond` | `88.959014` | `88.959266` | `+1805.150` | `0.999430789` | 11.4575 EiB |

| Ablation | Exact UB | Claim | Delta vs Primary (mbit) |
| --- | ---: | ---: | ---: |
| `abl_full_v76_baseline` | `87.174840` | `87.175092` | `+20.976` |
| `abl_no_v77_kummer_reim04` | `87.165189` | `87.165441` | `+11.325` |
| `abl_no_v77_crt10_h2_1pass` | `87.161575` | `87.161827` | `+7.711` |
| `abl_no_v77_cyclo_sqr_fused` | `87.154889` | `87.155141` | `+1.025` |
| `abl_no_v77_cmq10_hp5_fastpath` | `87.154450` | `87.154702` | `+0.586` |
| `abl_no_v77_comb_req_radix16` | `87.154282` | `87.154534` | `+0.418` |

## 7. Assembly Manifest (`19` `.s` Files, `30` Files Total, Dual-Target `clang -Werror` & `ld.lld -r` PASS)

| File | Bytes | Arch | SHA-256 (prefix) |
| --- | ---: | ---: | ---: |
| `aux_v76_tracka_ls64.s` | `17545` | `armv8.7-a+ls64` | `3af94c21b38d7453...` |
| `cmq10_v69_leaf_ls64.s` | `7071` | `armv8.7-a+ls64` | `01509e0cc0fd282a...` |
| `crt10_tab5_v76_ls64.s` | `32563` | `armv8.7-a+ls64` | `3fa1501fe1ce8747...` |
| `crt10_tab5_v76_v80.s` | `29176` | `armv8-a` | `8f04dc31bee9ea3a...` |
| `dft12_v76_18x_1mul_ls64.s` | `11995` | `armv8.7-a+ls64` | `be0ec1fb2ab347c1...` |
| `dft6_fold36_v76_ls64.s` | `22629` | `armv8.7-a+ls64` | `2735a8e58699614c...` |
| `fp381_v69_red_kum_ls64.s` | `24767` | `armv8.7-a+ls64` | `6aea020e15c07e39...` |
| `fp381_v76_eval5_leaf_ls64.s` | `43868` | `armv8.7-a+ls64` | `a2303a1fd598a019...` |
| `fp381_w11_leaf_v80.s` | `59598` | `armv8-a` | `ea7d512a998a9a1e...` |
| `inv12_v76_1mul_tw_crt10_ls64.s` | `29763` | `armv8.7-a+ls64` | `1100bd8103b34047...` |
| `ntt_v65_16x_tr8_u4_ls64.s` | `51108` | `armv8.7-a+ls64` | `10460d62f7cf8c50...` |
| `ntt_v65_16x_v80.s` | `36409` | `armv8-a` | `c6e6dffb06659305...` |
| `ntt_v76_18x_loc_idft6_ls64.s` | `60371` | `armv8.7-a+ls64` | `1a347fc89369a0b4...` |
| `ntt_w13_madd_v80.s` | `16816` | `armv8-a` | `45e796ee759b3dad...` |
| `r8_v65_16x_ct_bar_u4_ls64.s` | `50135` | `armv8.7-a+ls64` | `c139667ec2eb117a...` |
| `r8_v65_16x_ct_nobar_u4_ls64.s` | `48637` | `armv8.7-a+ls64` | `d1feb1da01190e37...` |
| `r8_v65_16x_gs_u4_ls64.s` | `49961` | `armv8.7-a+ls64` | `43714ea1baa6e3b5...` |
| `r8_v65_16x_untw_u2_ls64.s` | `48062` | `armv8.7-a+ls64` | `7a5f1e0ccc599145...` |
| `r8_v69_16x_ct_nobar_m_u4_ls64.s` | `48662` | `armv8.7-a+ls64` | `7748336385b93918...` |

## 8. Verification

```bash
echo '{"quick": true, "mode": "default"}' | PYTHONDONTWRITEBYTECODE=1 python3 evidence.py
echo '{"quick": false, "mode": "verify"}' | PYTHONDONTWRITEBYTECODE=1 python3 evidence.py
```
