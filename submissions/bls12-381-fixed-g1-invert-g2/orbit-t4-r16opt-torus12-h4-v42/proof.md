# Self-Contained Classical Complexity Proof for `bls12-381-fixed-g1-invert-g2` (`orbit-t4-r16opt-torus12-h4-v42`)

## 1. Headline Theorem, Target Scope, and `classical-group-work-v2` Summary

### 1.1 Target Scope (`bls12-381-fixed-g1-invert-g2`, FAPI-1)

The challenge independently samples $b \sim \operatorname{Unif}(\{1,\dots,r-1\})$ and $a \sim \operatorname{Unif}(\{0,\dots,r-1\})$, sets $P = [b]P_0 \in G_1 \setminus \{\infty\}$ and $z = e(P, Q_0)^a \in G_T$ (including $z = 1$ when $a = 0$), and supplies **only** canonical UTF-8 JSON `{"P": ..., "z": [...]}` (no $a$, $b$, preimage, coins, auxiliary powers, or $n$ parameter). Crucially, `P` is an **independently uniform arbitrary nonidentity point in `G1`** fixed for that instance -- **not** chosen by the solver and **not** fixed to `P0` across instances. A valid output is canonical JSON `{"Q": ...}` encoding $Q \in G_2$ (`null` iff `z = 1`) satisfying $e(P, Q) = z$ across all 12 polynomial-basis `Fp` coordinates for **that exact supplied `P`** (substituting another `P` or returning a scalar is invalid).

### 1.2 Machine Model, Cost Normalization, and Claim Table

The attack executes single-target, cold-start (zero future-target amortization, zero nonuniform advice) on $P = 2^{48}$ standard **scalar ARMv8.0-A 64-bit GPR-only** processors (zero SIMD/NEON/FP/SVE/non-native instructions) connected as the 4D 4096-ary Hamming graph $H(4, 4096)$ ($s = 4$, $R = 4096 = 2^{12}$, $b = 12$ bits/coord, degree $16{,}380$, native 48-bit user VA $= 256\text{ TiB}$/node).

Per `tracks/classical-group-work-v2.json` and `tracks/docs/COST_MODEL.md`, all work across all $P$ processors is summed into exact scalar ARMv8.0-A instructions $T$ ($H = 0$ separate reference ops, zero double-counting) and divided by **$C = 20{,}000$ scalar AArch64 instructions per BLS12-381 dense `Fp12` multiplication** (rounded from pinned `blst_fp12_mul` $= 22{,}996$ Ir):

| Field (`classical-group-work-v2`) | Value | Exact Basis |
| --- | ---: | --- |
| `time_log2` (claimed bound) | `87.525000` | Computed `87.521141` (`+0.003859` b reserve); $T^{40} \le 20{,}000^{40} \cdot 2^{3501}$ exact |
| `time_unit` | `target-group-operations` | Fixed $C = 20{,}000$ Ir per **BLS12-381 dense `Fp12` multiplication** |
| `memory_log2_bytes` | `94.975796` | Peak `38,955,015,729,098,243,899,010,318,336` B total (`125.870 TiB < 2^48` B/node) |
| `preprocessing_log2` | `78.244220` | Cold setup, twiddles, Win17 build, barriers (`7.1596e27` Ir $/ 20{,}000$; **in `time_log2`**) |
| `success_probability` | `0.393578` | Exact rational lower bound $> 0.39$ **conditional on `H-SC` and `H-FP`** (Sec. 6) |
| `nonuniform_advice_log2_bytes` | `0.000000` | `0` B advice; all parameters built deterministically online from `(p, r, u_bls)` |

**Scope:** Analytic classical complexity bound with physically unrealizable storage ($\approx 2^{94.98}$ B) conditional on two disclosed fixed-instance heuristics (`H-SC`, `H-FP`), not a practical break or full-size run.

---

## 2. Exact FAPI-1 Reduction, Wire Codec, and Challenge-Invariance

### 2.1 Profile Constants & Cold-Start Protocol (`solve_fapi1_json_e2e`)

From `tracks/bls12-381-fixed-g1-invert-g2/target-profile.json`: 381-bit prime `p = 0x1a0111ea397fe69a4b1ba7b6434bacd764774b84f38512bf6730d2a0f6b0f6241eabfffeb153ffffb9feffffffffaaab`, 255-bit prime `r = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001`, `u_bls = -0xd201000000010000` ($r = u_{\mathrm{bls}}^4 - u_{\mathrm{bls}}^2 + 1$, $p \equiv u_{\mathrm{bls}} \pmod{r}$), $E_1: y^2 = x^3 + 4$ ($G_1 = \langle P_0 \rangle$), $E_2: y^2 = x^3 + 4(1+u)$ ($G_2 = \langle Q_0 \rangle$), $F_{p^{12}} = F_p[w]/(w^{12}-2w^6+2) \cong F_{p^6}[w]/(w^2-v)$ ($v^3 = \xi = 1+u$, $u^2 = -1$), and pinned pairing $e(P, Q) := \texttt{py\_ecc.optimized\_bls12\_381.pairing}(Q, P, \texttt{final\_exponentiate=True})$ (`py_ecc` v8.0.0 commit `04151f01f59f902ab932a51e0ca0ebce3883fc51`, verified against independent `PyEccFQ12` final exponentiation and pinned KATs `PINNED_PYECC_V8_G0_COEFFS`, `PINNED_PYECC_V8_G7_11_COEFFS` in `curves_bls12.py`).

On input `{"P": ..., "z": [...]}` at Processor `0`:
1. **Canonical Decode & Validation (`decode_challenge_json` in `solver_e2e.py`):** Reject duplicate/extra/missing keys, `P = null` (`infinity`), noncanonical hex, coords $\ge p$, off-curve or cofactor points (`[r]P != infinity`), `len(z) != 12`, `z = 0`, or `z^r != 1` (`"P"` is `{x, y}` in 96-lowercase-hex canonical `Fp` (`< p`, on `E1`, `P != infinity`, `[r]P = infinity`); `14` malformed tests verified rejected in `verify_production_pyecc_interop`).
2. **Identity Target (`z = 1`):** Return `{"Q": null}` immediately (`e(P, infinity) = 1`, success probability `1`, $O(1)$ work).
3. **Online Parameter Construction (`construct_online_parameters_from_pr` in `evidence.py`):** Strictly from `(p, r, u_bls)`: factor $r - 1 = u_{\mathrm{bls}}^2(u_{\mathrm{bls}}-1)(u_{\mathrm{bls}}+1) = 2^{32} \cdot 3 \cdot 11 \cdot 19 \cdot 10177 \cdot 125527 \cdot 859267 \cdot 906349^2 \cdot 2508409 \cdot 2529403 \cdot 52437899 \cdot 254760293^2$ (`2,137,027` steps); enumerate `152,064` divisors (`71,424` with `12 | d`) to pick max $d < 2^{79}$,
   $$d = 2^3 \cdot 3 \cdot 11 \cdot 19 \cdot 906349 \cdot 2529403 \cdot 52437899 = 602{,}998{,}594{,}393{,}581{,}220{,}931{,}448 \quad (\log_2 d = 78.996501);$$
   find primitive root $g_r = 7$ (`19` modexps) and $\omega_d = 7^{(r-1)/d} \bmod r$; scan downward from $t = 724$ (`133` cands, `584` modexps) for the 7 `T4_PRIME_SPECS` primes; scan odd $c \ge 1$ (`68` cands, `550` modexps) for $P_{167} = 2^{167} - 135$. Certified cost: `87,393,840 <= 200,000,000` Ir (inside `setup_final = 350,000,000` Ir).
4. **Exact FAPI-1 Reduction:** Compute **one** cold-start Optimal Ate pairing using the supplied `P` and public `Q0`:
   $$g := e(P, Q_0) \in G_T \setminus \{1\}.$$
   Letting $g_0 := e(P_0, Q_0)$, since `P = [b]P0` ($b \in F_r^\times$) and $e$ is nondegenerate bilinear on prime-order groups, $g = g_0^b$ generates $G_T$, so there is a unique $x \in \{1,\dots,r-1\}$ with $g^x = z$.
