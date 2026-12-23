# Self-Contained Classical Complexity Proof for `bls12-381-fixed-g1-invert-g2` (`orbit-t4-r16opt-torus12-h4-v43`)

> **GoJackzi exact-ceiling + gate retune (2026-12-23).** Two GoJackzi ingredients on odinfree v43 (declared dependency, evidence reproduced `checks_ok: true`): (1) exact-ceiling claim tightening (filed first, VALID/review), then (2) FIX-U gate retune below. Final claim/certificate are in the headline table; exploratory `plausible_not_refuted` validity inherited from v43 heuristics (H-SC, H-FP) -- not a certification or practical break.

> **GoJackzi FIX-U gate retune (2026-12-23).** Builds on GoJackzi exact-ceiling filing `9d1bcae6-2111-4330-b572-072de0555125` (itself on odinfree v43 `4eb38d56-1e46-4c0f-9ff9-58a3284db4b4`; both declared dependencies). Second GoJackzi ingredient: retune the FIX-U gate target from `3901/10000 = 0.390100` to `39001/100000 = 0.390010` (still `> 0.39`), giving `K_gate = 7656554559955222960`, `p_gate = 0.41506265`, exact `p_succ >= 0.390010`, and lower expected work; claim tightened accordingly with exact integer certificate checked as `within_claim_exact`. No kernel/algorithm/memory term changed.

## 1. Headline Theorem, Target Scope, and `classical-group-work-v2` Summary

### 1.1 Target Scope (`bls12-381-fixed-g1-invert-g2`, FAPI-1)

The challenge independently samples $b \sim \operatorname{Unif}(\{1,\dots,r-1\})$ and $a \sim \operatorname{Unif}(\{0,\dots,r-1\})$, sets $P = [b]P_0 \in G_1 \setminus \{\infty\}$ and $z = e(P, Q_0)^a \in G_T$ (including $z = 1$ when $a = 0$), and supplies **only** canonical UTF-8 JSON `{"P": ..., "z": [...]}` (no $a$, $b$, preimage, coins, auxiliary powers, or $n$ parameter). Crucially, `P` is an **independently uniform arbitrary nonidentity point in `G1`** fixed for that instance -- **not** chosen by the solver and **not** fixed to `P0` across instances. A valid output is canonical JSON `{"Q": ...}` encoding $Q \in G_2$ (`null` iff `z = 1`) satisfying $e(P, Q) = z$ across all 12 polynomial-basis `Fp` coordinates for **that exact supplied `P`** (substituting another `P` or returning a scalar is invalid).

### 1.2 Machine Model, Cost Normalization, and Claim Table

The attack executes single-target, cold-start (zero future-target amortization, zero nonuniform advice) on $P = 2^{48}$ standard **scalar ARMv8.0-A 64-bit GPR-only** processors (zero SIMD/NEON/FP/SVE/non-native instructions) connected as the 4D 4096-ary Hamming graph $H(4, 4096)$ ($s = 4$, $R = 4096 = 2^{12}$, $b = 12$ bits/coord, degree $16{,}380$, native 48-bit user VA $= 256\text{ TiB}$/node).

Per `tracks/classical-group-work-v2.json` and `tracks/docs/COST_MODEL.md`, all expected work across all $P$ processors is summed into exact scalar ARMv8.0-A instructions $T_{\exp}$ ($H = 0$ separate reference ops, zero double-counting) and divided by **$C = 20,000$ scalar AArch64 instructions per BLS12-381 dense `Fp12` multiplication** (rounded from pinned `blst_fp12_mul` $= 22{,}996$ Ir):

| Field (`classical-group-work-v2`) | Value | Exact Basis |
| --- | ---: | --- |
| `time_log2` (claimed bound) | `86.611975` | Computed `86.611912` (`+0.000063` b reserve; $T_{\exp}^{40000} \le 20{,}000^{40000} \cdot 2^{3464479}$ exact) |
| `time_unit` | `target-group-operations` | Fixed $C = 20,000$ Ir per **BLS12-381 dense `Fp12` multiplication** |
| `memory_log2_bytes` | `95.659561` | Peak `62,574,460,592,335,154,722,228,928,512` B total (`202.189 TiB < 2^48` B/node) |
| `preprocessing_log2` | `78.244220` | Conservative opened-run cold setup, twiddles, Win17, `60K` barriers (expected `76.975621`; **in `time_log2`**) |
| `success_probability` | `0.390010` | Exact rational `FIX-U` lower bound $p_{\mathrm{gate}} \cdot p_{\mathrm{run}} \ge 39001/100000 > 0.39$ (`p_run >= 0.939641`, conditional on `H-SC`, `H-FP`) |
| `nonuniform_advice_log2_bytes` | `0.000000` | `0` B advice; all parameters built deterministically online from `(p, r, u_bls)` |

**Scope:** Analytic classical expected-work complexity bound with physically unrealizable storage ($\approx 2^{95.66}$ B) conditional on two disclosed fixed-instance heuristics (`H-SC`, `H-FP`), not a practical break or full-size run.

---

## 2. Exact FAPI-1 Reduction, Wire Codec, and Challenge-Invariance

### 2.1 Profile Constants & Cold-Start Protocol (`solve_fapi1_json_e2e`)

From `tracks/bls12-381-fixed-g1-invert-g2/target-profile.json`: 381-bit prime `p = 0x1a0111ea397fe69a4b1ba7b6434bacd764774b84f38512bf6730d2a0f6b0f6241eabfffeb153ffffb9feffffffffaaab`, 255-bit prime `r = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001`, `u_bls = -0xd201000000010000` ($r = u_{\mathrm{bls}}^4 - u_{\mathrm{bls}}^2 + 1$, $p \equiv u_{\mathrm{bls}} \pmod{r}$), $E_1: y^2 = x^3 + 4$ ($G_1 = \langle P_0 \rangle$), $E_2: y^2 = x^3 + 4(1+u)$ ($G_2 = \langle Q_0 \rangle$), $F_{p^{12}} = F_p[w]/(w^{12}-2w^6+2) \cong F_{p^6}[w]/(w^2-v)$ ($v^3 = \xi = 1+u$, $u^2 = -1$), and pinned pairing $e(P, Q) := \texttt{py\_ecc.optimized\_bls12\_381.pairing}(Q, P, \texttt{final\_exponentiate=True})$ (`py_ecc` v8.0.0 commit `04151f01f59f902ab932a51e0ca0ebce3883fc51`, verified against independent `PyEccFQ12` final exponentiation and pinned KATs `PINNED_PYECC_V8_G0_COEFFS`, `PINNED_PYECC_V8_G7_11_COEFFS` in `curves_bls12.py`).

On input `{"P": ..., "z": [...]}` at Processor `0`:
1. **Canonical Decode & Validation (`decode_challenge_json` in `solver_e2e.py`):** Reject duplicate/extra/missing keys, `P = null` (`infinity`), noncanonical hex, coords $\ge p$, off-curve or cofactor points (`[r]P != infinity`), `len(z) != 12`, `z = 0`, or `z^r != 1` (`"P"` is `{x, y}` in 96-lowercase-hex canonical `Fp`; `14` malformed tests verified rejected in `verify_production_pyecc_interop`).
2. **Identity Target (`z = 1`):** Return `{"Q": null}` immediately (`e(P, infinity) = 1`, success probability `1`, $O(1)$ work; bypasses the `FIX-U` gate).
3. **FIX-U Independent 64-Bit Gate (Sec. 3.1):** For non-identity `z != 1`, Processor `0` draws one fresh uniform 64-bit algorithm coin $U \sim \operatorname{Unif}(\{0,\dots,2^{64}-1\})$ (`ir_gate = 256` Ir). If $U \ge K_{\mathrm{gate}} = 7{,}656{,}554{,}559{,}955{,}222{,}960$ (`0x6a418bce5d8741b0`), Processor `0` immediately halts and emits the abort/failure sentinel (distinct from `{"Q": null}`), paying only $W_{\mathrm{abort}} \le 350{,}000{,}256$ Ir. Otherwise ($U < K_{\mathrm{gate}}$, probability $p_{\mathrm{gate}} = K_{\mathrm{gate}}/2^{64} = 0.41506265\ldots$), Processor `0` opens the full progressive attack below.
4. **Online Parameter Construction (`construct_online_parameters_from_pr` in `evidence.py`):** Strictly from `(p, r, u_bls)`: factor $r - 1 = u_{\mathrm{bls}}^2(|u_{\mathrm{bls}}|-1)(|u_{\mathrm{bls}}|+1)$ (`2,137,027` trial steps), enumerate all `71,424` divisors $12 \mid d$, select max $d < 2^{79}$ ($d = 602{,}998{,}594{,}393{,}581{,}220{,}931{,}448$), find primitive root $g_r = 7$ mod $r$, scan downward from $t = 724$ for the 7 certified 4th-Power Special-Proth-$2^{84}$ primes, and scan upward for Pseudo-Mersenne $P_{167} = 2^{167} - 135$. Total `87,393,840 <= 200,000,000` Ir (charged inside `setup_final = 350,000,000` Ir; `0` B advice).
5. **FAPI-1 to $G_T$-DLP Reduction & Lift:** Compute `g = e(P, Q0)` via one cold-start Optimal Ate pairing (`~25M` Ir, inside `setup_final`). Because $P \neq \infty$ and $r$ is prime, $g$ generates $G_T$ and there is a unique $x = a \in \{1,\dots,r-1\}$ with $g^x = z$. Solve $g^x = z$ via the progressive single-list attack (Sec. 3), verify $g^x = z$, compute $Q := [x]Q_0$ (`<= 5M` Ir), verify $e(P, Q) = z$ across all 12 coordinates (`~25M` Ir, inside `setup_final`), and output canonical `{"Q": ...}`.

