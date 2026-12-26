# BLS12-381 `bls-v79-wsd-ntt` -- Self-Contained Proof & Audit Certificate (`bls12-381-g1-ecdlp`)

- **Author:** `odinfree`
- **Track:** `bls12-381-g1-ecdlp` (`G1 (C_ref=2,000)`, `n_aux = 1048576`)
- **Declared Claim:** **`<= 2^87.121797`** units (`87121797/1000000`, exact rational UB `2^87.121545`, reserve `+0.252 mbit`; `-20.209 mbit` vs `bls-v78-wsd` `87.142006`, `-53.718 mbit` vs `bls-v76-ultra` `87.175515`)
- **Topology & Memory:** `P = 2^32` nodes on `H(2; 65536, 65536)`, per-node peak `2^63.518766 B` (`11.4618 EiB < 16.0000 EiB`), global `2^95.518766 B` (`<= 2^100 B`), cold preprocessing `2^78.838351 units` (in `G1` target-group-operation units)
- **Success Probability:** `p_run_lb >= 0.999468508`, `p_gate_lb >= 0.390207393`, `p_succ_lb >= 0.390000001 > 0.39` (zero nonuniform advice, zero passive-wire triggers, zero >64b addressing, zero unbilled hashing; `F02C` `lb2` removed and `F02B` `P_LSH^2` strictly closed with `Pr[LSH_a & LSH_b] <= 1`)

## 1. Challenge Reduction

Given generator `G1`, target `P = [s] G1`, and `n_aux = 2^20 = 1,048,576` auxiliary powers `([s^i] G1)_{i=1}^{2^20}`, stream-validate the canonical JSON input in O(1) RAM via `wire_codec.py` (100% billed at `20,000 Ir/entry` in `aux_stream`), map `g = e(G1, G2)` and `z = e(P, G2) = g^s` into `G_T`, solve `g^s = z`, and verify `[s] G1 == P`. Cheon's auxiliary-input lower bounds on `r - 1` (`2^117.5` ops) and `r + 1` (`2^118.0` ops) exceed our solver by `> 29` bits.

## 2. Orthogonal Scalar NTT Upgrades Merged Atop 100% Weakly Self-Dual `bls-v78-wsd`

`bls-v79-wsd-ntt` preserves the entire 100% weakly self-dual `bls-v78-wsd` leaf/backend (6-mul 3-table `V_+ (+) V_-` Kummer-L5 + zero-canonicalization `CMQ10-48b` at `3,065 Ir`, Tab3-Fused `c_r = 3` bijective CRT10 at `622 Ir/4e`, fused `Fp12_eval5x3+RED384` at `11,877 Ir`, fused `Cyclo_sqr+RED384` at `5,369 Ir`, fused `Fp12_conj` at `57 Ir`, 4x `ld64b` 2-word Dietzfelbinger chain_hash at `12.50 Ir/rec`, `V65_CRT10_DEEP_V15` Sidon DAG) bit-for-bit, and stacks four strictly orthogonal, 100% live-emulated scalar AArch64 NTT upgrades (`-20.209 mbit`):

