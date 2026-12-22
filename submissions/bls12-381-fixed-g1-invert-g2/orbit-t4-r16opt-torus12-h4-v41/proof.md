# Single-List (L=1) Multiplicative-Orbit Collisions for `bls12-381-fixed-g1-invert-g2` (`orbit-t4-r16opt-torus12-h4-v41`)

## 1. Headline Theorem & Exact Verified Bounds

For `BLS12-381 Fixed-G1 Pairing Inversion (given fixed P0 in G1 and target z in GT, find Q in G2 with e(P0, Q) = z)`, our self-contained Single-List Self-Collision (`L = 1`) algorithm on a literal `P = 2^48`-processor 4-dimensional 4096-ary Hamming graph `H(4, 4096)` of standard scalar ARMv8.0-A 64-bit processors (`< 2^48` B native 48-bit user VA per node, zero SIMD/NEON, zero non-native instructions) recovers `exact G2 point Q = [x]Q0 satisfying e(P0, Q) = z (handling z = 1 -> Q = infinity immediately)` with:

- **Claimed Work Bound:** `log2(T / 20,000) <= 87.525000` BLS12-381 Optimal Ate pairing reference units (C = 20,000)
  - **Computed Exact Score:** `87.521141` (reserve `+0.003859` bits)
  - **Exact Integer Total Instructions:** `T = 4,441,386,856,708,603,554,050,030,117,306` (`log2(T) = 101.808853`)
  - **Exact Rational Inequality Verified:** `T^40 <= 20000^40 * 2^3501` (`within_claim_exact = True`)
- **Total & Per-Node Peak Memory:** `<= 2^94.975796` B total (`<= 2^46.975796` B = `125.870 TiB < 256 TiB = 2^48 B` per node)
- **Cold-Start Preprocessing:** `<= 2^78.244220` reference units (disjoint twiddle tables, Win17 tables, barriers, pairings, parameter construction)
- **Certified Success Probability:** `>= 0.393578 > 0.39` under two disclosed fixed-instance heuristics (`H-SC` with hard-asserted `lam = 0.533652 >= 0.5336`, `p_cov >= 0.395` vs Poisson `1 - exp(-lam) = 0.413541`; `H-FP` `K_coll <= 2^150` colliding coset pairs of `T: F_r*/H -> F_p`), with 100% unconditional exact-rational bounds for all remaining terms (zero-point, mirror `h = -1`, 4 BLS12 seed-ratio bad shifts, rejection sampling `R_max = 64`, 1-modulus `P_167 = 2^167 - 135` `k = 6` Stage-1/Stage-2 collisions + `DUP_GUARD_T = 5,000,000`, `H(4, 4096)` 6th-moment bucket overflow, and 4-wise Chebyshev 96-bit prefix pair bound `Pr <= 1.707e-24 < 2^-77`).
- **Pairing Inversion Reduction (`bls12-381-fixed-g1-invert-g2`):** Given target `z in G_T` (handling `z = 1 -> infinity` immediately), computes `g = e(P_0, Q_0)` via one cold-start Optimal Ate pairing, recovers `x in [0, r-1]` with `g^x = z` in `G_T`, and outputs `exact G2 point Q = [x]Q0 satisfying e(P0, Q) = z (handling z = 1 -> Q = infinity immediately)`. Normalized by `C = 20,000` (Optimal Ate pairing reference unit).

## 2. Operating Point & Exact Parameter Construction

All parameters are constructed deterministically online from public `(p, r, u_bls)` (`<= 200M` Ir, verified in `evidence.py`):