### 2.2 Theorem 2.1 (Exact Challenge-Invariance Across Arbitrary Nonidentity `P`)

**Theorem 2.1.** *Let $g_0 := e(P_0, Q_0)$, let `P = [b]P0` ($b \in F_r^\times$) be any nonidentity input, and set `g = e(P, Q0)` $= g_0^b$. For $H = \langle \omega_d \rangle \le F_r^\times$ and Gaussian period $T_g(a) := \sum_{h \in H} g^{ha} \in F_p$:*
1. *$T_g(a) = \sum_{h \in H} g_0^{(ba)h} = T_{g_0}(ba)$ for all $a \in F_r^\times$.*
2. *Since $aH \mapsto (ba)H$ is a bijection on $F_r^\times / H$, the multiset $\{T_g(C) : C \in F_r^\times / H\}$ and exact coset-collision count $K_{\mathrm{coll}}(g) := |\{\{C_1, C_2\} : C_1 \neq C_2,\; T_g(C_1) = T_g(C_2)\}|$ satisfy $K_{\mathrm{coll}}(g) = K_{\mathrm{coll}}(g_0)$ identically for every $b \in F_r^\times$.*
3. *With fresh $u_1 \sim \operatorname{Unif}(F_r^\times)$, $F(a) = T_g(u_1 a) = T_{g_0}((bu_1)a)$ has identical distribution across all $b \in F_r^\times$, and each checkpoint secant image $U(H, M_k) \subset F_r$ depends only on $(r, H, M_k)$.*

*Hence the opened-run lower bound $p_{\mathrm{run}} \ge 0.939641$, the checkpoint survival upper bounds, and the `FIX-U` gated lower bound $p_{\mathrm{succ}} = p_{\mathrm{gate}} \cdot p_{\mathrm{run}} \ge 0.390010 > 0.39$ hold uniformly for every nonidentity `P` and every $z \in G_T$ (`1` when `z = 1`), and thus over the joint uniform challenge distribution on `(P, z)` and fresh coins.* $\square$

Verified on production BLS12-381 for non-generator $b = 7 \neq 1$ in `solver_e2e.py` (`fapi1_non_generator_reduction_exact: True`, `kcoll_challenge_invariance_exact: True`, plus toy `solve_fapi1_json_e2e` runs with `b_p in {5, 7, 11}`).
---

## 3. Complete End-to-End Algorithm Specification (`FIX-U` Gate + `K = 17` Progressive Early-Exit)

### 3.1 Operating Point, `FIX-U` 64-Bit Gate, & Progressive Outer-Block-Pair Schedule

Core parameters (self-contained algebraic engine backed by all `32` audited scalar ARMv8.0-A kernels across `8` `.s` files):
- Subgroup order $d = 2^3 \cdot 3 \cdot 11 \cdot 19 \cdot 906349 \cdot 2529403 \cdot 52437899 = 602{,}998{,}594{,}393{,}581{,}220{,}931{,}448$ ($\log_2 d = 78.996501$, $12 \mid d \mid (r - 1)$), $L = 1$, $D_{\mathrm{eff}} = d$, $B = 2^{79} > d + 1$, $\mathrm{os} = 8$ ($S_1 = 7B$, $N_{\mathrm{ring}} = 8B = 2^{82} \le 2^{84}$), $c = 6$ ($S_{\mathrm{tot}} = 42B$).
- **Lever 1 (`FIX-U` 64-Bit Independent Coin-Flip Gate):** After canonical input decode/validation and immediate identity-target resolution, Processor `0` draws one fresh independent uniform 64-bit integer $U \sim \operatorname{Unif}(\{0, \dots, 2^{64}-1\})$ (`ir_gate = 256` Ir). With the exact minimal 64-bit threshold
  $$K_{\mathrm{gate}} = 7{,}656{,}554{,}559{,}955{,}222{,}960 = \texttt{0x6a418bce5d8741b0}, \qquad p_{\mathrm{gate}} = \frac{K_{\mathrm{gate}}}{2^{64}} = 0.4150626544\ldots,$$
  Processor `0` aborts immediately if $U \ge K_{\mathrm{gate}}$ (cost $W_{\mathrm{abort}} = 350,000,256$ Ir), and opens the progressive single-list attack iff $U < K_{\mathrm{gate}}$. Because $p_{\mathrm{run}} \ge 0.93964127\ldots$ on opened runs (Sec. 6), exact rational arithmetic certifies
  $$p_{\mathrm{succ}} = p_{\mathrm{gate}} \cdot p_{\mathrm{run}} \ge \frac{39001}{100000} = 0.390010 > 0.39 \qquad \text{and} \qquad \frac{K_{\mathrm{gate}} - 1}{2^{64}} \cdot p_{\mathrm{run}} < \frac{39001}{100000}.$$
- **Lever 2 ($K = 17$ Progressive Symmetric Outer-Block-Pair Checkpoints):** On an opened run, rather than expanding all $M_{\max}$ outputs before checking collisions, the solver streams $K = 17$ symmetric outer-block pairs ($k = 1, \dots, 17$). Each checkpoint $k$ generates one new positive outer block ($6$ inner blocks $= 42B$ outputs) and one new negative outer block ($6$ inner blocks $= 42B$ outputs), emitting $\Delta M = 2 S_{\mathrm{tot}} = 84 \cdot 2^{79}$ new 32B records ($\Delta m_{\mathrm{pad}} = \Delta M / P = 84 \cdot 2^{31} = 180{,}388{,}626{,}432$ records/node, zero padding). After checkpoint $k$, the cumulative symmetric window is $[-k S_{\mathrm{tot}},\, k S_{\mathrm{tot}} - 1]$ of size
  $$M_k = k \cdot 84 \cdot 2^{79}, \qquad M_{\max} = M_{17} = 1428 \cdot 2^{79} = 863{,}173{,}035{,}204{,}845{,}230{,}740{,}209{,}664 = 2.7890625 \cdot 2^{88} < 3 \cdot 2^{88}.$$
  At the end of checkpoint $k$, ONLY the $\Delta M$ new records are routed across $H(4, 4096)$, appended to the previously routed $M_{k-1}$ records in `bufA`, locally 3-pass radix-sorted + scanned via `_merge_scan32_asm`, and verified by Node-0 BSGS. If any candidate yields verified $x$, Node `0` broadcasts `DONE` across $H(4, 4096)$ and all $P$ processors **exit immediately**, skipping checkpoints $k + 1, \dots, 17$.