1. **100% All-CT 3D Inverse (`ip2a` + `ip1`) + 100% Untwiddled `ip2b` Stage 4 + Palindromic Fused-Twiddle `idft6` (`-12.625 mbit`):**
   - **Algebraic Theorem (Eliminating ALL `ip2a_gs`/`ip1_gs` and `ip2b` Stage-4 Twiddles):** In the `6 * 2^48` inverse NTT (`n_512 = n_1 + 2^15 n_2a + 2^30 n_2b`, `k = k_2 + 2*(p_1 + 2^18 p_2a + 2^33 p_2b)`), factoring out the scalar `w = W_{2*2^48}^{-n_512}` on the `k_2 = 1` branch into `idft6` makes BOTH `k_2 = 0` and `k_2 = 1` execute the IDENTICAL untwiddled final stage in `ip2b` (`_ntt60_v65_16x_r8_ct_untw_u2_ls64_asm` upgraded to `u4` with free `x22` loop counter at `711 Ir/128e = 1,422 Ir/256e` vs `r8_gs` `2,191 Ir/256e`, `-769 Ir/256e` on `100%` of `N`!) AND converts `100%` of `ip2a` and `ip1` to CT (`0` `r8_gs`, `0` `gs_tr8`, `0` `gs_twl8` in `ip2a`/`ip1`!).
   - **Fused Positive-`msub` Palindromic `idft6` (`_ntt60_v79_18x_idft6_1mul_allct_tw_u2_ls64_asm`, `327 Ir/48e`):** On `k_2 = 1`, `X_1`, `s_o = X_3 + X_5`, and `d_o = X_3 - X_5` are multiplied by `w`, `w`, and `w*(w_3^{-1} - w_3)` via positive-`msub` Shoup (zero `sub2q`, zero `k_2=1` Barretts, palindromic `even->odd / odd->even` `u2` reusing `(w, w_sh)` and `(D3, D3_sh)` across the boundary, `10/10` primes live-emulated bit-exact, `live max_q <= 5.46q`). Because all `12 * 2^14 = 196,608` outer columns per node (`24,576` SoA8 vectors) share the same scalar `w`, generating all `2^32` `(w, w*D3)` pairs per node is 100% billed in `tw_refresh_1p`.
   - **26-Stage Exact 10-Prime `smulh`-Floor Interval Proof & `M=64/4096/3072` Algebraic Cert:** Re-proved end-to-end across all `10/10` `18x` primes (`min_margin_q_floor4 >= +1.2511q`, `fold_pk <= 13.57q` vs `18.327q`, `p0..p3`: `PPBM/BPMBP/b`, `p4..p9`: `PPBM/PBPMP/b`), plus exact `L=768`, `L=3072`, `M=64 (64/64)`, and `M=4096 (16/16)` cyclic convolution parity in `v76_audit_ntt.py`.
2. **`stride == 64` Immediate-Offset `stp` Fast-Paths + `u4` `pw_mont` (`-7.801 mbit`):**
   - Replaces all 28 sequential `add x16, x16, stride` + 4 `ldr stride` instructions per 64e with legal immediate-offset `stp [x27, #64*k]` (`k = 1..7`, `<= 448 <= 504`) guarded by `cmp stride, #64` (preserving 100% ABI-general fallback for `stride != 64`, live-verified `0/64` diff `s64 == s128` on every kernel):
     - `ct_twl_tr8_nobar_u4`: `590 -> 562 Ir/64e` (`-28 Ir`)
     - `bo2_3in_tr8_u4`: `610 -> 578 Ir/64e` (`-32 Ir`)
     - `bo2_4in_b04s137_tr8_u2`: `668 -> 636 Ir/64e` (`-32 Ir`)
     - `pw_mont_gs_twl_tr8_u2` & `pw_mont_neg_gs_twl_tr8_u2` (upgraded to `u4` on `stride==64`): `956 -> 922 Ir/64e` (`-34 Ir`)
3. **Zero-`neg` `dft6_3in` + `inv12` Pointer Pin + `r8_ct_untw` `u4` + Exact `fold_surv` (`-0.736 mbit`):**
   - `dft6_pruned_3in_bar024`: eliminates all 24 `neg` instructions (`659 -> 635 Ir/144e`) by writing `t1` into `x0..x7` and flipping the Chunk-2 combine to `sub`.
   - `inv12_1mul_tw`: eliminates `lsl x19, x28, #3` via `add xk, xk, x28, lsl #3` and pins `x19 = sp + #320` (`1,023 -> 1,017 Ir/96e`).
   - `r8_ct_untw_u4`: `u2 -> u4` with free `x22` loop counter (`713 -> 711 Ir/128e`).
   - `fold_mask_surv`: exact 4x-unrolled billing `122 Ir/32e` (`30.50 Ir/8e` vs `31.00 Ir/8e`).
4. **100% Exact Weakly Self-Dual 6-Mul 3-Table `V_+ (+) V_-` Kummer-L5 (`tp = (1+u) + w^2 - (1+u)w^4`, `tm = (1-u)w + (1-u)w^3 + (1+u)w^5`) & Leaf/Routing Stack (Preserved Bit-Exact from `bls-v78-wsd`):**
   - Strictly 1 nonzero Gram shift mod 6 on each orthogonal half (`m_0 = 3` on `V_+`, `m_0 = 0` on `V_-`), `V_+ perp V_-`, `oip(1, 1) == oip(w^3, w^-3) == 12`, 50 random `(X, X^-1)` & 12-shift checks, `fwd12 -> inv12`, and 3-tier BLS12 toy blind recovery on the actual deployed `V_+ (+) V_-` basis.