5. **Solve, Lift, Verify, Emit:** Broadcast `(g, z)` on $H(4, 4096)$, solve $g^x = z$ via Section 3 (`_solve_gt_dlp_core`), compute $Q := [x]Q_0 \in G_2$, check `Q in E2(Fp2)` and `[r]Q = infinity`, verify all 12 polynomial-basis coordinates of `e(P, Q) = z` directly against the supplied `P` via one final pairing ($e(P, Q) = g^x = z$), and output `{"Q": ...}` (`"Q"` is `null` (iff `z = 1`) or `{x, y}` with `[c0, c1]` canonical `Fp2` (on `E2`, `[r]Q = infinity`)).

### 2.2 Theorem 2.1 (Exact Challenge-Invariance Under Arbitrary Nonidentity `P`)

**Theorem 2.1.** *Let $g_0 := e(P_0, Q_0)$, let `P = [b]P0` ($b \in F_r^\times$) be any nonidentity input, and set `g = e(P, Q0)` $= g_0^b$. For $H = \langle \omega_d \rangle \le F_r^\times$ and Gaussian period $T_g(a) := \sum_{h \in H} g^{ha} \in F_p$:*
1. *$T_g(a) = \sum_{h \in H} g_0^{(ba)h} = T_{g_0}(ba)$ for all $a \in F_r^\times$.*
2. *Since $aH \mapsto (ba)H$ is a bijection on $F_r^\times / H$, the multiset $\{T_g(C) : C \in F_r^\times / H\}$ and exact coset-collision count $K_{\mathrm{coll}}(g) := |\{\{C_1, C_2\} : C_1 \neq C_2,\; T_g(C_1) = T_g(C_2)\}|$ satisfy $K_{\mathrm{coll}}(g) = K_{\mathrm{coll}}(g_0)$ identically for every $b \in F_r^\times$.*
3. *With fresh $u_1 \sim \operatorname{Unif}(F_r^\times)$, $F(a) = T_g(u_1 a) = T_{g_0}((bu_1)a)$ has identical distribution across all $b \in F_r^\times$, and the `H-SC` secant image $U(H, M) \subset F_r$ depends only on $(r, H, M)$.*

*Hence the conditional lower bound $p_{\mathrm{succ}} \ge 0.393578$ holds uniformly for every nonidentity `P` and every $z \in G_T$ (`1` when `z = 1`), and thus over the joint uniform challenge distribution on `(P, z)` and fresh coins.* $\square$

Verified on production BLS12-381 for non-generator $b = 7 \neq 1$ in `solver_e2e.py` (`fapi1_non_generator_reduction_exact: True`, `kcoll_challenge_invariance_exact: True`, plus toy `solve_fapi1_json_e2e` runs with `b_p in {5, 7, 11}`).

---

## 3. Complete End-to-End Algorithm Specification

### 3.1 Operating Point, Gaussian Period $T$, and Palindromic Generating Function $N(X)/D(X)$

Parameters: $L = 1$, $D_{\mathrm{eff}} = d$, $B = 2^{79} > d + 1$, $\mathrm{os} = 8$ ($S_1 = 7B$, $N_{\mathrm{ring}} = 8B = 2^{82} \le 2^{84}$), $c = 6$ ($S_{\mathrm{tot}} = 42B$), symmetric signed window $M_+ = M_- = 36 S_1 = 252 \cdot 2^{79}$, $M = 72 S_1 = 504 \cdot 2^{79} = 304{,}649{,}306{,}542{,}886{,}552{,}025{,}956{,}352 < 2^{88}$ (`6 + 6 = 12` outer blocks, `10` length-$B$ wraps, `72` inner blocks, 0 tail waste). Since $P = 2^{48} \mid M$, $m_{\mathrm{pad}} = 504 \cdot 2^{31} = 1{,}082{,}331{,}758{,}592$ satisfies $P m_{\mathrm{pad}} = M$ (`0` padding).

Node `0` draws 11 uniform coins via bounded rejection sampling ($R_{\max} = 64$, abort on exhaustion): $u_1, \beta \sim \operatorname{Unif}(F_r^\times)$, $\alpha \sim \operatorname{Unif}(F_r)$, Stage-1 keys $a_1, a_2 \sim \operatorname{Unif}(F_{P_{167}})$ ($a_0 = 1$), and Stage-2 coefficients $c_0, \dots, c_5 \sim \operatorname{Unif}(F_{P_{167}})$.