- **Block-Interleaved 128-Bit Indexing & Modular `mod 2^88` Record Packing:** Positive inner block $t \ge 0$ ($i = t S_1 + r$, $0 \le r < S_1$) receives consecutive 128-bit indices $\mathrm{idx}_u = (2t) S_1 + r$; negative inner block $t$ ($i = -(t S_1 + r) - 1$) receives $\mathrm{idx}_u = (2t + 1) S_1 + r$. Thus every prefix $[0, M_k)$ maps bijectively onto $[-k S_{\mathrm{tot}},\, k S_{\mathrm{tot}} - 1]$, and within each inner block $\mathrm{idx}_u$ increments strictly by $+1$, matching `_crt7_hash_p167_k6_pack32_loop_asm` (`adds x25, x25, #1; adc x26, x26, xzr`). Because `orr x21, x21, x25, lsl #39; extr x22, x26, x25, #25; orr x22, x22, #0x8000000000000000` unconditionally stores `idx_lo = idx_u mod 2^88` with `valid = w3[63] = 1` for every 128-bit `idx_u` (verified bit-exact across `2^88` and `2*2^88` in `arm64_kernel_audit.py`), the 32B record format and `_crt7_hash_p167_k6_pack32_loop_asm` / `_merge_scan32_asm` operate natively across all 17 checkpoints with zero extra packing instructions! On Node `0`, for each candidate pair `(u, v) in [0, 2^88)^2` at checkpoint $k$, the verifier checks all $q_k = \lceil M_k / 2^{88} \rceil \in \{1, 2, 3\}$ lifts $\mathrm{idx}_A = u + a \cdot 2^{88} < M_k$, $\mathrm{idx}_B = v + b \cdot 2^{88} < M_k$ ($\mathrm{idx}_A \neq \mathrm{idx}_B$, at most $q_k^2 \le 9$ lifted pairs, fully billed as $q_k^2$ BSGS runs per candidate).

### 3.2 Gaussian Period $T$ and Palindromic Generating Function $N(X)/D(X)$

On an opened run ($U < K_{\mathrm{gate}}$), Node `0` draws 11 uniform coins via bounded rejection sampling ($R_{\max} = 64$, abort on exhaustion): $u_1, \beta \sim \operatorname{Unif}(F_r^\times)$, $\alpha \sim \operatorname{Unif}(F_r)$, Stage-1 keys $a_1, a_2 \sim \operatorname{Unif}(F_{P_{167}})$ ($a_0 = 1$), and Stage-2 coefficients $c_0, \dots, c_5 \sim \operatorname{Unif}(F_{P_{167}})$.