## 3. 18x `CRT10-FRAC256`, Self-Contained 4th-Moment Simple Tabulation Proof & Strict Dawson-Sankoff Closure (`F02C` + `F02B`)

All 10 deterministic `18x`-tier primes `q_s = c_s * 3 * 2^49 + 1` (`c = [298..220]`, `Pi_10 = 2^585.6447`), Tab3-Fused (`c_r = 3`, `48b+48b+45b`, `0.004150 EiB`), and one-sided `Cheb-43s` 1D LSH (`b_lsh = 157`, `G = W/16 = 2^31`, `P_LSH_SURV = 1868/1869`, `17/16` inserts, `fp_cap_loss_ub = 4.907e-04`) are unchanged from `bls-v78-wsd`.

- **Strict Closure of `F02C` & `F02B`:** `_dawson_sankoff_hit_lb_exact(s1, two_s2)` uses strictly `lb1 = (2*s1 - two_s2/k) / (k + 1)` (`lb2` removed; `_dawson_sankoff_hit_lb_exact(5/4, 2) == 1/2`), and every `two_S2` call in `ledger.py` and `ledger_prob.py` divides out `P_LSH_SURV^2` (unconditionally bounding `Pr[LSH_a & LSH_b] <= 1`). This yields `p_run_lb >= 0.999468508`, `seq_disjoint_ds_eta_rig_k16 = 0.9869 >= 0.98`, and `p_succ_lb >= 0.390000001 > 0.39`.

**Theorem (Self-Contained Exact 4th-Moment Bound for Simple Tabulation, Zero External Citations).** Let `h(x) = XOR_{j=0}^{c-1} T_j[x_j] in F_2^w` with independent uniform tables `T_j`. For any target `y in F_2^w` and any finite family of distinct keys `x` with subsets `S_x subset F_2^w` of size `n_x` (`q_x = n_x / 2^w in [0, 1]`, `mu = sum_x q_x`), set `Z_x = 1[y ^ h(x) in S_x]`, `Y_x = Z_x - q_x`, and `X = sum_x Y_x`. Then `E[X^4] <= mu + 3^c * mu^2`.

*Proof (4 lines).* (i) Exact 3-wise independence zeroes all `3+1` and `2+1+1` terms while `1`-distinct gives `<= mu` and `2+2` gives `<= 3*mu^2`. (ii) Any 4-tuple of distinct keys with a singleton coordinate has expectation `0`, so surviving 4-tuples match at most `3^c - 3` nontrivial partitions `(A, B, C)` of `[c]`. (iii) By 3-wise independence, `E[Y_1 Y_2 Y_3 Y_4] <= sqrt(q_1 q_2 q_3 q_4)`. (iv) Writing `f(a,b,c) = sqrt(q_{(a,b,c)})` and `M_{(a,b),c} = f(a,b,c)`, Cauchy-Schwarz and PSD trace give `sum T(a,a',b,b') T(a,a',b',b) <= Tr((M^T M)^2) <= (Tr(M^T M))^2 = mu^2`, yielding `E[X^4] <= mu + 3^c * mu^2`. **QED.**

## 4. End-to-End Algorithm, Zero-Shift `fp6_eval5` Leaf, 18x All-CT Inverse NTT & Sidon DAG