Set $a_i := x + \alpha + i\beta \bmod r$ ($i \in [-M_-, M_+ - 1]$), $U_A := z g^\alpha = g^{x+\alpha}$, $V_A := g^\beta$, and $F(a) := T_g(u_1 a) = \sum_{h \in H} g^{u_1 h a}$. Because $\operatorname{ord}_r(p) = 12$ and $12 \mid d$, $p \in H$, so Frobenius permutes the summands, yielding $F(a) \in F_p$ and $F(h'a) = F(a)$ for all $h' \in H$. The generating function over $F_p[[X]]$ is:
$$G_+(X) := \sum_{i=0}^{\infty} F(a_i) X^i = \sum_{h \in H} \frac{U_A^{u_1 h}}{1 - V_A^{u_1 h} X} = \frac{N(X)}{D(X)}, \qquad D(X) = \prod_{h \in H} (1 - V_A^{u_1 h} X) \in F_p[X], \quad \deg(N) < d = \deg(D).$$
Since $-1 \in H$, roots pair as $V_A^{\pm u_1 h}$ with product $1$, so $D(X)$ is **monic palindromic**: $D(0) = 1$ and $X^d D(X^{-1}) = D(X)$. By palindromic duality, the negative half $i = -1 - k$ ($k \ge 0$) satisfies:
$$G_-(X) := \sum_{k=0}^{\infty} F(a_{-1-k}) X^k = -X^{-1} G_+(X^{-1}) = \frac{-\operatorname{rev}_{d-1}(N)(X)}{D(X)},$$
sharing the exact same $D(X)$ and inverse chunks $I_0, \dots, I_5$ across both halves.

### 3.2 Fixed-Base Win17 & `Tower-Torus12` Degree-12 Orbit Leaves (`solver_e2e.py`)

Partition $H$ into $n_{\mathrm{orb}} = d/12 = 50{,}249{,}882{,}866{,}131{,}768{,}410{,}954$ Frobenius orbits $O = \{h_0 p^t \bmod r : 0 \le t < 12\}$.
1. **Fixed-Base Win17:** Each node builds 15-window 17-bit tables for $U_A, V_A$ (`2.227 GiB`/node RAM; build `90.44B <= 95B` Ir/node). Computing $U = U_A^{u_1 h_0}$ or $V = V_A^{u_1 h_0}$ takes `<= 14` `blst_fp12_mul`s (`321,944 <= 330,000` Ir).
2. **`Tower-Torus12` Leaf (`orbit_leaf_torus12_fp`):** Write $V = a + bw$, $U = c + dw$ in $F_{p^{12}} = F_{p^6}[w]/(w^2 - v)$ ($v^3 = \xi = 1 + u$, $u^2 = -1$):
   - **$F_{p^{12}} \to F_{p^6}$ (cyclotomic $V^{p^6} = V^{-1}$):** $(1 - VX)(1 - V^{-1}X) = 1 - sX + X^2$ ($s = 2a$) and $\frac{U}{1-VX} + \frac{U^{p^6}}{1-V^{-1}X} = \frac{p_0 + p_1 X}{1 - sX + X^2}$ with $p_0 = 2c$, $p_1 = -2(ac - vbd) \in F_{p^6}$.
   - **$F_{p^6} \to F_{p^2}$ (cubic norm/trace):** For $s = (s_0, s_1, s_2) \in F_{p^2}^3$, let $e_1 = 3s_0$, $e_2 = 3(s_0^2 - \xi s_1 s_2)$, $e_3 = s_0(s_0^2 - 3\xi s_1 s_2) + \xi s_1^3 + \xi^2 s_2^3$. Then $Q_6(X) := \operatorname{N}_{6/2}(1 - sX + X^2) = 1 - e_1 X + (e_2+3)X^2 - (e_3+2e_1)X^3 + (e_2+3)X^4 - e_1 X^5 + X^6 \in F_{p^2}[X]$, and $P_6(X) = \operatorname{Tr}_{6/2}((p_0 + p_1 X)(1 + c_1 X + c_2 X^2 + c_1 X^3 + X^4)) \in F_{p^2}[X]$ ($c_1 = s - e_1$, $c_2 = s^2 - 3s_0 s + e_2 + 2$) uses 4 cubic `tr62_mul` products.
   - **$F_{p^2} \to F_p$ (conjugation):** $D_O(X) = Q_6(X)\overline{Q_6}(X)$ (deg 12 palindromic) and $N_O(X) = 2 w_s \operatorname{Re}(P_6(X)\overline{Q_6}(X))$ (deg $\le 11$).
   - **Exact Cost:** `18 + 18` (`ac, bd`) `+ 24` (`s^2, e_3`) `+ 36` (`4 x tr62_mul`) `+ 12` (`Q_6` norm) `+ 36` (`P_6*conj(Q_6)`) $= 144$ `Fp` muls (`+12` weight muls $= 156$ `Fp` muls $= 59.7\text{K} + \sim 11\text{K}$ adds $\le 80{,}000$ Ir; `ledger.py` adds another `12*750 = 9,000` Ir/leaf). Verified bit-exact vs naive Frobenius product and `orbit_leaf_trace_newton_fp`.

### 3.3 7-Prime 4th-Power Special-Proth-$2^{84}$ CRT7 & Mixed R16/R8 NTT + Safe DIT Exit

Convolutions up to $8B = 2^{82}$ run over 7 certified `T4_PRIME_SPECS` primes $q_j = t_j^4 \cdot 2^{84} + 1 < 2^{122}$:

| $j$ | $t_j$ | $q_j$ (hex) | $g_j$ | $e_{\mathrm{can}}$ | $W_8 = t_j \ll 21$ | $W_4 = t_j^2 \ll 42$ |
|---:|---:|---|---:|---:|---:|---:|
| 0 | `712` | `0x3bd5ee1000000000000000000000001` | `3` | `7` | `1493172224` | `2229563290525106176` |
| 1 | `711` | `0x3b800e2661000000000000000000001` | `5` | `3` | `1491075072` | `2223304870339805184` |
| 2 | `708` | `0x3a8098c100000000000000000000001` | `5` | `1` | `1484783616` | `2204582386342035456` |
| 3 | `687` | `0x33dd378b41000000000000000000001` | `5` | `13` | `1440743424` | `2075741613799243776` |
| 4 | `646` | `0x288c4e7510000000000000000000001` | `3` | `15` | `1354760192` | `1835375177827876864` |
| 5 | `598` | `0x1dc6476b10000000000000000000001` | `3` | `7` | `1254096896` | `1572759024556834816` |
| 6 | `592` | `0x1c98f10000000000000000000000001` | `3` | `15` | `1241513984` | `1541356972467552256` |

Key properties (certified in `ledger_prob.py`, `crt7_proth122.py`, `arm64_kernel_audit.py`):
- **CRT capacity:** $\log_2(\prod q_j) = 850.440226$ b vs $\log_2(2B(p-1)^2) = 841.401344$ b (`+9.038882` b headroom).
- **Special roots & reductions:** $2^{84} \mid (q_j - 1)$, $q_j \equiv 1 \pmod{2^{64}}$, single-limb $W_8 = t_j \ll 21$ (7-insn `mul_W8`: `[0,64q)->[0,2q)`), $W_4 = t_j^2 \ll 42$ (8/9-insn `mul_W4_8q/16q`), canonical $W_{16}, W_{16}^3, c_+, -c_- < q_j/2$ (14-insn `shoup14`), 4-insn `red4_barrett_t4` (`M64 = mu_red >> 56`, `[0,2^128)->[0,1.98q)`), 5-insn `red5_barrett_t4` (`[0,64q)->[0,1.56q)`).
- **Max-R16 decomposition & Safe DIT Exit (`dit_exit_kernels.s`):** Since R16 DIF (`676/64 = 10.5625` < R8 `10.6667` Ir/el/st) and R16 DIT (`683/64 = 10.6719` < R8 `10.7083`) both beat R8, `pass_radix_decomp` maximizes R16 in both directions. Every final inverse DIT stage executes one of the 4 audited exit/scale kernels (`_r16_dit_exit_asm=692`, `_r16_dit_scale_asm=706`, `_r8_dit_exit_asm=260`, `_r8_dit_scale_asm=274`) applying `red4_barrett_t4` on lane 0 (and lane 8 for R16), guaranteeing **every** output lane $< 32 q_j$ even on adversarial $[0, 64 q_j - 1]$ (`aKJbad`) inputs so `_res_overlap_add_asm` ($< 64 q_j$) never wraps `u128` and feeds `explicit_crt7_fast_loop_asm` (`511` Ir) / `_crt7_hash_p167_k6_pack32_loop_asm` (`898` Ir) strictly inside $[0, 64 q_j)^7$.
- **Coordinate-Aligned $H(4, 4096)$ BPC:** An NTT of length $N = 2^{\log N}$ across `sub_dim` dims ($k_{\mathrm{loc}} = \log N - \mathrm{sub\_dim}$) uses 1-Swap 2-Pass `[k_loc, sub_dim]` if `sub_dim <= k_loc` else 2-Swap 3-Pass `[k_loc, p2, p3]` with $p_3 = \lceil (\mathrm{sub\_dim}/12)/2 \rceil \cdot 12$ (`[31,24,24]`, `[32,24,24]`, `[34,24,24]` for $B, 2B, 8B$). Each 12-bit swap runs 4095 lockstep rounds (`peer_k = u_k ^ delta`), moving exactly $\frac{4095}{4096} N$ elements with zero skew via `_bulk_copy_512b_asm` (`66` Ir / 64w $= 2.0625 \le 2.1$ Ir/w TX+RX).

### 3.4 Subproduct Tree (`subprod_tree`) & Time-Domain-Shifted Palindromic Half-Size Merge

Groups of $K_{\mathrm{sl}} = 341$ deg-12 leaves pack locally into deg-4092 super-leaves (`99.90%` fill of $2^{12}$), then merge in a binary tree to degree $d$. For each merge of $(N_1, D_1)$ and $(N_2, D_2)$ (even palindromic degrees $m_1, m_2$, half-degrees $h_i = m_i/2$) on grid $G = 2 \cdot 2^{\lceil \log_2 m \rceil}$, $H = G/2$ (`direct_ratmerge_palindromic_modq`):
- Centered symmetric denominators $\widetilde{D}_i(X) = X^{-h_i} D_i(X)$ transform via length-$H$ symmetric DFT/IDFT (`palindromic_centered_fwd_half` / `inv_half`, folding $z[j] = x[2j] + x[2j+1] - x[2j-1]$ and unfolding with $\sin_k, (2\sin_k)^{-1}$).
- Numerators shift in the **time domain** ($X^{h_2} N_1$, $X^{h_1} N_2$), keeping contiguous support $\le G/2$ so at most one entry per $(j, j+G/2)$ pair is nonzero -- preserving `prune_fwd_top = 1` with zero frequency-unshift muls or tables (distributed shift/reflection hops `10 * s_sub * H` are billed).
- Single-reduce `_pw_ratmerge_direct_loop_asm` (`52` Ir, $< 1.5 q_j$) and `_pw_mul_122_loop_asm` (`32` Ir, $< 2 q_j$) enable `skip_intt_s1 = True` (`_r16_dit_m1_skip_asm` / `_r8_dit_m1_skip_asm`) on both `cf_in` and `cf_ih`.

### 3.5 Zero-`4B` Newton Inversion & Block-Newton `1 -> 2 -> 4 -> 6` (`newton_inv`)

1. **Part (a) ($1 \to B$):** Standard Newton doubling $I_{2n} = I_n(2 - D I_n) \bmod X^{2n}$ for $n = 1, 2, \dots, B/2$, reusing $\mathrm{NTT}_{2n}(I_n)$.
2. **Part (b) ($B \to 2B \to 4B \to 7B$, zero `4B` NTTs):** Cache $\mathrm{NTT}_B(D)$. Each step computes the degree-$< d$ residual $E$ via one length-$B$ cyclic wrap $F D \bmod (X^B - 1)$ and multiplies $E$ by $I_B$ via length-$2B$ block NTTs (`prune_fwd_top = 1`), yielding $I_0 = D^{-1} \bmod X^{7B}$.
3. **Part (c) (Block-Newton `1 -> 2 -> 4 -> 6` for $I_0, \dots, I_5$):** Let $A_k = \sum_{m=0}^{k-1} I_m X^{m S_1}$ satisfy $A_k D = 1 - X^{k S_1} E_k$ ($\deg E_k < d < B$); maintaining the length-$B$ fold $F_k = A_k \bmod (X^B - 1)$ gives $F_k D \bmod (X^B - 1) = 1 - E_k$ identically. Pre-scale $\mathrm{NTT}_{8B,\mathrm{sc}}(I_0)$ once via `_r8_dif_scale_asm` (Pass-3 `p3=24`, only $2^{24}$ extra twiddles):
   - **$1 \to 2$:** 1 $B$-wrap $\to E_1$; 1 pruned-3 $\mathrm{NTT}_{8B}(E_1)$ + 1 unscaled $\mathrm{INTT}_{8B} \to I_1$; cache $\mathrm{NTT}_{8B,\mathrm{sc}}(I_1)$.
   - **$2 \to 4$ & $4 \to 6$:** Each step updates $F_k$, computes $E_k$ via 1 $B$-wrap, runs 1 pruned-3 $\mathrm{NTT}_{8B}(E_k)$ against cached $\mathrm{NTT}_{8B,\mathrm{sc}}(I_0, I_1)$ via 2 unscaled $\mathrm{INTT}_{8B}$ + 1 $B$-element CRT7 carry overlap-add to emit $(I_2, I_3)$ then $(I_4, I_5)$. Verified exact in `crt7_proth122.py`.

### 3.6 Overlap-Add Streaming, Frequency-Domain `rev(N)` Reuse, & Fused `CRT7 + P167(k=6)` (`series_exp`)

Pre-scale remaining $I_2, \dots, I_5$ once via $\mathrm{NTT}_{8B,\mathrm{sc}}$. For the 6 positive + 6 negative outer blocks of width $S_{\mathrm{tot}} = 42B$ (10 length-$B$ cyclic remainder wraps):
- **Frequency-Domain `rev(N)` Reuse:** Since $R_0^-(X) = -\operatorname{rev}_{d-1}(N)(X)$, exact DFT symmetry yields $\mathrm{NTT}_{8B}(R_0^-)[j] = (-\omega^{(d-1)j})\,\mathrm{NTT}_{8B}(R_0^+)[-j \bmod 8B]$, replacing the 12th outer NTT with an 8-hop distributed reflection + `2 * 32` Ir/elem twist (verified exact in `crt7_proth122.py`).
- **72 Unscaled Inner Blocks:** Each inner block multiplies $\mathrm{NTT}_{8B}(R_t) \cdot \mathrm{NTT}_{8B,\mathrm{sc}}(I_m)$ (`32` Ir), runs 1 unscaled $\mathrm{INTT}_{8B}$ (`m1_skip` + `_r16_dit_exit_asm`/`_r8_dit_exit_asm` $< 32 q_j$), adds the $B$-element carry tail (`_res_overlap_add_asm`, 7 Ir, $< 64 q_j$), and executes chunk-fused 898-insn `_crt7_hash_p167_k6_pack32_loop_asm` directly into 32B records (zero Phase-4 64B `Fp` buffer; the `10 * B` wraparound tails separately bill standalone 511-Ir `explicit_crt7_fast_loop_asm`).

### 3.7 `P_167` Hash, `H(4, 4096)` Routing, 3-Pass 48b Local Radix, 96b-Prefix Scan, & Node-0 BSGS

1. **2-Stage `k = 6` `P_167 = 2^167 - 135` Hash:** Split $y \in [0, p)$ into injective `(128, 128, 125)`-bit limbs $(y_0, y_1, y_2) < P_{167}$; Stage 1 computes $u_1(y) = (y_0 + a_1 y_1 + a_2 y_2) \bmod P_{167}$ ($\Pr[u_1(y)=u_1(y')] \le 1/P_{167}$); Stage 2 evaluates degree-5 Horner $h(y) = \sum_{\ell=0}^5 c_\ell u_1(y)^\ell \bmod P_{167}$ in `(56,56,55)` limbs ($2^{168} \equiv 270 \pmod{P_{167}}$, exact 6-wise independent on distinct $u_1$, $\Pr[h(y)=h(y')] \le 2/P_{167}$). Packed into 32B (`pack_rec32`): 167b key `h`, 88b biased index `idx_u = i + M_-`, 1b `valid`.
2. **4-Stage `H(4, 4096)` Routing:** Route by `h[47:0]` in 4 lockstep 12-bit stages (`_part_32b_hist_scatter_asm = 16` Ir; `cap_node = ceil(1.02 * m_pad) = 1,103,978,393,764`, `cap_edge = ceil(1.42 * m_pad / 4096) = 375,222,436`; abort on overflow).
3. **3-Pass 48b Local Radix + 96b-Prefix Merge Scan:** Sort locally on `h[95:48]` via 3 specialized 16-bit passes (`17 + 17 + 19 = 53 <= 54` Ir/rec). `_merge_scan32_asm` (`12` fast / `14` wc `<= 16` Ir) scans all unordered pairs in every equal-96b-prefix run for full 167b key + `valid=1` equality (zero missed collisions). A 4-stage saturating sum verifies global $C_{\mathrm{tot}} \le 2^{22}$ (abort if exceeded) and gathers all $\le 2^{22}$ candidate pairs `(i, j)` to Node `0`.
4. **Per-Candidate Node-0 BSGS Recovery:** For each `(i, j)`, compute $c_i = \alpha + i\beta$, $c_j = \alpha + j\beta$, $U = z g^{c_i}$, $V = z g^{c_j}$. Check $U=1$, $V=1$, $UV=1$ directly; otherwise run deterministic unbalanced Frobenius-canonicalized BSGS on $V^h = U$ over $h \in H$ ($m_{\mathrm{baby}} = 2^{36}$, 608B records, 288-pass 16b radix; $m_{\mathrm{giant}} = \lceil (d/12)/2^{36} \rceil = 731{,}232{,}035{,}704$, 37-probe MSB binary search). On finding $h \in H \setminus \{1\}$ with $V^h = U$, recover $x = (h c_j - c_i)(1 - h)^{-1} \bmod r$, verify $g^x = z$, lift to $Q := [x]Q_0$, verify $e(P, Q) = z$, and emit `{"Q": ...}`.

---

## 4. Formula-Level Cost Derivation (`ledger.py`) and 6-Phase RAM Schedule

All expressions below match `ledger.py` (`evaluate_headline`, `PROF_H4`) in exact integer arithmetic, normalized by **$C = 20{,}000$ scalar ARMv8.0-A instructions per dense `Fp12` multiplication**.

### 4.1 1D Distributed Mixed R16/R8 NTT Cost Formula (`ntt_1d_cost`)

For a local pass of `st` stages on $N$ elements across $n_{\mathrm{act}} = 2^{\mathrm{sub\_dim}}$ nodes with `(a, b, r4, r2) = pass_radix_decomp(st, max_r16=True)`:
$$\mathrm{pass\_bfly}(N, \mathrm{st}) = \mathbf{1}_{a>0} \frac{N}{8}(a \cdot r_8 + 3) + \mathbf{1}_{b>0} \frac{N}{16}(b \cdot r_{16} + \mathrm{geom}_{16}) + n_{\mathrm{act}}(a + b) \cdot 60 + \text{leftover}_{\mathrm{R4/R2}},$$
with $(r_8, r_{16}) = (256, 676)$ (DIF) or $(257, 683)$ (DIT), `geom8 = 3` (since `s8=1` uses 0-outer-loop `_r8_{dif,dit}_s8_1_twid_asm`, giving $\sum_{s_8 \ge 8} 16 n_{\mathrm{blk}} \le \frac{16}{7}(N/8) < 3(N/8)$), `geom16 = 3` when `a >= 1` or final 1-loop else `21 = ceil(19 * 16/15)`, and `60` Ir/proc/stage call pro/epi. Modifiers: DIF `prune=p` reduces Pass-1 stage count from `st_0` to `st_0 - p` before `pass_bfly` and adds $(2^p-1)(N/2^p)\cdot 20$, final `s16=1`/`s8=1` saves `226/16` or `100/8`, `fused_scale` adds `17/8` or `28/16`; DIT `skip_s1` saves `298/16` or `133/8`, scaled exit adds `23/16` or `17/8`, unscaled safe exit (`dit_exit_kernels.s`) adds `9/16` (`692` vs `683`) or `3/8` (`260` vs `257`). BPC routing across $c_{\mathrm{full}} = \lfloor \mathrm{sub\_dim}/12 \rfloor$ coords costs $c_{\mathrm{full}}(\lceil 2 \lfloor 4095N/4096 \rfloor \cdot 21 / 10 \rceil + N) = 20.7959 N$ (`sub_dim = 48`).

| Transform (per prime, `sub_dim=48`) | Pass Stages | `(n_r8, n_r16)` | Exact Compute Ir (`Ir/el`) | Exact Route Ir (`Ir/el`) |
| --- | --- | --- | ---: | ---: |
| `NTT_B` fwd | `[31, 24, 24]` | `(1,7),(0,6),(0,6)` | `497,284,080,449,875,091,635,830,784` (`822.6875`) | `12,570,349,281,588,636,853,207,040` (`20.7959`) |
| `INTT_B` (`m1_skip`, scaled) | `[31, 24, 24]` | `(1,7),(0,6),(0,6)` | `500,533,068,590,089,407,542,853,632` (`828.0625`) | `12,570,349,281,588,636,853,207,040` (`20.7959`) |
| `NTT_2B` fwd (`prune=1`) | `[31 (+1p), 24, 24]` | `(1,7),(0,6),(0,6)` | `1,006,657,418,758,126,502,965,936,128` (`832.6875`) | `25,140,698,563,177,273,706,414,080` (`20.7959`) |
| `INTT_2B` (`m1_skip`, scaled) | `[32, 24, 24]` | `(0,8),(0,6),(0,6)` | `1,014,742,110,176,799,335,571,783,680` (`839.3750`) | `25,140,698,563,177,273,706,414,080` (`20.7959`) |
| `NTT_8B` fwd (`fused_scale`) | `[34, 24, 24]` | `(2,7),(0,6),(0,6)` | `4,143,291,015,628,896,309,667,168,256` (`856.8125`) | `100,562,794,252,709,094,825,656,320` (`20.7959`) |
| `NTT_8B` fwd (`prune=3`) | `[31 (+3p), 24, 24]` | `(1,7),(0,6),(0,6)` | `4,062,897,448,607,634,970,946,568,192` (`840.1875`) | `100,562,794,252,709,094,825,656,320` (`20.7959`) |
| `INTT_8B` (`m1_skip`, `exit`) | `[34, 24, 24]` | `(2,7),(0,6),(0,6)` | `4,155,380,273,825,042,601,414,230,016` (`859.3125`) | `100,562,794,252,709,094,825,656,320` (`20.7959`) |

### 4.2 Formula-Level Derivation of All 9 Components

With $k=7$, $B=2^{79}$, $S_1=7B$, $N_{\mathrm{ring}}=8B$, $S_{\mathrm{tot}}=42B$, $P=2^{48}$, `cap_node = 1,103,978,393,764`, `cap_edge = 375,222,436`:

1. **`series_exp` (`67.155%`):**
   $$\begin{aligned}
   C_{\mathrm{ser}} &= 4(358 S_1 + 7 c_{8B,\mathrm{sc}}) + 11(358 d + 7 c_{8B,\mathrm{p3}}) + 7 N_{\mathrm{ring}}(64) + 72\big[7(c_{8B,\mathrm{inv,exit}} + 32 N_{\mathrm{ring}} + 7B) + 898 S_1\big] \\
   &\quad + 10\big[511 B + 60 S_{\mathrm{tot}} + 358 B + 7(c_B + c_{B,\mathrm{inv}} + 32B) + 571 d\big] = 2{,}982{,}594{,}461{,}964{,}012{,}746{,}956{,}296{,}125{,}056 \text{ Ir}.
   \end{aligned}$$
   Split: `72*7*INTT_8B` (`70.22%`), `11*NTT_8B,p3+fwd` (`10.57%`), `72*S_1*898` fused CRT7+P167 (`9.17%`), `4*NTT_8B,sc+fwd` (`4.09%`), `10` $B$-wraps (`3.19%`), `72*7*(pw+oa)` (`2.69%`), `rev(N)` twist (`0.07%`).
2. **`subprod_tree` (`17.413%`):** Per-merge cost on grid $G = 2 \cdot 2^{\lceil \log_2 m \rceil}$, $H = G/2$:
   $$C_{\mathrm{merge}}(m) = 7(2 c_{G,\mathrm{p1}} + 2 c_H + c_{G,\mathrm{inv}} + c_{H,\mathrm{inv}} + 52 G + 98 H) + (3m+2)\cdot 358 + (3m+1)\cdot 511.$$
   341-leaf super-leaves + global tree = `714,264,479,909,921,155,552,703,234,161` + online twiddles & $\sin_k/(2\sin_k)^{-1}$ (`59,117,799,083,958,814,754,021,012,000`) $= 773{,}382{,}278{,}993{,}879{,}970{,}306{,}724{,}246{,}161$ Ir.
3. **`newton_inv` (`10.973%`):** Part (a) $1 \to B$ (`36,500,910,477,323,181,033,185,029,676`) + Part (b) zero-`4B` $B \to 2B \to 4B \to 7B$ (`116,646,951,622,406,424,299,887,846,046`) + Part (c) Block-Newton `1->2->4->6` (`27B*60 + 2(358S_1 + 7c_{8B,sc}) + 3(358B + 7(c_B+c_{B,inv}+32B) + 929d + 7c_{8B,p3}) + 5(7(c_{8B,inv,exit}+32N_{ring}) + 511S_1) + 98B` = `332,750,181,873,159,697,660,103,077,736`) + online twiddles (`1,440,275,676,229,025,395,422,270,720`) $= 487{,}338{,}319{,}649{,}118{,}328{,}388{,}598{,}224{,}178$ Ir.
4. **`hcube_ntt_route` (`2.185%`):** $r_{\mathrm{tree}} (2.171\times 10^{28}) + r_{\mathrm{newt}} (1.117\times 10^{28}) + r_{\mathrm{ser}} (6.414\times 10^{28}) = 97{,}028{,}387{,}292{,}461{,}987{,}062{,}362{,}674{,}024$ Ir.
5. **`radix_bucket_sort_merge` (`1.265%`):** `ir_hash_pad = 0` + 4-stage routing $4P(16\,\mathrm{cap\_node} + \mathrm{hop}_{32\mathrm{B}}(4095\,\mathrm{cap\_edge}) + 32768)$ (`34,419,385,799,580,117,381,918,228,480`) + 3-pass radix + 96b scan + reduction/gather $P\,\mathrm{cap\_node}(3\cdot 18 + 16) + 16 P \cdot 2^{22} + 4 \cdot 4095 \cdot 25 P + \mathrm{hop}_{32\mathrm{B}}(4 \cdot 2^{22})$ (`21,751,979,491,895,186,776,127,858,279`) $= 56{,}171{,}365{,}291{,}475{,}304{,}158{,}046{,}086{,}759$ Ir.
6. **`leaves_orbit` (`0.848%`):** $(d/12)(2 \cdot 330{,}000 + 80{,}000 + 12 \cdot 750 + 2 \cdot 350) = 50{,}249{,}882{,}866{,}131{,}768{,}410{,}954 \times 749{,}700 = 37{,}672{,}337{,}184{,}738{,}986{,}777{,}692{,}213{,}800$ Ir.
7. **`coord_barriers_twid` (`0.161%`):** 20K barriers ($5.629\times 10^{20}$) + setup bcast ($2.882\times 10^{19}$) + cold local/global twiddles (`7,132,831,151,212,789,074,784,944,128`) + Win17 build $P \cdot 95\times 10^9$ (`26,740,122,787,512,320,000,000,000`) $= 7{,}159{,}571{,}865{,}773{,}292{,}431{,}268{,}118{,}528$ Ir.
8. **`verify_cands` (`0.001%`):** $2^{22}(752\text{K} + 2^{36} \cdot 12{,}152{,}500 + 731{,}232{,}035{,}704 \cdot 11{,}943{,}800 + 12 \cdot 11{,}750{,}600 + 182{,}800) = 40{,}134{,}467{,}142{,}937{,}968{,}692{,}428{,}800$ Ir.
9. **`setup_final` (`0.000%`):** `350,000,000` Ir (`87.39M <= 200M` online param build + `~50M` pairings, subgroup checks, final scalar mul, canonical JSON).

| Component | Exact Scalar ARMv8.0-A Instructions (`Ir`) | Share | $\log_2(\text{Ir})$ |
| --- | ---: | ---: | ---: |
| `series_exp` | `2,982,594,461,964,012,746,956,296,125,056` | `67.155%` | `101.2344` |
| `subprod_tree` (incl. online twiddles) | `773,382,278,993,879,970,306,724,246,161` | `17.413%` | `99.2871` |
| `newton_inv` (incl. online twiddles) | `487,338,319,649,118,328,388,598,224,178` | `10.973%` | `98.6208` |
| `hcube_ntt_route` | `97,028,387,292,461,987,062,362,674,024` | `2.185%` | `96.2924` |
| `radix_bucket_sort_merge` | `56,171,365,291,475,304,158,046,086,759` | `1.265%` | `95.5038` |
| `leaves_orbit` | `37,672,337,184,738,986,777,692,213,800` | `0.848%` | `94.9275` |
| `coord_barriers_twid` | `7,159,571,865,773,292,431,268,118,528` | `0.161%` | `92.5319` |
| `verify_cands` | `40,134,467,142,937,968,692,428,800` | `0.001%` | `85.0530` |
| `setup_final` | `350,000,000` | `0.000%` | `28.3828` |
| **Total $T$ (`log2(T/20000) = 87.521141 <= 87.525000`)** | **`4,441,386,856,708,603,554,050,030,117,306`** | **`100.000%`** | **`101.8089`** |

Exact inequality: $T^{40} \le 20{,}000^{40} \cdot 2^{3501}$. Cold preprocessing: $T_{\mathrm{pre}} = C_{\mathrm{coord}} + C_{\mathrm{setup}} = 7{,}159{,}571{,}865{,}773{,}292{,}431{,}618{,}118{,}528$ Ir, $\log_2(T_{\mathrm{pre}}/20{,}000) \le 78.244220$ (included in $T$).

### 4.3 Exact 6-Phase Disjoint RAM Schedule (`< 2^48` B Native VA/Node)

`fixed_local` $= 18{,}568{,}754{,}236{,}928$ B (`16.888 TiB` twiddles) $+ 1{,}073{,}479{,}680$ B (`1.000 GiB` edge rings) $+ 2{,}390{,}753{,}280$ B (`2.227 GiB` Win17) $+ 32\text{ MiB} = 18{,}572{,}252{,}024{,}320$ B (`16.891 TiB`). With $B_{\mathrm{loc}} = 2^{31}$, $\mathrm{ring}_{\mathrm{loc}} = 8B_{\mathrm{loc}}$:

| Phase | Per-Node Transient (`+ fixed_local`) | Per-Node Bytes (`TiB`, $\log_2$) | Total $\log_2$(B) |
| --- | --- | ---: | ---: |
| 1 (Init) | `0` | `18,572,252,024,320` (`16.891`, `44.0783`) | `92.0783` |
| 2 (Tree) | `6*B_loc*64 + (64+32+14*16)*B_loc` | `20,084,080,512,512` (`18.266`, `44.1912`) | `92.1912` |
| 3 (Newton) | `max(newt_b, newt_c)` (incl. `cache_I_and_R`) | `34,583,890,103,808` (`31.454`, `44.9752`) | `92.9752` |
| 4 (Stream) | `m_pad*32 + 3*B_loc*64 + caches + 3*ring_loc*16` | `68,393,872,657,920` (`62.204`, `45.9590`) | `93.9590` |
| **5 (Route/Sort)** | **`2*cap_node*32 + 4095*cap_edge*32`** | **`138,396,017,238,656` (`125.870`, `46.9758`)** | **`94.9758`** |
| 6 (Scan/BSGS) | `max(2*cap_node*32, 2*2^36*608) + 2^22*32` | `102,135,269,953,024` (`92.891`, `46.5375`) | `94.5375` |

---

## 5. Audited Scalar ARMv8.0-A Kernel Inventory (32 Kernels Across 8 `.s` Files)

All 32 kernels across all **8 `.s` files** pass static scalar ARMv8.0-A GPR-only ISA auditing (`arm64_emu.py`, 16B SP align, zero SIMD/NEON/FP), strict `clang -Werror` assembly, bit-exact dynamic execution across all 7 `T4_PRIME_SPECS` in `arm64_kernel_audit.py` (incl. extremal `[0, 64q-1]` `aKJbad` `< 32q` all-lane tests on all 4 DIT exit/scale kernels), and native Linux/AArch64 Valgrind Callgrind `rem = 0`:

| `.s` File | Kernel Symbol | Dyn `Ir` | Budget `Ir` | Role & Domain |
| --- | --- | ---: | ---: | --- |
| `r16_dif_kernels.s` | `_r16_dif_asm` | `676` | `676` | t^4 R16 DIF (`mul_W8`/`mul_W4`/`shoup14`/`red4`, hoisted bias) |
| `r16_dif_kernels.s` | `_r16_dif_s16_1_asm` | `450` | `450` | Unit-twiddle final `s16=1, k=0` R16 DIF (`red4_barrett_t4`) |
| `r16_dit_kernels.s` | `_r16_dit_asm` | `683` | `683` | t^4 R16 DIT inner stage (`[0, 32q)` invariant) |
| `r16_dit_kernels.s` | `_r16_dit_m1_skip_asm` | `385` | `385` | Unit-twiddle stage-1 R16 DIT skip on `[0, 2q)` inputs |
| `r16_dit_kernels.s` | `_r16_dit_scale_asm` | `706` | `706` | Scaled final R16 DIT, lane-0 & lane-8 `red4` (`all < 32q`) |
| `dit_exit_kernels.s` | `_r16_dit_exit_asm` | `692` | `692` | Unscaled final R16 DIT, lane-0 & lane-8 `red4` (`all < 32q`) |
| `dit_exit_kernels.s` | `_r8_dit_exit_asm` | `260` | `260` | Unscaled final R8 DIT, lane-0 `red4` (`all < 32q`) |
| `r8_dif_kernels.s` | `_r8_dif_asm` | `256` | `256` | `k`-inner t^4 R8 DIF (hoisted `+16q`, `[x14], #224`) |
| `r8_dif_kernels.s` | `_r8_dif_scale_asm` | `268` | `273` | Pre-scaled fwd R8 DIF (`I_0..I_5` Pass-3 `N^-1*R^2*M_j^-1`) |
| `r8_dif_kernels.s` | `_r8_dif_s8_1_twid_asm` | `251` | `256` | 1-ptr `s8=1` twiddled R8 DIF (0 outer loop; `geom8=3`) |
| `r8_dif_kernels.s` | `_r8_dif_s8_1_asm` | `156` | `156` | Unit-twiddle final `s8=1, k=0` R8 DIF (`red4_barrett_t4`) |
| `r8_dif_kernels.s` | `_shoup_twid_build_loop_asm` | `56` | `56` | Barrett-130 iterative `(w, w')` Shoup twiddle builder |
| `r8_dit_kernels.s` | `_r8_dit_asm` | `257` | `257` | `k`-inner t^4 R8 DIT inner stage |
| `r8_dit_kernels.s` | `_r8_dit_scale_asm` | `274` | `274` | Scaled final R8 DIT, lane-0 `red4` (`all < 32q`) |
| `r8_dit_kernels.s` | `_r8_dit_s8_1_twid_asm` | `251` | `257` | 1-ptr `s8=1` twiddled R8 DIT (0 outer loop; `geom8=3`) |
| `r8_dit_kernels.s` | `_r8_dit_m1_skip_asm` | `124` | `124` | Unit-twiddle stage-1 R8 DIT skip on `[0, 2q)` inputs |
| `fwd_modq7_asm.s` | `fwd_modq7_loop_asm` | `358` | `358` | Signed-balanced 4-limb fold + Proth-Barrett `F_p -> [0, 4q)^7` |
| `explicit_crt7_asm.s` | `explicit_crt7_fast_loop_asm` | `511` | `511` | Direct `[0, 64q)^7 -> F_p` Explicit CRT7 (7-`umulh` + CIOS) |
| `explicit_crt7_asm.s` | `_crt7_hash_p167_k6_pack32_loop_asm` | `898` | `898` | Chunk-fused Explicit CRT7 + `P_167(k=6)` + 32B record pack |
| `aux_kernels.s` | `_pw_mul_122_loop_asm` | `32` | `32` | Lazy Proth-122 Montgomery mul `[0, 4q)^2 -> [0, 2q)` |
| `aux_kernels.s` | `_pw_ratmerge_direct_loop_asm` | `52` | `52` | Single-reduce `(n1*d2 + n2*d1)*R^-1 mod q` (`< 1.5q`) |
| `aux_kernels.s` | `_hash_p167_k6_pack32_loop_asm` | `391` | `391` | Standalone 2-stage `k=6` `P_167` hash + 32B pack |
| `aux_kernels.s` | `_part_32b_hist_scatter_asm` | `16` | `16` | 12-bit `H(4, 4096)` histogram + pointer-scatter on 32B recs |
| `aux_kernels.s` | `_radix32_pass_asm` | `19` | `19` | General 16-bit LSD radix pass on 32B records |
| `aux_kernels.s` | `_radix32_pass_w0_hi16_asm` | `17` | `17` | Local radix pass 1 on `w0[63:48]` (bits `48..63`) |
| `aux_kernels.s` | `_radix32_pass_w1_lo16_asm` | `17` | `17` | Local radix pass 2 on `w1[15:0]` (bits `64..79`) |
| `aux_kernels.s` | `_radix32_pass_w1_mid16_asm` | `19` | `19` | Local radix pass 3 on `w1[31:16]` (bits `80..95`) |
| `aux_kernels.s` | `_merge_scan32_asm` | `12` | `16` | 96b-prefix run-scanning 167b collision scan (`12` fast/`14` wc) |
| `aux_kernels.s` | `_res_overlap_add_asm` | `7` | `7` | 128-bit overlap-add `[0, 32q) + [0, 32q) -> [0, 64q)` |
| `aux_kernels.s` | `_bulk_copy_128b_asm` | `18` | `18` | 8x-unrolled `ldp`/`stp` 128B (16-word) bulk copy |
| `aux_kernels.s` | `_bulk_copy_256b_asm` | `34` | `34` | 16x-unrolled `ldp`/`stp` 256B (32-word) bulk copy |
| `aux_kernels.s` | `_bulk_copy_512b_asm` | `66` | `67` | 32x-unrolled `ldp`/`stp` 512B (64-word; `2.0625 <= 2.1` Ir/w) |

---

## 6. Probability Analysis & Formal Disclosure of Heuristics (`H-SC`, `H-FP`)

### 6.1 Heuristic `H-SC` (Fixed-Instance Normalized Secant Coverage)

**Definition:** Because $p \equiv u_{\mathrm{bls}} \pmod{r}$ has order $12$ and $12 \mid d$, the 6 known small-ratio elements $E_6 := \{1, -1, u_{\mathrm{bls}}, -u_{\mathrm{bls}}, u_{\mathrm{bls}}^{-1}, -u_{\mathrm{bls}}^{-1}\} \subset H$ all lie in $H$ and are excluded (since $|u_{\mathrm{bls}}| \approx 2^{63.7} \ll M \approx 2^{88}$ collapses $u_{\mathrm{bls}} j - i$ onto $\le 2|u_{\mathrm{bls}}|M$ residues, whereas $|u_{\mathrm{bls}}^2| \approx 2^{127.4} \gg M$ has zero intra-$h$ collapse). Define
$$U(H, M) := \left\{\frac{h j - i}{1 - h} \bmod r : -M_- \le j < i < M_+,\; h \in H \setminus E_6\right\}.$$
Because $(\alpha, \beta) \sim \operatorname{Unif}(F_r \times F_r^\times)$ independently of $x$, $s := (x + \alpha)\beta^{-1} \bmod r$ is exact uniform on $F_r$. Whenever $s \in U(H, M)$, some pair $(i, j)$ and $h \in H \setminus E_6$ satisfy $a_i \equiv h a_j \pmod{r}$, creating a recoverable self-collision $F(a_i) = F(a_j)$.

**Heuristic Statement (`H-SC`):** At $(r, d, M)$ with exact intensity $\lambda := \binom{M}{2}(d - 6)/r = 0.533652 \ge 5336/10000$ (hard-asserted in `ledger_prob.py`), `H-SC` assumes
$$\frac{|U(H, M)|}{r} \ge p_{\mathrm{cov}} := \frac{395}{1000} = 0.395 \qquad (\text{vs Poisson } 1 - e^{-\lambda} = 0.413541,\; 4.48\%\text{ cushion}).$$

**Empirical Support (`secant_coverage_calibration` in `solver_e2e.py`, tested up to $r \le 2.08 \times 10^6$):**

| Curve | $r$ | $d$ | $M$ | $\lambda$ | Exact $|U|/r$ | Poisson | Ratio |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `BLS12_u4` (`u=4`) | `241` | `24` | `4` | `0.44813` | `0.36515` | `0.36118` | `1.01098` |
| `BLS12_u-5` (`u=-5`) | `601` | `24` | `6` | `0.44925` | `0.39268` | `0.36189` | `1.08507` |
| `BLS12_u-38` (`u=-38`) | `2,083,693` | `156` | `120` | `0.51399` | `0.40094` | `0.40190` | `0.99762` |

Also 10 fresh single-attempt `solve_fapi1_json_e2e` runs on `BLS12_u-5` ($r=601, d=24, M=10$) recover `5/10` (`0` FP rejected).

**Limitations & Production-Scale ($r \approx 2^{255}$) Extrapolation Risks:** Toy censuses cover only $r \le 2.08 \times 10^6$ ($\sim 234$ bits below production) and do not prove `H-SC` at $r \approx 2^{255}$. **Failure mode:** Although a random $h \in H$ has shortest 2D lattice vector $(a,b)$ ($a \equiv bh \pmod{r}$) of norm $\sim \sqrt{r} \approx 2^{127.5} \gg M \approx 2^{88}$ (expecting $O(1)$ short vectors beyond $E_6$), unanticipated additive/multiplicative correlations in $\{(1-h)^{-1} \bmod r : h \in H\}$ inflating the multiplicity second moment $\sum_s \nu(s)^2$ could push $|U(H, M)|/r$ below `0.395` (and if $< 0.391422$, below the `0.39` threshold).

### 6.2 Heuristic `H-FP` (Gaussian Period Coset-Collision Cap)

**Definition & Statement:** Across $n = (r-1)/d \approx 2^{175.860589}$ cosets in $F_r^\times / H$, random-map expectation is $\binom{n}{2}/p \approx 2^{-29.979494} \ll 1$ (`eps_cert = 0.105065`). Heuristic `H-FP` assumes only $K_{\mathrm{coll}}(g) = K_{\mathrm{coll}}(g_0) \le K_{\max} := 2^{150}$ (`~180` bits slack above random expectation), giving $\rho_{\mathrm{per}} = \frac{2 d^2 K_{\max}}{r(r-1)}$ and $\mathbb{E}[F_{\mathrm{per}}] = \binom{M}{2}\rho_{\mathrm{per}} \le 1.751763 \times 10^{-8}$.

**Empirical Support (3 Tiers in `solver_e2e.py`):**
- **Tier 1 (Production 381-bit BLS12-381, $d \in \{12, 24, 48, 96\}$, 64 cosets each):**

| $d$ | Samples | Distinct Cosets | Distinct $T$ | Collisions | $\chi^2_{16}$ | Mean $T/p$ |
|---:|---:|---:|---:|---:|---:|---:|
| `12` | `64` | `64` | `64` | `0` | `23.5` | `0.4925` |
| `24` | `64` | `64` | `64` | `0` | `19.5` | `0.5309` |
| `48` | `64` | `64` | `64` | `0` | `20.5` | `0.5084` |
| `96` | `64` | `64` | `64` | `0` | `16.5` | `0.491` |

- **Tier 2 (Full-coset censuses):** 12 birthday-regime $(p, r, d)$ curves ($r \in [3613, 3709]$, $p \in [3571, 12899]$) observe `49` colliding pairs vs random expectation `55.72` (ratio `0.879` $\in [0.5, 1.5]$); `BLS12_u4` and `BLS12_u-5` (8 rows) observe `1` collision at `(u=4, d=12)` (exp `0.2613`) and `0` on the other 7 rows.
- **Tier 3 (34-bit `BLS12_u-56`, $p = 10{,}647{,}363{,}907$, $r = 9{,}831{,}361$, 200 cosets each):**

| $d$ | Samples | Distinct Cosets | Distinct $T$ | Collisions | $\chi^2_{16}$ |
|---:|---:|---:|---:|---:|---:|
| `12` | `200` | `200` | `200` | `0` | `7.04` |
| `60` | `200` | `200` | `200` | `0` | `9.44` |
| `240` | `200` | `200` | `200` | `0` | `18.24` |

**Limitations & Production-Scale ($r \approx 2^{255}, d \approx 2^{79}$) Extrapolation Risks:** No unconditional character-sum bound proves $K_{\mathrm{coll}} \le 2^{150}$ for $d \approx 2^{79}$ in $F_{p^{12}}^\times$; Tier 1 tests only $d \le 96$ on 64 cosets, and full censuses reach only $r \le 3709$. **Failure mode:** If $T_g(C)$ collapsed onto a small structured image at $d \approx 2^{79}$ yielding $K_{\mathrm{coll}} > 2^{150}$ (specifically $K_{\mathrm{coll}} \gtrsim 2^{189}$ breaks the `0.39` bound via $p_{\mathrm{cap}} + p_{\mathrm{dup}}$, and $K_{\mathrm{coll}} \gtrsim 2^{198}$ pushes $\mathbb{E}[F_{\mathrm{per}}] > 2^{22}$), `DUP_GUARD_T` or `verify_cap` would abort the run and break the `0.39` success bound.

### 6.3 100% Unconditional Exact-Rational Bounds for All Remaining Terms (`ledger_prob.py`)

Conditioned on `H-SC` ($p_{\mathrm{cov}} = 395/1000$) and `H-FP` ($K_{\mathrm{coll}} \le 2^{150}$), all remaining failure events are bounded unconditionally in exact `Fraction` arithmetic:
1. **Bad shifts:** $p_{\mathrm{bad}} = \frac{M}{r} + \frac{2M-1}{r} + \frac{8|u_{\mathrm{bls}}|M}{r} = 5.810\times 10^{-51} + 1.162\times 10^{-50} + 7.033456\times 10^{-31} = 7.033456 \times 10^{-31}$.
2. **Candidate-cap Markov (`verify_cap = 2^22`, $P_{167} = 2^{167} - 135$):** $\mathbb{E}[W] = \binom{M}{2}(d-1)/r = 0.533652$, $\mathbb{E}[F_{\mathrm{per}}] \le 1.7518\times 10^{-8}$, $\mathbb{E}[F_{\mathrm{trunc}}] \le \binom{M}{2} \cdot \frac{2}{P_{167}} = 496.125000$, hence $p_{\mathrm{cap}} = \frac{\mathbb{E}[W + F]}{2^{22} + 1} = 1.184126 \times 10^{-4}$.
3. **Bounded rejection sampling ($R_{\max} = 64$, 11 draws):** $p_{\mathrm{samp}} = 2((2^{255}-(r-1))/2^{255})^{64} + ((2^{255}-r)/2^{255})^{64} + 8((2^{167}-P_{167})/2^{167})^{64} = 7.059659 \times 10^{-66}$.
4. **Stage-1 / duplicate guard (`DUP_GUARD_T = 5e6`):** $p_{\mathrm{dup}} = \mathbb{E}[W + F] / (5 \times 10^6) = 9.933173 \times 10^{-5}$. Excluding at most $2 \cdot 5 \times 10^6$ colliding items leaves strictly distinct $u_1$, on which Stage 2 is **exact 6-wise independent**.
5. **6th-moment 2-associated Stirling `H(4, 4096)` overflow (`cap_node=102%`, `cap_edge=142%`):** With $S_2(6, \cdot) = (1, 25, 15)$, modulo-$2^{48}$ bias $\le P m_{\mathrm{pad}}/P_{167} \le 2^{-79}$, and deviations $\delta_{\mathrm{node}} = \mathrm{cap\_node} - \mu_{\mathrm{node,ub}} - 2 T_{\mathrm{dup}}$, $\delta_{\mathrm{edge}} = \mathrm{cap\_edge} - \mu_{\mathrm{edge,ub}} - 2 T_{\mathrm{dup}}$:
   $$p_{\mathrm{ovf}} = P\!\left(5 \frac{\sum_{j=1}^3 S_2(6,j)\mu_{\mathrm{node,ub}}^j}{\delta_{\mathrm{node}}^6} + 4 \cdot 4096 \frac{\sum_{j=1}^3 S_2(6,j)\mu_{\mathrm{edge,ub}}^j}{\delta_{\mathrm{edge}}^6}\right) = 1.203669 \times 10^{-3}.$$
6. **4-wise Chebyshev 96b-prefix pair bound:** With $p_{96,\mathrm{ub}} = \lceil P_{167}/2^{96} \rceil / P_{167}$, $\mathbb{E}[P_{96}]_{\mathrm{lb}} = \binom{M}{2}/2^{96}$, and $\mathbb{E}[P_{96}]_{\mathrm{ub}} = \binom{M}{2} p_{96,\mathrm{ub}} \approx 0.00192 M$, 4-wise independence zeroes disjoint-pair covariance and bounds triple overlap by $M^3/P_{167}^2$; $p_{96,\mathrm{cheb}}$ bounds the Chebyshev abort event $\Pr[P_{96} > \mathbb{E}[P_{96}] + \mathbb{E}[P_{96}]_{\mathrm{lb}}]$ (giving $P_{96} \le 2\mathbb{E}[P_{96}]_{\mathrm{ub}} \approx 0.00385 M$ on non-abort):
   $$p_{96,\mathrm{cheb}} = \frac{\mathbb{E}[P_{96}]_{\mathrm{ub}} + M^3/P_{167}^2}{(\mathbb{E}[P_{96}]_{\mathrm{lb}})^2} = 1.707297 \times 10^{-24} < 2^{-77}.$$
7. **Final certified lower bound:** $p_{\mathrm{succ}} \ge 0.395 - p_{\mathrm{cap}} - p_{\mathrm{bad}} - p_{\mathrm{samp}} - (p_{\mathrm{dup}} + p_{\mathrm{ovf}} + p_{96,\mathrm{cheb}}) = 0.3935785865\ldots \ge \mathbf{0.393578} > 0.39$.

---

## 7. Reproducible Verification (`evidence.py`)

Package inventory (19 files): `submission.json`, `proof.md`, 9 stdlib Python modules (`evidence.py`, `ledger.py`, `ledger_prob.py`, `solver_e2e.py`, `curves_bls12.py`, `crt7_proth122.py`, `hypercube_verify.py`, `arm64_kernel_audit.py`, `arm64_emu.py`), and 8 scalar ARMv8.0-A `.s` units (`r16_dif_kernels.s`, `r16_dit_kernels.s`, `dit_exit_kernels.s`, `r8_dif_kernels.s`, `r8_dit_kernels.s`, `fwd_modq7_asm.s`, `explicit_crt7_asm.s`, `aux_kernels.s`).

Running `PYTHONDONTWRITEBYTECODE=1 python3 evidence.py <<< '{"quick": true}'` verifies all 13 gates (`checks_ok: true`, ~2.3 s, zero stderr): `online_parameter_construction_verified`, `within_claim_exact`, `per_node_fits_48bit_va`, `ram_preproc_within_claim_exact`, `prob_exceeds_0_39`, `crt7_t4_proth_zero_overflow`, `arm64_scalar_kernels_verified` (`32` kernels / `8` `.s` files), `production_twiddle_schedule_verified`, `ntt_1d_t4_proth_crt7_exact`, `hamming_h4_and_hypercube_exact`, `pairing_fapi1_kat_and_reduction` (`py_ecc` v8.0.0 KATs, `fapi1_non_generator_reduction_exact`, `kcoll_challenge_invariance_exact`, `14` malformed rejections, Tier-1 periods), `fapi1_e2e_all_passed` (toy `solve_fapi1_json_e2e`, `Tower-Torus12`, `secant_coverage_calibration`, Tier-2/3 calibration), and `radix_bsearch_merge_exact`.