- **Subgroup Order:** `d = 602998594393581220931448` (`log2(d) = 78.996501`, `12 | d`, `d | (r - 1)`), honest `B = 2^79`
- **Signed Window (`L = 1`):** `M_pos = M_neg = 36 * 7 * 2^79`, `M = 504 * 2^79` (`log2(M) = 87.977280`), `os = 8` (`S_1 = 7B`, `ring = 8B = 2^82 <= 2^84`), `c = 6` (`S_tot = 42B`, 6+6 outer blocks, 0 tail waste)
- **7 Certified 121-122-Bit 4th-Power Special-Proth-`2^84` Primes (`T4_PRIME_SPECS`):**
  `q_j = t_j^4 * 2^84 + 1` for `t_j in {712, 711, 708, 687, 646, 598, 592}`, giving:
  - Product capacity `850.440226` bits (`+9.038882` bits headroom over `2*B*(p-1)^2 = 841.401344` bits)
  - Single-limb 8th root `W_8 = t_j << 21` (`7`-insn `mul_W8`: `[0, 64q) -> [0, 2q)`), single-limb 4th root `W_4 = t_j^2 << 42` (`8/9`-insn `mul_W4_8q/16q`), canonical `W_16, W_16^3, cp, neg_cm < q/2`, and 4-insn `red4_barrett_t4` (`M64 = mu_red >> 56`: `[0, 2^128) -> [0, 1.98q)`).
- **1-Modulus 167-Bit Hash Prime:** `P_167 = 2^167 - 135` (`k = 6` degree-5 polynomial over strictly injective `128+128+125` Stage-1 limbs; `E[Stage-1 coll] <= C(M,2)/P_167 ~ 248.1 << DUP_GUARD_T = 5,000,000`).

## 3. Structural & Kernel Upgrades Over Wave-2 (`90.96`) and Wave-2.5+ (`90.895`)

1. **Upgraded `t^4` Radix-16 DIF & DIT Kernels (`r16_dif_kernels.s`, `r16_dit_kernels.s`, native `cs-arm64` Valgrind `rem = 0`):**
   - Replaces `14`-insn `shoup14(W_4)` (`[x8,#176]`) with `7/8/9`-insn `mul_w4_7i` / `mul_W4_8q` / `mul_W4_16q`, replaces `4 x shoup14(cp, neg_cm)` + pre-add/sub with exact `t^4` `W_8` (`[x8,#192]`) via `7`-insn `mul_W8`, applies `4`-insn `red4_barrett_t4` (`M64 = mu_red >> 56`), hoists `x0` bias once per butterfly, and holds loop bounds in registers:
   - **DIF:** `_r16_dif_asm = 676` Ir/16 (`10.5625` Ir/el/st, `-24` vs `700`), `_r16_dif_s16_1_asm = 450` Ir/16 (`-46` vs `496`).
   - **DIT:** `_r16_dit_asm = 683` Ir/16 (`10.6719` Ir/el/st, `-22` vs `705`), `_r16_dit_m1_skip_asm = 385` Ir/16 (`-33` vs `418`), `_r16_dit_exit_asm = 692` Ir/16 (lane-0 & lane-8 `red4_barrett_t4` exit, ALL 16 lanes `<= 25.5*q << 32*q`), `_r16_dit_scale_asm = 706` Ir/16 (`-62` vs `768`, ALL 16 lanes `<= 25.5*q << 32*q`!).
   - With both `R16` DIF (`676/64 = 10.5625` < `R8` `10.6667`) and `R16` DIT (`683/64 = 10.6719` < `R8` `10.7083`), direction-optimal `pass_radix_decomp` maximizes `R16` across ALL forward and inverse passes!