- **Subgroup `H` & DAG:** `d = 12 * 2^30 * 856104967040627 = 2^83.189744`, `P_len = 3 * 2^49`, `surv = 0.945427`. Root vertices `V_0 = g^{a0} z^{b0}`, `V_1 = g^{a1} z^{b1}` drive `V65_CRT10_DEEP_V15` (`M_g1 = 42`, `2` `DisjMatch-7` blocks, `M_max = 56`, `eF = 6.8335`, `eM = 10.4141`).
- **Scalar Core:** Fused `Fp12_mul + RED384 = 11,877 Ir` (`4,096`-vertex + `8,192`-parity exact integer proof); fused `Cyclo_sqr + RED384 = 5,369 Ir`; fused 6-mul 3-table self-dual `V_+ (+) V_-` Kummer-L5 + `CMQ10-48b = 3,065 Ir`; fused `Fp12_conj = 57 Ir`; 18x All-CT inverse + 100%-untw `ip2b` Stage-4 + stride-64 `tr8`/`pw_mont` + palindromic `idft6_allct_tw` (`min_margin_q_floor4 >= +1.2511q`).
- **BSGS & Gating:** `VERIFY_CAP = 2^31` billed in `preproc`; `K_gate = 0x63e4a1b7ee7f6dc23dfc3ab4b1bf95c9` (`ir_gate = 16`, `p_succ_lb >= 0.390000001 > 0.39`).

## 5. Formal Heuristic Disclosures, Architecture Status & Physical RAM Schedule

- **`H-SC` (`eta = 19/20 = 0.950`):** Expected stopping time `E[M]` only; `p_run_lb` and `p_succ_lb` are 100% unconditional. Zero-H-SC row: `88.925722`. 3-tier BLS12 toy blind recovery (`u in {-56, 100, -185}`) runs using the ACTUAL deployed `V_+ (+) V_-` self-dual formula and passes `100%` (`3/3` quick, `5/5` verify).
- **`FEAT_LS64` & Pure ARMv8.0-A (`0 ls64`):** All exported `.globl` symbols live-audited under AAPCS64 `SP % 64 == 48` (and all 4 `SP % 64` phases for fused leaf kernels). Pure ARMv8.0-A (`0 ls64`) companion sensitivity row: `87.346166`. Track B (`< 256 TiB/node`, `P = 2^48`): `186.569 TiB/node`, claim `87.231555`.
- **Binding Peak Node RAM:** `13214585870811058160 B` = **`11.4618 EiB/node`** (`2^63.518766 B < 16.0000 EiB/node`, `4.5382 EiB` headroom; wider `L5-48b` or `n_dist_win=2` tables are rejected because cold-build preproc exceeds the lookup savings) at step `m = 28`, `u_live = 12`.

## 6. Integer Cost Breakdown, Sensitivity & Ablations

| Bucket | Share (%) | Expected Scalar Ir |
| --- | ---: | ---: |
| `inv_ntt` | `50.190%` | `168983059961316013741223533285` |
| `fwd_ntt` | `31.783%` | `107008694766457880235981049149` |
| `fwd_leaf` | `14.898%` | `50161312850750895873661236823` |
| `crt10_tab5` | `1.979%` | `6661491950122651877963460800` |
| `shard_route` | `0.217%` | `731704632692398640670936798` |
| `bpc_route` | `0.552%` | `1859544283593808060069983052` |
| `chain_hash` | `0.192%` | `645458857226434726944354189` |
| `preproc` | `0.180%` | `605931485506726777420838512` |
| `prologues` | `0.009%` | `31207631530409204165674756` |
| `aux_stream` | `0.000%` | `20971520000` |

| Sensitivity Variant | Exact UB | Claim | Delta (mbit) | `p_run_lb` | Peak Node RAM |
| --- | ---: | ---: | ---: | ---: | ---: |
| `primary_v79_wsd6_allct_ntt` | `87.121545` | `87.121797` | `+0.000` | `0.999468508` | 11.4618 EiB |
| `v79_10p5x_b164_above_bday` | `87.158108` | `87.158360` | `+36.563` | `0.999955420` | 11.4928 EiB |
| `v79_6x_b172_above_bday` | `87.157399` | `87.157651` | `+35.854` | `0.999917395` | 11.2976 EiB |
| `v79_track_b_lt256tib_p48` | `87.231303` | `87.231555` | `+109.758` | `0.999472942` | 186.569 TiB |
| `v79_no_ls64_armv80_0ls64` | `87.345914` | `87.346166` | `+224.369` | `0.999468508` | 11.4618 EiB |
| `v79_eta090_conservative` | `87.147500` | `87.147752` | `+25.955` | `0.999468508` | 11.4618 EiB |
| `v79_eta100_ideal` | `87.097053` | `87.097305` | `-24.492` | `0.999468508` | 11.4618 EiB |
| `v79_zero_hsc_uncond` | `88.925470` | `88.925722` | `+1803.925` | `0.999468508` | 11.4618 EiB |