Set $a_i := x + \alpha + i\beta \bmod r$ ($i \in [-M_{\max}/2, M_{\max}/2 - 1]$), $U_A := z g^\alpha = g^{x+\alpha}$, $V_A := g^\beta$, and $F(a) := T_g(u_1 a) = \sum_{h \in H} g^{u_1 h a}$. Because $\operatorname{ord}_r(p) = 12$ and $12 \mid d$, $p \in H$, so Frobenius permutes the summands, yielding $F(a) \in F_p$ and $F(h'a) = F(a)$ for all $h' \in H$. The generating function over $F_p[[X]]$ is:
$$G_+(X) := \sum_{i=0}^{\infty} F(a_i) X^i = \sum_{h \in H} \frac{U_A^{u_1 h}}{1 - V_A^{u_1 h} X} = \frac{N(X)}{D(X)}, \qquad D(X) = \prod_{h \in H} (1 - V_A^{u_1 h} X) \in F_p[X], \quad \deg(N) < d = \deg(D).$$
Since $-1 \in H$, roots pair as $V_A^{\pm u_1 h}$ with product $1$, so $D(X)$ is **monic palindromic** ($D(0) = 1$, $X^d D(X^{-1}) = D(X)$), and the negative half satisfies:
$$G_-(X) := \sum_{k=0}^{\infty} F(a_{-1-k}) X^k = -X^{-1} G_+(X^{-1}) = \frac{-\operatorname{rev}_{d-1}(N)(X)}{D(X)},$$
sharing the exact same $D(X)$ and inverse chunks $I_0, \dots, I_5$ across both halves and all 17 checkpoints.

### 3.3 Fixed-Base Win17 & `Tower-Torus12` Degree-12 Orbit Leaves (`solver_e2e.py`)

Partition $H$ into $n_{\mathrm{orb}} = d/12 = 50{,}249{,}882{,}866{,}131{,}768{,}410{,}954$ Frobenius orbits $O = \{h_0 p^t \bmod r : 0 \le t < 12\}$.
1. **Fixed-Base Win17:** Each node builds 15-window 17-bit tables for $U_A, V_A$ (`2.227 GiB`/node RAM; build `90.44B <= 95B` Ir/node). Computing $U = U_A^{u_1 h_0}$ or $V = V_A^{u_1 h_0}$ takes `<= 14` `blst_fp12_mul`s (`321,944 <= 330,000` Ir).
2. **`Tower-Torus12` Leaf (`orbit_leaf_torus12_fp`):** Write $V = a + bw$, $U = c + dw$ in $F_{p^{12}} = F_{p^6}[w]/(w^2 - v)$ ($v^3 = \xi = 1 + u$, $u^2 = -1$):
   - **$F_{p^{12}} \to F_{p^6}$ (cyclotomic $V^{p^6} = V^{-1}$):** $(1 - VX)(1 - V^{-1}X) = 1 - sX + X^2$ ($s = 2a$) and $\frac{U}{1-VX} + \frac{U^{p^6}}{1-V^{-1}X} = \frac{p_0 + p_1 X}{1 - sX + X^2}$ with $p_0 = 2c$, $p_1 = -2(ac - vbd) \in F_{p^6}$.
   - **$F_{p^6} \to F_{p^2}$ (cubic norm/trace):** For $s = (s_0, s_1, s_2) \in F_{p^2}^3$, let $e_1 = 3s_0$, $e_2 = 3(s_0^2 - \xi s_1 s_2)$, $e_3 = s_0(s_0^2 - 3\xi s_1 s_2) + \xi s_1^3 + \xi^2 s_2^3$. Then $Q_6(X) := \operatorname{N}_{6/2}(1 - sX + X^2) = 1 - e_1 X + (e_2+3)X^2 - (e_3+2e_1)X^3 + (e_2+3)X^4 - e_1 X^5 + X^6 \in F_{p^2}[X]$, and $P_6(X) = \operatorname{Tr}_{6/2}((p_0 + p_1 X)(1 + c_1 X + c_2 X^2 + c_1 X^3 + X^4)) \in F_{p^2}[X]$ ($c_1 = s - e_1$, $c_2 = s^2 - 3s_0 s + e_2 + 2$) uses 4 cubic `tr62_mul` products.
   - **$F_{p^2} \to F_p$ (conjugation):** $D_O(X) = Q_6(X)\overline{Q_6}(X)$ (deg 12 palindromic) and $N_O(X) = 2 w_s \operatorname{Re}(P_6(X)\overline{Q_6}(X))$ (deg $\le 11$).
   - **Exact Cost:** `144` `Fp` muls (`+12` weight muls $= 156$ `Fp` muls $= 59.7\text{K} + \sim 11\text{K}$ adds $\le 80{,}000$ Ir; `ledger.py` adds another `12*750 = 9,000` Ir/leaf). Verified bit-exact vs naive Frobenius product and `orbit_leaf_trace_newton_fp`.

### 3.4 7-Prime 4th-Power Special-Proth-$2^{84}$ CRT7 & Mixed R16/R8 NTT + Safe DIT Exit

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

- **CRT capacity:** $\log_2(\prod q_j) = 850.440226$ b vs $\log_2(2B(p-1)^2) = 841.401344$ b (`+9.038882` b headroom).
- **Special roots & safe DIT exit (`dit_exit_kernels.s`):** $2^{84} \mid (q_j - 1)$, $q_j \equiv 1 \pmod{2^{64}}$, single-limb $W_8 = t_j \ll 21$ (7-insn `mul_W8`), $W_4 = t_j^2 \ll 42$ (8/9-insn `mul_W4`), canonical $W_{16}, W_{16}^3, c_+, -c_- < q_j/2$ (14-insn `shoup14`), 4/5-insn `red4/red5_barrett_t4`. Every final inverse DIT stage runs `_r16_dit_exit_asm=692` / `_r16_dit_scale_asm=706` / `_r8_dit_exit_asm=260` / `_r8_dit_scale_asm=274` guaranteeing ALL output lanes $< 32 q_j$ even on adversarial `[0, 64q-1]` (`aKJbad`) inputs so `_res_overlap_add_asm` ($< 64 q_j$) feeds `explicit_crt7_fast_loop_asm` (`511` Ir) / `_crt7_hash_p167_k6_pack32_loop_asm` (`898` Ir) strictly inside $[0, 64 q_j)^7$.
- **Coordinate-Aligned $H(4, 4096)$ BPC:** Length-$N$ NTT across `sub_dim` dims uses 1-Swap 2-Pass `[k_loc, sub_dim]` or 2-Swap 3-Pass `[k_loc, p2, p3]` (`[31,24,24]`, `[32,24,24]`, `[34,24,24]` for $B, 2B, 8B$). Each 12-bit swap runs 4095 lockstep rounds (`peer_k = u_k ^ delta`), moving $\frac{4095}{4096} N$ elements via `_bulk_copy_512b_asm` (`2.0625 <= 2.1` Ir/w TX+RX).

### 3.5 Subproduct Tree (`subprod_tree`), Block-Newton `1 -> 2 -> 4 -> 6` (`newton_inv`), & Progressive `series_exp`

1. **Subproduct Tree:** `341`-leaf deg-4092 super-leaves (`99.90%` fill of $2^{12}$), then binary tree with centered palindromic half-size symmetric DFT/IDFT (`H = G/2`) for denominators and time-domain-shifted numerators ($X^{h_2} N_1, X^{h_1} N_2$, preserving `prune_fwd_top = 1`, zero frequency-unshift muls/tables; 10-hop distributed reflection/shift billed), single-reduce `_pw_ratmerge_direct_loop_asm` (`52` Ir, $< 1.5 q_j$) and `_pw_mul_122_loop_asm` (`32` Ir, $< 2 q_j$) enabling `skip_intt_s1 = True`.
2. **Zero-`4B` Newton + Block-Newton `1 -> 2 -> 4 -> 6`:** Part (a) $1 \to B$ doubling; Part (b) $B \to 2B \to 4B \to 7B$ via length-$B$ wraps + length-$2B$ block NTTs (zero `4B` NTTs); Part (c) Block-Newton `1 -> 2 -> 4 -> 6` producing $I_0, \dots, I_5$ with cached pre-scaled $\mathrm{NTT}_{8B,\mathrm{sc}}(I_0, I_1)$ via Pass-3 `_r8_dif_scale_asm` ($2^{24}$ extra twiddles). Remaining $I_2, \dots, I_5$ are pre-scaled once upfront per opened run.
3. **Progressive Checkpoint Loop ($k = 1, \dots, 17$):**
   - **Checkpoint `k = 1`:** Run 1 forward pruned-3 $\mathrm{NTT}_{8B}(R_0^+)$, derive $\mathrm{NTT}_{8B}(R_0^-)[j] = (-\omega^{(d-1)j})\mathrm{NTT}_{8B}(R_0^+)[-j \bmod 8B]$ via frequency-domain `rev(N)` reuse (8-hop distributed reflection + `2 * 32` Ir/elem twist), emit `12` unscaled inner blocks (`6` pos + `6` neg) via chunk-fused 898-Ir `_crt7_hash_p167_k6_pack32_loop_asm` directly into $\Delta M = 84B$ 32B records (`idx_u in [0, 84B)`), and on the fly execute `2 * w_fold_tail` (`B * ir_crt7_modp + S_tot * ir_fp_addsub` per branch) to accumulate the running length-$B$ folds $(F_1^+, F_1^-)$ and $B$-element tails while keeping $(R_0^+, F_1^+, R_0^-, F_1^-)$ (`4 * B_loc * 64` B) live inside `stream_node` across Phase 5 and Phase 6.
   - **Checkpoints `k = 2..17`:** Only executed if checkpoint `k - 1` neither succeeded nor aborted. Start by running the deferred length-$B$ cyclic NTT wrap `2 * w_wrap_ntt` (`B * ir_fwd_modq7 + 7*(NTT_B + INTT_B + B*pw_mul) + D_eff*(ir_crt7_modp + ir_fp_addsub)` per branch) to compute $R_{k-1}^{\pm}$ from the held $(R_{k-2}^{\pm}, F_{k-1}^{\pm})$, then run `2` forward pruned-3 $\mathrm{NTT}_{8B}(R_{k-1}^{\pm})$ and emit `12` unscaled inner blocks into $\Delta M = 84B$ new 32B records (`idx_u in [(k-1)*84B, k*84B)`). For $k \le 16$, accumulate `2 * w_fold_tail` on the fly and hold $(R_{k-1}^{\pm}, F_k^{\pm})$ in `stream_node`; at terminal $k = 17$, skip `w_fold_tail` and free `stream_node` immediately before routing/sorting.
   - **Incremental Routing, Cumulative Sort, & Early-Exit Check at Checkpoint `k`:**
     - **Route ONLY batch `k` ($\Delta M = 84B$):** 4 lockstep 12-bit stages on `h[47:0]` (`_part_32b_hist_scatter_asm = 16` Ir; `cap_node_batch = ceil(1.02 * dm_pad) = 183,996,398,961`, `cap_edge_batch = ceil(3.00 * dm_pad / 4096) = 132,120,576`, `cap_edge_pct = 300%`; abort on overflow).
     - **Append & Cumulative Local Sort (`M_k = k * 84B`):** Copy batch `k`'s arrived records into cumulative buffer `bufA` (billed `P * hop_ir_32b(cap_node_batch)`; abort if cumulative node count $> \mathrm{cap\_node}_k = \lceil 1.02 \cdot k \cdot \Delta m_{\mathrm{pad}} \rceil$), run 3-pass 48b local radix sort (`17 + 17 + 19 = 53 <= 54` Ir/rec) ping-ponging `bufA <-> bufB` (leaving sorted output in `bufB` and freeing `bufA`), and scan equal-96b-prefix runs via `_merge_scan32_asm` (`12` fast / `14` wc `<= 16` Ir/rec, invoked with `x3 = verify_cap + 1 = 2^22 + 1` into a `(2^22 + 1) * 32 = 134,217,760` B `cand_buf`) for full 167-bit `h` + `valid=1` equality.
     - **Global Candidate Cap & Node-0 Lifted BSGS:** Saturating global sum checks $C_{\mathrm{tot}} \le 2^{22}$ (abort cleanly whenever $C_{\mathrm{tot}} \ge 2^{22} + 1$, guaranteed observable because each node captures up to $2^{22} + 1$ local candidates) and gathers all $\le 2^{22}$ candidate pairs `(u, v)` to Node `0`. For each candidate, Node `0` tests all $q_k^2$ modular lifts ($q_k = \lceil M_k / 2^{88} \rceil \in \{1, 2, 3\}$) via deterministic unbalanced Frobenius-canonicalized BSGS ($m_{\mathrm{baby}} = 2^{36}$, 608B records, 288-pass 16b radix; $m_{\mathrm{giant}} = 731{,}232{,}035{,}704$, 37-probe MSB binary search). On finding verified $x$, Node `0` broadcasts `DONE` across $H(4, 4096)$ and **halts all processors immediately**.

---

## 4. Formula-Level Expected-Work Derivation (`ledger.py`) and 6-Phase Progressive RAM Schedule

All expressions match `ledger.py` (`evaluate_headline`, `PROF_H4`) in exact `Fraction` / integer arithmetic, normalized by **$C = 20,000$ scalar ARMv8.0-A instructions per BLS12-381 dense `Fp12` multiplication**.

### 4.1 1D Distributed Mixed R16/R8 NTT Cost Formula (`ntt_1d_cost`)

Exact per-prime 1D distributed transform costs across all 32 audited scalar ARMv8.0-A kernels (`8` `.s` files):

| Transform (per prime, `sub_dim=48`) | Pass Stages | `(n_r8, n_r16)` | Exact Compute Ir (`Ir/el`) | Exact Route Ir (`Ir/el`) |
| --- | --- | --- | ---: | ---: |
| `NTT_B` fwd | `[31, 24, 24]` | `(1,7),(0,6),(0,6)` | `497,284,080,449,875,091,635,830,784` (`822.6875`) | `12,570,349,281,588,636,853,207,040` (`20.7959`) |
| `INTT_B` (`m1_skip`, scaled) | `[31, 24, 24]` | `(1,7),(0,6),(0,6)` | `500,533,068,590,089,407,542,853,632` (`828.0625`) | `12,570,349,281,588,636,853,207,040` (`20.7959`) |
| `NTT_2B` fwd (`prune=1`) | `[31 (+1p), 24, 24]` | `(1,7),(0,6),(0,6)` | `1,006,657,418,758,126,502,965,936,128` (`832.6875`) | `25,140,698,563,177,273,706,414,080` (`20.7959`) |
| `INTT_2B` (`m1_skip`, scaled) | `[32, 24, 24]` | `(0,8),(0,6),(0,6)` | `1,014,742,110,176,799,335,571,783,680` (`839.3750`) | `25,140,698,563,177,273,706,414,080` (`20.7959`) |
| `NTT_8B` fwd (`fused_scale`) | `[34, 24, 24]` | `(2,7),(0,6),(0,6)` | `4,143,291,015,628,896,309,667,168,256` (`856.8125`) | `100,562,794,252,709,094,825,656,320` (`20.7959`) |
| `NTT_8B` fwd (`prune=3`) | `[31 (+3p), 24, 24]` | `(1,7),(0,6),(0,6)` | `4,062,897,448,607,634,970,946,568,192` (`840.1875`) | `100,562,794,252,709,094,825,656,320` (`20.7959`) |
| `INTT_8B` (`m1_skip`, `exit`) | `[34, 24, 24]` | `(2,7),(0,6),(0,6)` | `4,155,380,273,825,042,601,414,230,016` (`859.3125`) | `100,562,794,252,709,094,825,656,320` (`20.7959`) |

### 4.2 Exact 17-Checkpoint Survival & Expected-Work Accounting (`ledger.py`)

With exact opened-run upfront work $W_0$ (`leaves_orbit` + `subprod_tree` + `newton_inv` + `4` pre-scaled $I_2..I_5$ + `coord_barriers_twid` with `60,000` barriers + `setup_final` + `ir_gate`) and per-checkpoint incremental work $\Delta W_k$ weighted by exact rational survival upper bound $s_k = \min(1,\, 1 - p_{\mathrm{cov},k-1} + p_{\mathrm{bad}}(M_{k-1}))$ ($s_1 = 1$, Sec. 6.3):
$$\mathbb{E}[W_{\mathrm{run}}] \le W_0 + \sum_{k=1}^{17} s_k \cdot \Delta W_k + \sum_{k=2}^{17} 14 \binom{M_k}{2} p_{\mathrm{bad}}(M_{k-1}) \le 5,697,701,890,678,787,529,287,527,791,251\text{ Ir},$$
and after applying the independent `FIX-U` 64-bit gate ($p_{\mathrm{gate}} = K_{\mathrm{gate}} / 2^{64} = 0.41506265\ldots$):
$$\mathbb{E}[W] = (1 - p_{\mathrm{gate}}) W_{\mathrm{abort}} + p_{\mathrm{gate}} \mathbb{E}[W_{\mathrm{run}}] \le T_{\exp} = 2,364,903,270,627,391,274,797,190,087,361\text{ Ir}$$ (with exact survival sum $\sum_{k=1}^{17} s_k = 8.162955 \approx 8.163$ outer-block pairs out of `17`).

| $k$ | $M_k / 2^{88}$ | $q_k$ | $\lambda_k$ | Poisson $1-e^{-\lambda_k}$ | $p_{\mathrm{cov},k}$ (`c0=191/200`) | Survival $s_k$ | `cap_node_k` | $p_{\mathrm{ovf,cum},k}$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | `0.16406` | `1` | `0.014824` | `0.014714` | `0.014052` | `1.000000` | `183,996,398,961` | `1.14e-08` |
| 2 | `0.32812` | `1` | `0.059295` | `0.057571` | `0.054980` | `0.985948` | `367,992,797,922` | `1.42e-09` |
| 3 | `0.49219` | `1` | `0.133413` | `0.124896` | `0.119276` | `0.945020` | `551,989,196,882` | `4.19e-10` |
| 4 | `0.65625` | `1` | `0.237179` | `0.211150` | `0.201648` | `0.880724` | `735,985,595,843` | `1.76e-10` |
| 5 | `0.82031` | `1` | `0.370592` | `0.309674` | `0.295739` | `0.798352` | `919,981,994,804` | `9.02e-11` |
| 6 | `0.98438` | `1` | `0.533652` | `0.413541` | `0.394931` | `0.704261` | `1,103,978,393,764` | `5.22e-11` |
| 7 | `1.14844` | `2` | `0.726360` | `0.516334` | `0.493099` | `0.605069` | `1,287,974,792,725` | `3.28e-11` |
| 8 | `1.31250` | `2` | `0.948715` | `0.612762` | `0.585187` | `0.506901` | `1,471,971,191,686` | `2.20e-11` |
| 9 | `1.47656` | `2` | `1.200717` | `0.699022` | `0.667566` | `0.414813` | `1,655,967,590,646` | `1.54e-11` |
| 10 | `1.64062` | `2` | `1.482367` | `0.772900` | `0.738120` | `0.332434` | `1,839,963,989,607` | `1.13e-11` |
| 11 | `1.80469` | `2` | `1.793664` | `0.833650` | `0.796136` | `0.261880` | `2,023,960,388,568` | `8.46e-12` |
| 12 | `1.96875` | `2` | `2.134608` | `0.881709` | `0.842032` | `0.203864` | `2,207,956,787,528` | `6.51e-12` |
| 13 | `2.13281` | `3` | `2.505200` | `0.918341` | `0.877015` | `0.157968` | `2,391,953,186,489` | `5.12e-12` |
| 14 | `2.29688` | `3` | `2.905439` | `0.945275` | `0.902738` | `0.122985` | `2,575,949,585,449` | `4.10e-12` |
| 15 | `2.46094` | `3` | `3.335325` | `0.964397` | `0.920999` | `0.097262` | `2,759,945,984,410` | `3.33e-12` |
| 16 | `2.62500` | `3` | `3.794859` | `0.977514` | `0.933526` | `0.079001` | `2,943,942,383,371` | `2.75e-12` |
| 17 | `2.78906` | `3` | `4.284040` | `0.986213` | `0.941834` | `0.066474` | `3,127,938,782,331` | `2.29e-12` |

Expected gated component breakdown (`p_gate * E[comp_run]`, rounded up per component; sum $\ge T_{\exp}$):

| Component | Expected Scalar ARMv8.0-A Instructions (`Ir`) | Share | $\log_2(\text{Ir})$ |
| --- | ---: | ---: | ---: |
| `series_exp` (progressive `K=17`, $\sum s_k = 8.163$ outer-block pairs) | `1,674,205,223,788,097,417,100,998,455,527` | `70.794%` | `100.4013` |
| `subprod_tree` (341-leaf super-leaves + online twiddles) | `321,002,101,571,867,271,256,476,949,984` | `13.574%` | `98.0185` |
| `newton_inv` (zero-`4B` + Block-Newton `1->2->4->6` + online twiddles) | `202,275,936,536,046,924,324,007,901,608` | `8.553%` | `97.3522` |
| `radix_bucket_sort_merge` (inc. `H(4,4096)` route + append + 3-pass sort + `A_bad` $P_{96}$) | `99,053,568,586,078,383,803,548,420,087` | `4.188%` | `96.3222` |
| `hcube_ntt_route` (`H(4, 4096)` 4-hop BPC transpose + reflection) | `49,436,427,259,925,067,878,041,651,540` | `2.090%` | `95.3196` |
| `leaves_orbit` (Fixed-Base Win17 + Tower-Torus12 `80K` deg-12 leaves) | `15,636,380,268,703,973,848,721,756,589` | `0.661%` | `93.6589` |
| `coord_barriers_twid` (cold twiddles + Win17 build + `60K` barriers + early-exit bcast) | `2,971,671,370,362,464,547,822,182,053` | `0.126%` | `91.2633` |
| `verify_cands` (Node-0 `2^36` BSGS, `q_k^2 <= 9` lifts, `<= 2^22` cap/ckpt) | `321,961,246,309,772,037,222,769,720` | `0.014%` | `88.0570` |
| `setup_final` (+ `ir_gate = 256`) | `350,000,256` | `0.000%` | `28.3828` |
| **Total $T_{\exp}$ (`log2(T_exp/20,000) = 86.611912 <= 86.611975`)** | **`2,364,903,270,627,391,274,797,190,087,361`** | **`100.000%`** | **`100.8996`** |

Exact integer certificate: $T_{\exp}^{40000} \le 20{,}000^{40000} \cdot 2^{3464479}$. Opened-run cold preprocessing: $\log_2(T_{\mathrm{pre,run}}/20,000) \le 78.244220$ (expected gated preprocessing $\le 76.975621$, both strictly included in $T_{\exp}$).

### 4.3 Exact 6-Phase Progressive Disjoint RAM Schedule (`< 2^48` B Native VA/Node)

`fixed_local` $= 18{,}572{,}252{,}024{,}320$ B (`16.891 TiB`: `16.888 TiB` twiddles + `1.000 GiB` edge rings + `2.227 GiB` Win17 + `32 MiB`), `stream_node` $= 15{,}324{,}443{,}312{,}128$ B (`13.938 TiB`, holding dual-branch `(4 * B_loc) * 64` B for `(R_{k-1}^+, F_k^+, R_{k-1}^-, F_k^-)` plus `NTT_{8B}(I_0..I_5)`, `NTT_B(D)` + tail, and ring scratch; kept live across checkpoints `k = 1..16` and freed before routing/sorting at `k = 17`), `bsgs_node0` $= 83{,}562{,}883{,}710{,}976$ B (`76.000 TiB`), and `cand_buf` $= 134{,}217{,}760$ B (`(2^22 + 1) * 32` B). Every phase is maximized over all $k \in \{1, \dots, 17\}$ in `compute_ram_schedule_exact`:

| Phase | Peak Per-Node Allocation (`+ fixed_local`) | Per-Node Bytes (`TiB`, $\log_2$) | Total $\log_2$(B) |
| --- | --- | ---: | ---: |
| 1 (Init) | `0` | `18,572,252,024,320` (`16.891`, `44.0783`) | `92.0783` |
| 2 (Tree) | `6*B_loc*64 + (64+32+14*16)*B_loc` | `20,084,080,512,512` (`18.266`, `44.1912`) | `92.1912` |
| 3 (Newton) | `max(newt_b, newt_c)` (incl. `cache_I_and_R`) | `34,583,890,103,808` (`31.454`, `44.9752`) | `92.9752` |
| 4 (Stream, `k=17`) | `stream_node + cap_node_16*32 + dm_pad*32` | `133,875,287,650,144` (`121.759`, `46.9279`) | `94.9279` |
| **5 (Sort, `k=16`)** | **`stream_node + 2*cap_node_16*32 + cand_buf`** | **`222,309,142,089,952` (`202.189`, `47.6596`)** | **`95.6596`** |
| 6 (BSGS, `k=16`) | `stream_node + cap_node_16*32 + bsgs_node0 + cand_buf` | `211,665,869,533,056` (`192.509`, `47.5888`) | `95.5888` |

Note: At checkpoint `k = 16`, Phase 5 batch routing (`137.610 TiB`, `151,303,816,650,112` B) and batch append (`121.864 TiB`, `133,990,736,371,072` B) sit strictly below Phase 5 local sort (`202.189 TiB`); after the odd 3rd radix pass writes sorted output to `bufB`, `bufA` is freed before Node-0 BSGS (`192.509 TiB`). At `k = 17`, `stream_node` is freed (`198.961 TiB` sort; `92.891 TiB` BSGS). All phases sit strictly below `256 TiB = 2^48 B` (`53.811 TiB` native 48-bit VA headroom; exact outward-rounded ceiling `2^47.659561` B/node, `2^95.659561` B total).
---

## 5. Audited Scalar ARMv8.0-A Kernel Inventory (32 Kernels Across 8 `.s` Files)

All 32 kernels across all **8 `.s` files** pass static scalar ARMv8.0-A GPR-only ISA auditing (`arm64_emu.py`, 16B SP align, zero SIMD/NEON/FP), strict `clang -Werror` assembly, bit-exact dynamic execution across all 7 `T4_PRIME_SPECS` in `arm64_kernel_audit.py` (incl. extremal `[0, 64q-1]` `aKJbad` `< 32q` all-lane tests on all 4 DIT exit/scale kernels AND explicit `idx_u >= 2^88` / `2*2^88` wrap-around tests on `_crt7_hash_p167_k6_pack32_loop_asm` verifying `idx_wrap_2p88_exact = True`), and native Linux/AArch64 Valgrind Callgrind `rem = 0`:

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
| `explicit_crt7_asm.s` | `_crt7_hash_p167_k6_pack32_loop_asm` | `898` | `898` | Chunk-fused Explicit CRT7 + `P_167(k=6)` + 32B pack (`idx mod 2^88`) |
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

## 6. Probability Analysis, Progressive Survival Proof, & Formal Disclosure of Heuristics (`H-SC`, `H-FP`)

### 6.1 Heuristic `H-SC` (Multi-Checkpoint Normalized Secant Coverage)

**Definition:** Exclude the 6 small-ratio elements $E_6 := \{1, -1, u_{\mathrm{bls}}, -u_{\mathrm{bls}}, u_{\mathrm{bls}}^{-1}, -u_{\mathrm{bls}}^{-1}\} \subset H$ (since $|u_{\mathrm{bls}}| \approx 2^{63.7} \ll M_k$, whereas $|u_{\mathrm{bls}}^2| \approx 2^{127.4} \gg M_{17} \approx 2^{89.48}$). For each checkpoint $k \in \{1, \dots, 17\}$ with symmetric window $[-M_k/2,\, M_k/2 - 1]$, define the nested deterministic subsets
$$U_k := U(H, M_k) = \left\{\frac{h j - i}{1 - h} \bmod r : -\frac{M_k}{2} \le j < i < \frac{M_k}{2},\; h \in H \setminus E_6\right\}, \qquad U_1 \subset U_2 \subset \dots \subset U_{17} \subset F_r.$$
Because $(\alpha, \beta) \sim \operatorname{Unif}(F_r \times F_r^\times)$ independently of $x$, $s := (x + \alpha)\beta^{-1} \bmod r$ is exact uniform on $F_r$.

**Heuristic Statement (`H-SC`):** With exact intensity $\lambda_k := \binom{M_k}{2}(d - 6)/r$ (spanning $\lambda_1 = 0.014824$ through $\lambda_{17} = 4.284040 \ge 42840/10000$, hard-asserted in `ledger_prob.py`) and the **conservative `4.5%` cushion** $c_0 = 191/200 = 0.955$, `H-SC` assumes for every checkpoint $k \in \{1, \dots, 17\}$:
$$\frac{|U_k|}{r} \ge p_{\mathrm{cov},k} := \frac{191}{200}\left(1 - e^{-\lambda_k}\right)$$
(certified in 100% pure-integer exact `Fraction` arithmetic via the alternating Taylor upper bound $e^{-\lambda_k} \le \sum_{j=0}^{34} (-\lambda_k)^j / j!$, guaranteed exact since $34$ is even and $35 > \lambda_{17}$).

**Empirical Support (`secant_coverage_calibration` in `solver_e2e.py`, 9 rows verified in `evidence.py` up to $r = 2.08 \times 10^6$, plus standalone `BLS12_u-56` at $r = 9.83 \times 10^6$):**

| Curve | $r$ | $d$ | $M$ | $\lambda$ | Exact $|U|/r$ | Poisson $1-e^{-\lambda}$ | Ratio vs Poisson | Margin vs `0.955` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `BLS12_u4` (`u=4`) | `241` | `24` | `4` | `0.44813` | `0.36515` | `0.36118` | `1.01098` | `+0.05598` |
| `BLS12_u4` (`u=4`) | `241` | `24` | `8` | `2.09129` | `0.95436` | `0.87647` | `1.08886` | `+0.13386` |
| `BLS12_u-5` (`u=-5`) | `601` | `24` | `6` | `0.44925` | `0.39268` | `0.36189` | `1.08507` | `+0.13007` |
| `BLS12_u-5` (`u=-5`) | `601` | `24` | `12` | `1.97671` | `0.89517` | `0.86148` | `1.03912` | `+0.08412` |
| `BLS12_u-38` (`u=-38`) | `2,083,693` | `156` | `120` | `0.51399` | `0.40094` | `0.40190` | `0.99762` | `+0.04262` |
| `BLS12_u-38` (`u=-38`) | `2,083,693` | `156` | `200` | `1.43255` | `0.76144` | `0.76130` | `1.00018` | `+0.04518` |
| `BLS12_u-38` (`u=-38`) | `2,083,693` | `156` | `260` | `2.42382` | `0.91006` | `0.91142` | `0.99851` | `+0.04351` |
| `BLS12_u-38` (`u=-38`) | `2,083,693` | `156` | `320` | `3.67425` | `0.97290` | `0.97463` | `0.99822` | `+0.04322` |
| `BLS12_u-38` (`u=-38`) | `2,083,693` | `156` | `346` | `4.29658` | `0.98528` | `0.98638` | `0.99888` | `+0.04388` |

Standalone check on `BLS12_u-56` ($r = 9{,}831{,}361$, $d = 240$, $|H \setminus E_6| = 234$) across $M \in \{60, 120, 200, 300, 400, 500, 566, 602\}$ ($\lambda \in [0.0421, 4.3057]$) likewise yields `ratio_vs_poisson` $\in [0.998805, 1.009179]$ (exceeding exact Poisson at every $\lambda \ge 0.17$, `+0.0438..+0.0542` above `0.955`). In `solver_e2e.py`, `progressive_fixu_and_mod_lift_exact` also verifies toy progressive early-exit + `FIX-U` gate + modular index lifting end-to-end on `BLS12_u-5`.

**Limitations & Production-Scale ($r \approx 2^{255}$) Extrapolation Risks:** Toy censuses reach only $r \le 9.83 \times 10^6$ ($\sim 232$ bits below production) and do not prove `H-SC` at $r \approx 2^{255}$. **Failure modes:** (i) Unanticipated additive/multiplicative correlations in $\{(1-h)^{-1} \bmod r : h \in H\}$ pushing $|U_{17}|/r < 0.941834$ would reduce $p_{\mathrm{run}}$ below `0.939641` and could push $p_{\mathrm{gate}} \cdot p_{\mathrm{run}}$ below `0.39` (specifically if $|U_{17}|/r < 0.941809$); (ii) Under-coverage at intermediate checkpoints $k < 17$ ($|U_k|/r < p_{\mathrm{cov},k}$) would increase the true survival probabilities $s_{k+1}$ and push actual $\mathbb{E}[W]$ above the claimed bound (though because $p_{\mathrm{cov},k}$ leaves a `4.5%` cushion below Poisson and exact worst-case `k = 17` (zero early-exit) work is strictly bounded by $2^{88.767058}$ GT / $2^{92.088986}$ G1 opened-run and $2^{87.498459}$ GT / $2^{90.820387}$ G1 after the `FIX-U` gate, only a severe collapse of intermediate coverage could materially degrade $\mathbb{E}[W]$).

### 6.2 Heuristic `H-FP` (Gaussian Period Coset-Collision Cap)

**Definition & Statement:** Across $n = (r-1)/d \approx 2^{175.860589}$ cosets in $F_r^\times / H$, random-map expectation is $\binom{n}{2}/p \approx 2^{-29.979494} \ll 1$ (`eps_cert = 0.105065`). Heuristic `H-FP` assumes $K_{\mathrm{coll}}(g) = K_{\mathrm{coll}}(g_0) \le K_{\max} := 2^{150}$ (`~180` bits slack above random expectation), giving $\rho_{\mathrm{per}} = \frac{2 d^2 K_{\max}}{r(r-1)}$ and $\mathbb{E}[F_{\mathrm{per}}(M_{17})] = \binom{M_{17}}{2}\rho_{\mathrm{per}} \le 1.406276 \times 10^{-7}$.

**Empirical Support (3 Tiers in `solver_e2e.py`):**
- **Tier 1 (Production 381-bit BLS12-381, $d \in \{12, 24, 48, 96\}$, 64 cosets each):** `0` collisions across all 4 rows ($\chi^2_{16} \in [16.5, 23.5]$, mean $T/p \in [0.491, 0.531]$).
- **Tier 2 (Full-coset censuses):** 12 birthday-regime $(p, r, d)$ curves ($r \in [3613, 3709]$, $p \in [3571, 12899]$) observe `49` colliding pairs vs random expectation `55.72` (ratio `0.879` $\in [0.5, 1.5]$); `BLS12_u4` and `BLS12_u-5` (8 rows) observe `1` collision at `(u=4, d=12)` (exp `0.2613`) and `0` on the other 7 rows.
- **Tier 3 (34-bit `BLS12_u-56`, $p = 10{,}647{,}363{,}907$, $r = 9{,}831{,}361$, 200 cosets each, $d \in \{12, 60, 240\}$):** `0` collisions on all 3 rows ($\chi^2_{16} \in [7.04, 18.24]$).

**Limitations & Extrapolation Risks:** No unconditional character-sum bound proves $K_{\mathrm{coll}} \le 2^{150}$ at $d \approx 2^{79}$; Tier 1 tests only $d \le 96$ on 64 cosets, and full censuses reach $r \le 3709$. **Failure mode:** Exact rational sensitivity in `ledger_prob.py` gives three sharp thresholds if $T_g(C)$ collapsed at $d \approx 2^{79}$: $K_{\mathrm{coll}} \ge 2^{172.1}$ (exact $2^{172.066}$) breaks $p_{\mathrm{run}} \ge 0.939641$ via $p_{\mathrm{cap}} + p_{\mathrm{dup}}$; $K_{\mathrm{coll}} \ge 2^{181.9}$ (exact $2^{181.863}$) breaks $p_{\mathrm{succ}} = p_{\mathrm{gate}} \cdot p_{\mathrm{run}} \ge 0.39$ at fixed $K_{\mathrm{gate}}$ via $p_{\mathrm{cap}} + p_{\mathrm{dup}}$; and $K_{\mathrm{coll}} \ge 2^{194.8}$ (exact $2^{194.762}$) pushes $\mathbb{E}[F_{\mathrm{per}}(M_{17})] > 2^{22} = \mathrm{verify\_cap}$.

### 6.3 Exact Progressive Survival Proof & 100% Unconditional Exact-Rational Bounds (`ledger_prob.py`)

**Theorem 6.1 (Exact Progressive Execution & Monotone Abort Bounds).** *Conditioned on `H-SC` ($|U_k|/r \ge p_{\mathrm{cov},k}$ for $k = 1, \dots, 17$) and `H-FP` ($K_{\mathrm{coll}} \le 2^{150}$):*
1. **Checkpoint-$k$ execution probability ($k \ge 2$):** *Checkpoint $k$ executes only if checkpoint $k-1$ neither succeeded nor aborted. Whenever $s \in U_{k-1}$ and no bad shift occurs in $M_{k-1}$ ($\neg A_{\mathrm{bad}}(M_{k-1})$), a recoverable self-collision $(i, j)$ exists inside $M_{k-1}$; if checkpoint $k-1$ does not abort on routing/cap overflow, `_merge_scan32_asm` emits $(u, v)$, Node-0 $q_{k-1}^2$ lifting tests $(i, j)$, BSGS recovers $h$ and $x$, and the algorithm exits at checkpoint $k-1$. Hence*
   $$\{\text{execute checkpoint } k\} \subseteq \{s \notin U_{k-1}\} \cup A_{\mathrm{bad}}(M_{k-1}) \implies \Pr[\text{execute checkpoint } k] \le 1 - p_{\mathrm{cov},k-1} + p_{\mathrm{bad}}(M_{k-1}) =: s_k.$$
2. **Unconditional expected `_merge_scan32_asm` inner-loop work (no unimplemented $P_{96}$ abort needed):** *Write $E_k := \{s \notin U_{k-1}\} \cup A_{\mathrm{bad}}(M_{k-1})$ (which depends only on $(s, \alpha, \beta)$) and decompose all equal-96b-prefix unordered pairs at checkpoint $k$ exhaustively as $P_{96}(M_k) = P_{96}^{\mathrm{hash}}(M_k) + W_k + F_{\mathrm{per},k} + Z_k$, where $P_{96}^{\mathrm{hash}}$ counts distinct-value pairs ($F(a_i) \neq F(a_j)$), $W_k$ counts same-nonzero-coset pairs, $F_{\mathrm{per},k}$ counts distinct colliding nonzero coset pairs under `H-FP`, and $Z_k$ counts pairs containing $a_i = 0$:*
   - ***Distinct-value hash collisions $P_{96}^{\mathrm{hash}}(M_k)$:*** *Because the hash keys $(a_1, a_2, c_0..c_5)$ are drawn strictly independently of $(s, \alpha, \beta, u_1)$ and hence of $E_k$, conditioning on $E_k$ gives $\mathbb{E}[\mathbf{1}_{E_k} \cdot 14 P_{96}^{\mathrm{hash}}(M_k)] \le \Pr[E_k] \cdot 14 \binom{M_k}{2} (\frac{1}{P_{167}} + \frac{\lceil P_{167}/2^{96}\rceil}{P_{167}}) \le s_k M_k \cdot 0.076263\text{ Ir}$, leaving $\ge s_k \cdot 1.923 \cdot P \cdot \mathrm{cn}_k > 10^{26}\text{ Ir}$ of unused headroom inside `ir_merge_scan32 = 16` (`16 - 14 = 2` Ir/rec) at every $k \in \{1,\dots,17\}$.*
   - ***Equal-value pairs $W_k + F_{\mathrm{per},k} + Z_k$ (zero independence assumption needed):*** *Dropping independence from $E_k$ completely via the deterministic upper bounds $\mathbf{1}_{E_k} W_k \le W_k$, $\mathbf{1}_{E_k} F_{\mathrm{per},k} \le F_{\mathrm{per},k}$, and $\mathbf{1}_{E_k} Z_k \le Z_k$, and averaging unconditionally over $(\alpha, \beta)$ (where each $(a_i, a_j)$ is uniform over distinct ordered pairs in $F_r^2$) yields $\mathbb{E}[\mathbf{1}_{E_k} \cdot 14 W_k] \le 14 \mathbb{E}[W_k] = 14\binom{M_k}{2}\frac{d-1}{r} \le 59.98 \le 60\text{ Ir}$, $\mathbb{E}[\mathbf{1}_{E_k} \cdot 14 F_{\mathrm{per},k}] \le 14 \mathbb{E}[F_{\mathrm{per},k}] \le 1.97 \times 10^{-6}\text{ Ir}$, and $\mathbb{E}[\mathbf{1}_{E_k} \cdot 14 Z_k] \le 14 (M_k - 1)\frac{M_k}{r} \le 2.9 \times 10^{-22}\text{ Ir}$ across all $P = 2^{48}$ nodes ($< 10^{-24}$ of the $> 10^{26}\text{ Ir}$ unused headroom in `ir_merge_scan32 = 16`). In addition, `ledger.py` retains the conservative extra term `p96_bad_shift_k` $= 14\binom{M_k}{2} p_{\mathrm{bad}}(M_{k-1})$ inside `radix_bucket_sort_merge` as extra margin.*
3. **Monotone `DUP_GUARD_T` & `verify_cap` bounds:** *Because $M_1 \subset M_2 \subset \dots \subset M_{17}$, if Stage-1/duplicate pairs in $M_{17}$ are $\le T_{\mathrm{dup}} = 5 \times 10^6$ and 167-bit colliding pairs in $M_{17}$ are $\le 2^{22}$, the same bounds hold simultaneously at every checkpoint $k = 1, \dots, 17$ with zero factor-of-$K$ union loss!*
4. **Exact rational terms (`ledger_prob.py`):**
   - **Bad shifts ($M_{17}$):** $p_{\mathrm{bad}} = \frac{M_{17}}{r} + \frac{2 M_{17} - 1}{r} + \frac{8 |u_{\mathrm{bls}}| M_{17}}{r} = 1.992813 \times 10^{-30}$.
   - **Candidate-cap Markov (`verify_cap = 2^22`):** $\mathbb{E}[W(M_{17})] = 4.284040$, $\mathbb{E}[F_{\mathrm{per}}(M_{17})] \le 1.406276 \times 10^{-7}$, $\mathbb{E}[F_{\mathrm{trunc}}(M_{17})] \le \binom{M_{17}}{2} \cdot \frac{2}{P_{167}} = 3982.781250$, hence $p_{\mathrm{cap}} = \frac{\mathbb{E}[W + F]}{2^{22} + 1} = 9.505902 \times 10^{-4}$.
   - **Bounded rejection sampling ($R_{\max} = 64$, 11 draws):** $p_{\mathrm{samp}} = 7.059659 \times 10^{-66}$.
   - **Stage-1 / duplicate guard (`DUP_GUARD_T = 5e6`):** $p_{\mathrm{dup}} = \frac{\mathbb{E}[W + F]}{5 \times 10^6} = 7.974131 \times 10^{-4}$.
   - **6th-moment 2-associated Stirling `H(4, 4096)` overflow across all 17 batches + cumulative node buffers (`cap_node=102%`, `cap_edge_batch=300%`):** $p_{\mathrm{ovf,batch}} = 2.613350 \times 10^{-5}$ per batch, cumulative node sum $\sum_{k=1}^{17} p_{\mathrm{ovf,cum},k} = 1.369 \times 10^{-8}$, total $p_{\mathrm{ovf}} = 17 p_{\mathrm{ovf,batch}} + \sum_{k=1}^{17} p_{\mathrm{ovf,cum},k} = 4.442832 \times 10^{-4}$ (diagnostic 4-wise Chebyshev 96b-prefix tail across all 17 checkpoints: $9.759090 \times 10^{-23}$).
   - **Opened-run certified lower bound:**
     $$p_{\mathrm{run}} \ge 0.94183356 - p_{\mathrm{cap}} - p_{\mathrm{bad}} - p_{\mathrm{samp}} - (p_{\mathrm{dup}} + p_{\mathrm{ovf}}) = 0.93964127\ldots \ge \mathbf{0.939641}.$$
   - **Final `FIX-U` gated certified lower bound:** With exact $K_{\mathrm{gate}} = 7{,}656{,}554{,}559{,}955{,}222{,}960$, $p_{\mathrm{gate}} = K_{\mathrm{gate}} / 2^{64} = 0.41506265\ldots$,
     $$p_{\mathrm{succ}} = p_{\mathrm{gate}} \cdot p_{\mathrm{run}} \ge \frac{39001}{100000} = \mathbf{0.390010} > 0.39.$$ $\square$

---

## 7. Reproducible Verification (`evidence.py`)

Package inventory (19 files): `submission.json`, `proof.md`, 9 stdlib Python modules (`evidence.py`, `ledger.py`, `ledger_prob.py`, `solver_e2e.py`, `curves_bls12.py`, `crt7_proth122.py`, `hypercube_verify.py`, `arm64_kernel_audit.py`, `arm64_emu.py`), and 8 scalar ARMv8.0-A `.s` units (`r16_dif_kernels.s`, `r16_dit_kernels.s`, `dit_exit_kernels.s`, `r8_dif_kernels.s`, `r8_dit_kernels.s`, `fwd_modq7_asm.s`, `explicit_crt7_asm.s`, `aux_kernels.s`).

Running `PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py <<< '{"quick": true}'` verifies all 14 gates (`checks_ok: true`, ~4.4 s, zero stderr): `online_parameter_construction_verified`, `within_claim_exact`, `per_node_fits_48bit_va`, `ram_preproc_within_claim_exact`, `prob_exceeds_0_39`, `fixu_gate_exact`, `crt7_*_zero_overflow`, `arm64_scalar_kernels_verified` (`32` kernels / `8` `.s` files + `idx_wrap_2p88_exact`), `production_twiddle_schedule_verified`, `ntt_1d_*_crt7_exact`, `hamming_h4_and_hypercube_exact`, `pairing_fapi1_kat_and_reduction` (`py_ecc` v8.0.0 KATs, `fapi1_non_generator_reduction_exact`, `kcoll_challenge_invariance_exact`, `14` malformed rejections, Tier-1 periods), `fapi1_e2e_all_passed` (toy `solve_fapi1_json_e2e`, `Tower-Torus12`, 9-row multi-lambda `secant_coverage_calibration` up to `lam = 4.30`, `progressive_fixu_and_mod_lift_exact`, Tier-2/3 calibration), and `radix_bsearch_merge_exact`.