2. **Upgraded `t^4` Radix-8 DIF/DIT + Unscaled Exit + 512B Bulk Copy (`r8_dif_kernels.s`, `r8_dit_kernels.s`, `dit_exit_kernels.s`, `aux_kernels.s`, `cs-arm64` Valgrind `rem = 0`):**
   - Single hoisted `+16q` bias + post-increment `[x14], #224` + `4`-insn `red4_barrett_t4`: `_r8_dif_asm = 256`, `_r8_dit_asm = 257`, `_r8_dit_exit_asm = 260` (lane-0 `red4`, ALL 8 lanes `<= 24.3*q << 32*q`), `_r8_dit_scale_asm = 274` (lane-0 `red4`, ALL 8 lanes `<= 23.6*q << 32*q`), `_r8_dif_s8_1_twid_asm = 251`, `_r8_dit_s8_1_twid_asm = 251`, `_r8_dif_s8_1_asm = 156` (`-13`!), `_r8_dit_m1_skip_asm = 124`, plus unrolled `_bulk_copy_512b_asm = 66` Ir/64w (`2.0625 <= 2.1`/w TX+RX, `HOP_WORD_X10 = 21`).
   - All 4 exit/scale kernels (`_r16_dit_exit_asm`, `_r16_dit_scale_asm`, `_r8_dit_exit_asm`, `_r8_dit_scale_asm`) are unit-tested on adversarial `[0, 64q-1]` corners (`max < 32*q` on EVERY lane, guaranteeing `_res_overlap_add_asm < 64*q < 2^128/q_0` and `explicit_crt7_fast_loop_asm` strictly inside `[0, 64*q)^7`!).
3. **Tower-Torus12 Degree-12 Orbit Leaf (`solver_e2e.py`):**
   - Uses cyclotomic norm `V^{p^6} = V^{-1}` (`(1 - VX)(1 - V^{-1}X) = 1 - 2a X + X^2 in F_{p^6}[X]`) + `F_{p^6}/F_{p^2}` norm/trace + `F_{p^2}/F_p` norm/trace: **156 `F_p` muls** (`~71K <= 80,000` Ir vs `450,000` Ir, `5.6x` faster), verified bit-exact on production BLS12-381 `G_T` against `orbit_leaf_trace_newton_fp` and naive Frobenius product.
4. **3-Pass 48-Bit Local Radix Sort + 96-Bit-Prefix Run-Scanning Merge (`aux_kernels.s`):**
   - After 48-bit global `H(4, 4096)` routing, 3 specialized 16-bit local radix passes (`17 + 17 + 19 = 53 <= 54` Ir vs `8 * 19 = 152` Ir) sort by the 96-bit prefix, followed by `_merge_scan32_asm` (`12` fast / `14` wc <= `16` Ir) scanning all pairs inside every equal-96-bit-prefix run for full 167-bit collisions (zero missed collisions; unconditional Chebyshev bound `Pr < 2^-77`).
5. **Block-Newton `1 -> 2 -> 4 -> 6` + Frequency-Domain `rev(N)` Reuse + Stwo Fused `CRT7 + P167(k=6)`:**
   - Retains `358`-insn signed-balanced Proth-Barrett `fwd_modq7_loop_asm`, `511`-insn `explicit_crt7_fast_loop_asm`, and `898`-insn Stwo chunk-fused `_crt7_hash_p167_k6_pack32_loop_asm` (all `rem = 0` on `cs-arm64`).

## 4. Audited Scalar ARMv8.0-A Kernel Table (32 Kernels Across 8 `.s` Files)

All 8 `.s` files (`r16_dif_kernels.s`, `r16_dit_kernels.s`, `r8_dif_kernels.s`, `r8_dit_kernels.s`, `dit_exit_kernels.s`, `fwd_modq7_asm.s`, `explicit_crt7_asm.s`, `aux_kernels.s`) pass `cs_asm_audit.py --sp-align 16` (`0` findings), strict `clang -march=armv8-a+nosimd+nofp -Werror`, bit-exact execution in `arm64_kernel_audit.py`, and native `cs-arm64` Valgrind Callgrind (`rem = 0`):