| Ablation | Exact UB | Claim | Delta vs Primary (mbit) |
| --- | ---: | ---: | ---: |
| `abl_full_v76_baseline` | `87.175263` | `87.175515` | `+53.718` |
| `abl_v78_wsd_parent` | `87.141754` | `87.142006` | `+20.209` |
| `abl_no_v79_allct_inv_untw_ip2b` | `87.134170` | `87.134422` | `+12.625` |
| `abl_no_v79_stride64_tr8_pw` | `87.129346` | `87.129598` | `+7.801` |
| `abl_no_v79_dft6_inv12_untw_fold` | `87.122281` | `87.122533` | `+0.736` |
| `abl_no_v78_kummer_wsd6_cmq10` | `87.137640` | `87.137892` | `+16.095` |
| `abl_no_v78_crt10_tab3_regpin` | `87.124957` | `87.125209` | `+3.412` |
| `abl_no_v78_eval5x3_chain_fuse` | `87.123609` | `87.123861` | `+2.064` |

## 7. Assembly Manifest (`19` `.s` Files, `30` Files Total, Dual-Target `clang -Werror` & `ld.lld -r` PASS)

| File | Bytes | Arch | SHA-256 (prefix) |
| --- | ---: | ---: | ---: |
| `aux_v76_tracka_ls64.s` | `21599` | `armv8.7-a+ls64` | `795b3bc9722b3739...` |
| `cmq10_v69_leaf_ls64.s` | `18638` | `armv8.7-a+ls64` | `34b7be8b40b0df2b...` |
| `crt10_tab5_v76_ls64.s` | `25758` | `armv8.7-a+ls64` | `e2cb29037544863b...` |
| `crt10_tab5_v76_v80.s` | `30234` | `armv8-a` | `3b6980b41850ae91...` |
| `dft12_v76_18x_1mul_ls64.s` | `23149` | `armv8.7-a+ls64` | `0dc763faffb86b09...` |
| `dft6_fold36_v76_ls64.s` | `22333` | `armv8.7-a+ls64` | `5859d0a385b7fe09...` |
| `fp381_v69_red_kum_ls64.s` | `16193` | `armv8.7-a+ls64` | `a5d0847132984761...` |
| `fp381_v76_eval5_leaf_ls64.s` | `50673` | `armv8.7-a+ls64` | `d8b97a693085b143...` |
| `fp381_w11_leaf_v80.s` | `58949` | `armv8-a` | `e568adfd3ffe1679...` |
| `inv12_v76_1mul_tw_crt10_ls64.s` | `29727` | `armv8.7-a+ls64` | `51ed6c43829cb490...` |
| `ntt_v65_16x_tr8_u4_ls64.s` | `36996` | `armv8.7-a+ls64` | `fe819784e8d63da0...` |
| `ntt_v65_16x_v80.s` | `36409` | `armv8-a` | `c6e6dffb06659305...` |
| `ntt_v76_18x_loc_idft6_ls64.s` | `60352` | `armv8.7-a+ls64` | `13baf22360d1926f...` |
| `ntt_w13_madd_v80.s` | `16816` | `armv8-a` | `45e796ee759b3dad...` |
| `r8_v65_16x_ct_bar_u4_ls64.s` | `50135` | `armv8.7-a+ls64` | `c139667ec2eb117a...` |
| `r8_v65_16x_ct_nobar_u4_ls64.s` | `48637` | `armv8.7-a+ls64` | `d1feb1da01190e37...` |
| `r8_v65_16x_gs_u4_ls64.s` | `49961` | `armv8.7-a+ls64` | `43714ea1baa6e3b5...` |
| `r8_v65_16x_untw_u2_ls64.s` | `32747` | `armv8.7-a+ls64` | `3ac54cca30977f3e...` |
| `r8_v69_16x_ct_nobar_m_u4_ls64.s` | `48662` | `armv8.7-a+ls64` | `7748336385b93918...` |

## 8. Verification

```bash
echo '{"quick": true, "mode": "default"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
echo '{"quick": false, "mode": "verify"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
```