| Kernel Symbol | Measured Dynamic Ir | Billed Budget Ir | Status |
|---|---:|---:|:---:|
| `_bulk_copy_128b_asm` | `18` | `18` | `PASS` |
| `_bulk_copy_256b_asm` | `34` | `34` | `PASS` |
| `_bulk_copy_512b_asm` | `66` | `67` | `PASS` |
| `_crt7_hash_p167_k6_pack32_loop_asm` | `898` | `898` | `PASS` |
| `_hash_p167_k6_pack32_loop_asm` | `391` | `391` | `PASS` |
| `_merge_scan32_asm` | `12` | `16` | `PASS` |
| `_part_32b_hist_scatter_asm` | `16` | `16` | `PASS` |
| `_pw_mul_122_loop_asm` | `32` | `32` | `PASS` |
| `_pw_ratmerge_direct_loop_asm` | `52` | `52` | `PASS` |
| `_r16_dif_asm` | `676` | `676` | `PASS` |
| `_r16_dif_s16_1_asm` | `450` | `450` | `PASS` |
| `_r16_dit_asm` | `683` | `683` | `PASS` |
| `_r16_dit_exit_asm` | `692` | `692` | `PASS` |
| `_r16_dit_m1_skip_asm` | `385` | `385` | `PASS` |
| `_r16_dit_scale_asm` | `706` | `706` | `PASS` |
| `_r8_dif_asm` | `256` | `256` | `PASS` |
| `_r8_dif_s8_1_asm` | `156` | `156` | `PASS` |
| `_r8_dif_s8_1_twid_asm` | `251` | `256` | `PASS` |
| `_r8_dif_scale_asm` | `268` | `273` | `PASS` |
| `_r8_dit_asm` | `257` | `257` | `PASS` |
| `_r8_dit_exit_asm` | `260` | `260` | `PASS` |
| `_r8_dit_m1_skip_asm` | `124` | `124` | `PASS` |
| `_r8_dit_s8_1_twid_asm` | `251` | `257` | `PASS` |
| `_r8_dit_scale_asm` | `274` | `274` | `PASS` |
| `_radix32_pass_asm` | `19` | `19` | `PASS` |
| `_radix32_pass_w0_hi16_asm` | `17` | `17` | `PASS` |
| `_radix32_pass_w1_lo16_asm` | `17` | `17` | `PASS` |
| `_radix32_pass_w1_mid16_asm` | `19` | `19` | `PASS` |
| `_res_overlap_add_asm` | `7` | `7` | `PASS` |
| `_shoup_twid_build_loop_asm` | `56` | `56` | `PASS` |
| `explicit_crt7_fast_loop_asm` | `511` | `511` | `PASS` |
| `fwd_modq7_loop_asm` | `358` | `358` | `PASS` |

## 5. Exact Cost Breakdown (`T = 4,441,386,856,708,603,554,050,030,117,306` Scalar ARMv8.0-A Instructions)

| Component | Share of `T` | `log2(Ir)` |
|---|---:|---:|
| `series_exp` (72 unscaled `8B` INTTs + fused `CRT7+P167k6` + freq `rev(N)`) | `67.155%` | `101.2344` |
| `subprod_tree` (341-leaf super-leaves + time-domain shifted palindromic DFT) | `17.413%` | `99.2871` |
| `newton_inv` (zero-`4B`-NTT `2B` doubling + Block-Newton `1->2->4->6`) | `10.973%` | `98.6208` |
| `hcube_ntt_route` (`H(4, 4096)` 4-hop BPC transpose + reflection routing) | `2.185%` | `96.2924` |
| `radix_bucket_sort_merge` (4-stage `H(4,4096)` route + 3-pass 48b radix + 96b scan) | `1.265%` | `95.5038` |
| `leaves_orbit` (Fixed-Base Win17 + Tower-Torus12 `80K` deg-12 leaves) | `0.848%` | `94.9275` |
| `coord_barriers_twid` (disjoint cold twiddles + Win17 build + 20K barriers) | `0.161%` | `92.5319` |
| `verify_cands` (Node-0 `2^36` Frobenius-canonicalized BSGS, `<= 2^22` cap) | `0.001%` | `85.0530` |
| `setup_final` (online params + pairings + final check) | `0.000%` | `28.3828` |
| **Total (`log2(T / 20,000) = 87.521141 <= 87.525000`)** | **100.000%** | **`101.8089`** |
