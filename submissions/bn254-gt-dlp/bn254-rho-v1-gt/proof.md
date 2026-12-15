# `bn254-gt-dlp`: Cycle-Free $\mathbb{Z}_{12}$ Frobenius Pollard-Rho in Base ARMv8-A ($\le 2^{123.30}$)

## 1. Objective, Reduction & Headline Claim

For the protected Ethereum BN254 (`alt_bn128`) target group $G_T = \langle g \rangle \subset \mathbb{F}_{p^{12}}^\times$ of 254-bit prime order $r$, given only a uniform challenge $z = g^x$ ($x \in \{0, \dots, r-1\}$, identity included), we recover $x$ with exploratory algorithmic success probability $\ge 0.39$ at expected total classical work:

- **Submitted `time_log2`:** **`123.30`** (exact rational `12330 / 100`, reference normalization `C = 20,000` scalar 64-bit base ARMv8-A instructions per unit under `classical-group-work-v2`; no BN254 operation automatically costs 1 unit).
- **Exact Ledger Bound (`E[W]`):** `1 + (K_GATE / 2^64) * E_run = 2^123.209562 <= 2^123.30` (`0.090438` bits of unspent headroom ON TOP of a `+2%` mixing safety factor and worst-case odd-phase pricing on 100% of multiplicative steps).
- **Randomized Run Gate (`FIX-U`):** `lo_run = 9999 / 10000`, `K_GATE = 7,194,949,683,715,096,640`, `p_gate = K_GATE / 2^64 = 0.3900390039`, satisfying exact rational `(K_GATE / 2^64) * (9999 / 10000) >= 39 / 100` and `((K_GATE - 1) / 2^64) * (9999 / 10000) < 39 / 100`.
- **Peak Memory (`memory_log2_bytes`):** `2,251,799,815,132,224` bytes (`2^51.000000` B = `2 PiB` DP hash table + `1.38 MiB` multiplier/Shamir tables, code, and scratch; reported conservatively as `<= 51.01`).
- **Preprocessing (`preprocessing_log2`):** `2^34.712288` units (`<= 2^34.72`, including full `2^51`-byte DP hash table zero-initialization via `2^48` 8-byte `str xzr` stores at `2 Ir` each — equivalently `2^47` 16-byte `stp xzr, xzr` pairs at `4 Ir` each, input validation, `z^r = 1`, `12x64` table, and Shamir bases; charged in full inside `E_run` with zero amortization over future targets).
- **Nonuniform Advice (`nonuniform_advice_log2_bytes`):** `0` (only public profile constants are used).

This is a generic-group cryptanalysis submission evaluated under the protected `exploratory-v1` (`plausible_not_refuted`) standard. It makes no finite-field NFS heuristic claims, uses zero SIMD/NEON or optional ISA extensions (`-march=armv8-a -mgeneral-regs-only`), and verifies every inner-loop arithmetic and control instruction by live instruction-by-instruction AArch64 emulation in `experiment.py`.

---

## 2. Exact BN254 `2-3-2` Tower Isomorphism & $\mathbb{Z}_{12}$ Automorphism Structure

From `tracks/bn254-gt-dlp/target-profile.json`:
$$u = \texttt{0x44e992b44a6909f1}, \qquad p = 36u^4 + 36u^3 + 24u^2 + 6u + 1 < 2^{254}, \qquad r = 36u^4 + 36u^3 + 18u^2 + 6u + 1 < 2^{254}.$$
The target field is $\mathbb{F}_{p^{12}} = \mathbb{F}_p[w]/(w^{12} - 18w^6 + 82)$ with $u_{\mathrm{fp2}} = w^6 - 9$, satisfying $u_{\mathrm{fp2}}^2 + 1 = 0$ and $w^6 = 9 + u_{\mathrm{fp2}} =: \xi$. Thus the polynomial basis $[c_0, \dots, c_{11}]$ is canonically isomorphic to the `2-3-2` tower
$$\mathbb{F}_{p^2} = \mathbb{F}_p[u_{\mathrm{fp2}}]/(u_{\mathrm{fp2}}^2+1), \quad \mathbb{F}_{p^6} = \mathbb{F}_{p^2}[v]/(v^3 - \xi), \quad \mathbb{F}_{p^{12}} = \mathbb{F}_{p^6}[w]/(w^2 - v)$$
via the 6-addition linear map $c_i w^i + c_{i+6} w^{i+6} = ((c_i + 9 c_{i+6}) + c_{i+6} u_{\mathrm{fp2}}) w^i$ ($i = 0, \dots, 5$), mapping an element to $R = (g_0 + g_1 v + g_2 v^2) + (h_0 + h_1 v + h_2 v^2) w$ with $g_k, h_k \in \mathbb{F}_{p^2}$.

The Frobenius endomorphism $\psi(R) = R^p$ acts on $G_T$ as scalar exponentiation by $\lambda := p \bmod r$, which has exact multiplicative order $12$ modulo $r$ ($\lambda^6 \equiv -1 \pmod r$, $\lambda^4 \not\equiv 1 \pmod r$). Because $r$ is prime and $12 \mid r - 1$, every non-identity element $R \in G_T \setminus \{1\}$ has a $\langle \psi \rangle$-orbit $[R] = \{\psi^k(R) : k = 0, \dots, 11\}$ of exact cardinality $12$, partitioning $G_T \setminus \{1\}$ into
$$N_{\mathrm{orb}} = \frac{r - 1}{12} \approx 2^{250.011729}$$
disjoint orbits. Crucially, on the `2-3-2` tower coordinates $g_0 = a_0 + a_1 u_{\mathrm{fp2}}$ and $h_0 = b_0 + b_1 u_{\mathrm{fp2}}$:

1. **Bit-for-bit $\mathbb{Z}_{12}$-invariant coordinate (`0` instructions):** $\psi(g_0) = \overline{g_0} = a_0 - a_1 u_{\mathrm{fp2}}$, so $a_0$ (and hence its Montgomery image $a_{0,\mathrm{mont}} = a_0 \cdot 2^{256} \bmod p$) is **strictly invariant** under all 12 powers of $\psi$.
2. **Exact $\mathbb{Z}_2$ parity directly on Montgomery limbs:** $\psi^k(a_1) = (-1)^k a_1 \bmod p$. Since $(-a_1)_{\mathrm{mont}} = p - a_{1,\mathrm{mont}}$ for $a_1 \ne 0$, the single comparison `odd = (a1_mont > (p - 1)/2)` partitions nonzero values cleanly into opposite parities with zero Montgomery conversion.
3. **Exact $\mathbb{Z}_6$ scalar action on $h_0$:** Since $\xi^{p+1} = 9^2 + 1 = 82 \in \mathbb{F}_p$, $\psi^2$ fixes $\mathbb{F}_{p^2}$ and multiplies $w^i$ by $\zeta_6^i$ where $\zeta_6 := 82^{(p-1)/6} \in \mathbb{F}_p$ is a primitive 6th root of unity satisfying $\zeta_6^2 - \zeta_6 + 1 \equiv 0 \pmod p$ and $\zeta_6^3 \equiv -1 \pmod p$. Consequently, after removing parity via $h_{0,\mathrm{even}} = h_0$ (if `odd = 0`) or $\mathrm{Re}(\overline{h_0} \cdot \gamma_{11, h_0})$ (if `odd = 1`, where $\psi^{11}(h_0) = \overline{h_0} \cdot \gamma_{11, h_0}$), the six $\psi^{-2m}$-images of $b_{0,\mathrm{mont}}$ are
   $$\{u_0,\; -u_2,\; -u_1,\; -u_0,\; u_2,\; u_1\} \pmod p, \qquad u_1 = u_0 \cdot \zeta_6 \bmod p, \quad u_2 = (u_1 - u_0) \bmod p,$$
   computed with **one** $\mathbb{F}_p$ multiplication (`u1 = MontMul(u0, zeta6_mont)`) and pairwise strictly distinct whenever $b_0 \ne 0$. Letting $m = \arg\min_{0 \le k < 6} \mathrm{cand}[k]$ defines $e(R) = \mathrm{odd} + 2m \in \{0, \dots, 11\}$. On the measure-$\le 2/p$ corner event $a_1 = 0$ or $b_0 = 0$ (expected $< 2^{-125}$ times in the entire run), `extract_z12_phase` returns `-1` and `gt_rho_trail_run` exits via `.Ltrail_phase_fb` returning the AAPCS64 pair `(x0 = 2, x1 = j)` (preserving multiplier index `j` before restoring `x26`), invoking the exact total fallback: if $R^2 = 1$ with $2b \not\equiv 0 \pmod r$, recover $x = -a b^{-1} \bmod r$ immediately; if $R^2 = 1$ with $2b \equiv 0 \pmod r$, restart the trail; otherwise ($R^2 \ne 1$) compute $e(R^2) = (-\arg\min_{0 \le k < 12} \psi^k(R^2)) \bmod 12$ in lexicographic coordinate order (well-defined because every $R^2 \ne 1$ has 12 distinct conjugates), finish $R^2 \cdot M[e(R^2)][j]$ and $(a, b)$ updates, and resume the trail. (If a trail ever reaches $R = 1$ on a `mode(1) == 0` pure-squaring step, probability $< 2^{-126}$, it remains at $1$ until `L_cap` and restarts cleanly.)

---

## 3. Complete Algorithm & Unconditional Structural Theorems

### 3.1 Setup & `FIX-U` Randomized Gate

1. **Randomized Gate (`FIX-U`):** Draw a uniform 64-bit integer $U \in \{0, \dots, 2^{64}-1\}$ from fresh coins (`<= 1,000 Ir <= 1.0` ref unit). If $U \ge K_{\mathrm{GATE}} = 7,194,949,683,715,096,640$, abort immediately and output failure. Otherwise (`p_gate = K_GATE / 2^64`), open a run.
2. **Input Validation & Identity Short-Circuit:** Canonically decode the 12 lowercase 64-hex $\mathbb{F}_p$ coefficients of $z$ (rejecting noncanonical JSON, duplicate keys, values $\ge p$, or $z = 0$), convert to `2-3-2` tower Montgomery form, verify $z^r = 1$ via 254-bit binary exponentiation, and if $z = 1$, immediately emit canonical UTF-8 JSON `{"x": "0000000000000000000000000000000000000000000000000000000000000000"}`.
3. **Fresh Salted Precomputation & DP Table Initialization:** Zero-initialize the entire `2^42`-slot (`2^51`-byte) DP hash table (`2^48` 8-byte `str xzr` stores plus loop control = `2 * 2^48 Ir = 2^34.7123` ref units, explicitly charged in full). Draw a fresh 256-bit `salt` (`salt[0..3]`, folded to a 128-bit ARX key `(s0^s2, s1^s3)`) and $S = 64$ independent uniform nonzero scalar pairs $(c_j, d_j) \in \{0, \dots, r-1\}^2 \setminus \{(0,0)\}$ by bounded 254-bit rejection sampling (at most 1,024 draws per scalar; single-draw acceptance $r / 2^{254} > 0.757$, failure $< 128 \cdot 0.243^{1024} < 2^{-2000}$; resampling $(0,0)$ has prob $1/r^2 < 2^{-507}$). Pre-expand the 3 Shamir simultaneous-exponentiation bases $\{g, z, g \cdot z\}$ (`3 * 1,728 = 5,184` B) so every $g^a z^b$ costs at most `254` Granger–Scott squarings and `192` pre-expanded Karatsuba muls (`3/4 * 254` expected, conservatively charging `192`). Compute $M_j = g^{c_j} z^{d_j}$ ($j = 0, \dots, 63$); if any $M_j = 1$ with $d_j \not\equiv 0 \pmod r$, immediately recover $x = -c_j d_j^{-1} \bmod r$, verify $g^x = z$, and return. Otherwise precompute all $12 \times 64 = 768$ Frobenius conjugates $M[e][j] = \psi^e(M_j)$ in pre-expanded Karatsuba Montgomery format (`1,728` B each) along with scalar pairs $(c[e][j], d[e][j]) = (\lambda^e c_j \bmod r, \lambda^e d_j \bmod r)$ (`64` B each).

### 3.2 Memoryless Cycle-Free $\mathbb{Z}_{12}$ DP Walk

A trail starts from fresh uniform $(a_0, b_0) \in \{0, \dots, r-1\}^2$ with $R = g^{a_0} z^{b_0}$ (if $R = 1$ and $b_0 \not\equiv 0$, solve immediately; if $a_0 = b_0 = 0$, resample) and maintains the exact loop invariant $R = g^a z^b$ together with 128-bit unsigned counters `trail_len` and `total_steps`.

At each iteration inside `gt_rho_trail_run`:
1. **Salted 128-bit ARX/SplitMix Hash of $\mathbb{Z}_{12}$-Invariant `a0_mont`:**
   Fold the four 64-bit Montgomery limbs `w0..w3` of $a_0 = \mathrm{Re}(g_0)$ XORed with `salt[0..3]` (effectively a fresh 128-bit ARX key `(s0^s2, s1^s3)`) via two bijective SplitMix/ARX rounds (`mix_c1 = 0xbf58476d1ce4e5b9`, `mix_c2 = 0x94d049bb133111eb`) producing `(h0, h1)` (`23` instructions). Extract three **strictly disjoint** bit fields:
   - `DP` predicate (`88` bits): `h0 == 0` and `(h1 & 0xffffff) == 0` (density $2^{-88}$, $d = 88$).
   - Branch bit (`1` bit): `mode = (h1 >> 24) & 1` (`0` = pure squaring, `1` = squaring-add; $q = 1/2$).
   - Multiplier index (`6` bits): `j = (h1 >> 25) & 63` ($S = 64$).
2. **DP Check & `L_cap` Check:** If `DP` holds, exit trail loop (return `1`), canonicalize $(\tilde{R}_{\mathrm{DP}}, \tilde{a}, \tilde{b}) = (\psi^{-e(R)}(R), \lambda^{-e(R)} a \bmod r, \lambda^{-e(R)} b \bmod r)$, and probe/insert the full 384-byte canonical key $\tilde{R}_{\mathrm{DP}}$ into the pre-allocated $2^{42}$-slot DP hash table (`512` B/slot, zero false positives). On collision with stored $(\tilde{a}_1, \tilde{b}_1)$, solve $x = (\tilde{a}_1 - \tilde{a}_2)(\tilde{b}_2 - \tilde{b}_1)^{-1} \bmod r$ (if $\tilde{b}_2 \not\equiv \tilde{b}_1 \pmod r$), verify $g^x = z$ on all 12 canonical polynomial coefficients, and output $x$. If `trail_len == trail_limit` (`min(L_cap, T_cap - total_steps)` where `L_cap = 20 * 2^88`), either abort the run (if `total_steps == T_cap`) or restart a fresh trail.
3. **Transition:** Always square $R$ in-place via Granger–Scott cyclotomic squaring $R \leftarrow R^2$ and update $(a, b) \leftarrow (2a \bmod r, 2b \bmod r)$. If `mode == 0` (`50%`), loop immediately. If `mode == 1` (`50%`), compute $e = e(R^2) \in \{0, \dots, 11\}$ via `extract_z12_phase` (handling the $\le 2/p$ `-1` fallback if triggered), multiply $R \leftarrow R^2 \cdot M[e][j]$ via `fp12_mul_kara_pre`, update $(a, b) \leftarrow (a + c[e][j] \bmod r, b + d[e][j] \bmod r)$, and loop.

### 3.3 Unconditional Theorems

**Theorem 1 (Exact $\mathbb{Z}_{12}$ Commutativity & DP Coalescence).** *Let $R_1, R_2 \in G_T \setminus \{1\}$ satisfy $R_2 = \psi^k(R_1)$ for some $k \in \{0, \dots, 11\}$. Then the transition map produces $R_2' = \psi^k(R_1')$, and both trails canonicalize to the identical 384-byte DP key.*

*Proof.* Since $a_{0,\mathrm{mont}}(R_2) = a_{0,\mathrm{mont}}(R_1)$ bit-for-bit, both states compute the exact same `(h0, h1)`, DP status, `mode`, and `j`. On `mode = 0`, $R_2' = R_2^2 = (\psi^k(R_1))^2 = \psi^k(R_1^2) = \psi^k(R_1')$. On `mode = 1`, $S_2 := R_2^2 = \psi^k(S_1)$, and by definition of the unique canonical representative $\tilde{S} = \psi^{-e(S_1)}(S_1) = \psi^{-e(S_2)}(S_2)$, we have $e(S_2) \equiv e(S_1) + k \pmod{12}$. Hence
$$R_2' = S_2 \cdot \psi^{e(S_2)}(M_j) = \psi^k(S_1) \cdot \psi^{e(S_1) + k}(M_j) = \psi^k\!\left(S_1 \cdot \psi^{e(S_1)}(M_j)\right) = \psi^k(R_1').$$
At any DP endpoint, $\psi^{-e(R_2)}(R_2) = \psi^{-e(R_1)}(R_1)$ identically. $\square$

**Theorem 2 (Unconditional Zero Fruitless Cycles up to $2^{243.726}$).** *No fruitless orbit cycle (i.e., a sequence of $k \ge 1$ transitions whose composite exponent map is the identity on $G_T / \mathbb{Z}_{12}$ independent of the starting state) can exist for any length $1 \le k < 2^{243.726}$.*

*Proof.* Over BN254, $r - 1 = 6u(6u^3 + 6u^2 + 3u + 1)$ factors completely into verified primes:
$$r - 1 = 2^{28} \cdot 3^2 \cdot 13 \cdot 29 \cdot 983 \cdot 11003 \cdot 237073 \cdot 405928799 \cdot 1670836401704629 \cdot 13818364434197438864469338081.$$
Testing every prime divisor of $r - 1$ yields the exact multiplicative order $\mathrm{ord}_r(2) \approx 2^{247.311289}$ and
$$\frac{\mathrm{ord}_r(2)}{\gcd(\mathrm{ord}_r(2), 12)} \approx 2^{243.726327} \gg T_{\mathrm{cap}} \approx 2^{127.564}.$$
In our walk, **both** branches (`R^2` and `R^2 * M[e][j]`) multiply the exponent by $2 \bmod r$. Thus after any $k \ge 1$ steps, the exponent is an affine map $x_k \equiv 2^k x_0 + C_k \pmod r$. A fruitless orbit cycle requires $2^k \equiv \lambda^E \pmod r$ for some $E \in \{0, \dots, 11\}$, which implies $2^{12k} \equiv 1 \pmod r$, i.e., $\mathrm{ord}_r(2) / \gcd(\mathrm{ord}_r(2), 12) \mid k$, impossible for all $1 \le k < 2^{243.726}$. Unlike pure-additive $\mathbb{Z}_{12}$ walks (where $\psi^6 = -1$ produces fruitless 2-cycles every $\sim 12 S$ steps), fruitless cycles are mathematically eliminated. $\square$

**Theorem 3 (Unconditional Exact $1/r$ Degeneracy Bound).** *Conditional on any group collision (between two distinct trails or on the same trail) occurring within $T_{\mathrm{cap}} < 2^{243.7}$, the probability that $\tilde{b}_1 \equiv \tilde{b}_2 \pmod r$ is exactly $1/r$.*

*Proof.* Fix the secret $x \in \{0, \dots, r-1\}$ and condition on `salt`, all increment discrete logs $s_j = c_j + x d_j \bmod r$, and all trail starting logs $s_0^{(i)} = a_0^{(i)} + x b_0^{(i)} \bmod r$. Conditional on these values, the entire sequence of visited group elements, orbit phases, DP hits, and the first collision is deterministically fixed, while the scalars $d_0, \dots, d_{63}$ and $b_0^{(1)}, b_0^{(2)}, \dots$ remain mutually independent and uniform on $\mathbb{F}_r$ (since for each choice of $b_0^{(i)}$, a unique $a_0^{(i)} = s_0^{(i)} - x b_0^{(i)} \bmod r$ realizes $s_0^{(i)}$).
- For a collision between two distinct trails $i_1 \ne i_2$ at lengths $t_1, t_2$, the coefficient of the independent uniform variable $b_0^{(i_2)}$ in $\tilde{b}_2 - \tilde{b}_1$ is $2^{t_2} \lambda^{-e_2} \not\equiv 0 \pmod r$.
- For a same-trail self-collision at $0 \le t_1 < t_2 \le L_{\mathrm{cap}}$, the coefficient of $b_0^{(i_1)}$ in $\tilde{b}_2 - \tilde{b}_1$ is $2^{t_1} \lambda^{-e_1}(2^{t_2 - t_1} \lambda^{e_1 - e_2} - 1) \not\equiv 0 \pmod r$ by Theorem 2.
In both cases, $\tilde{b}_2 - \tilde{b}_1$ is a non-trivial affine function of an independent uniform element of $\mathbb{F}_r$, so $\Pr[\tilde{b}_2 \equiv \tilde{b}_1 \bmod r] = 1/r$ identically. $\square$

**Theorem 4 (Exact Signed-9-Limb & Barrett Reduction Bounds in `kernels_gt.s`).** *Every intermediate unreduced accumulator in `gt_sq_gs` and `fp12_mul_kara_pre` stays strictly inside the exact reduction domain of `fp_mont_red_hi1` / `fp_mont_red_signed9` with zero overflow.*

*Proof.* Since $p < 2^{254}$, $2^{256} / p \approx 5.291 > 5.29$, so $2^{256} p > 5.29 p^2$.
- In `gt_sq_gs`, every `fp_mul_unred` input is canonically reduced $< p$, so each product is in $[0, p^2)$ (`im = 2 a_0 a_1 \in [0, 2 p^2)`). Thus in `fp4_sq_red`: $A_1 = (a+b)^2 - a^2 - b^2$ satisfies $A_{1,\mathrm{re}} \in (-2 p^2, p^2)$ and $A_{1,\mathrm{im}} \in (-4 p^2, 2 p^2)$, so its high 256-bit word satisfies $\mathrm{hi} \in (-0.76 p, 0.38 p) \subset (-p, p)$ strictly; adding $p$ iff the 9th limb $x_{16} \ne 0$ (`fp_mont_red_hi1`) places $T \in [0, 2^{256} p)$ unconditionally. Similarly, $A_0 = a^2 + (9+u) b^2$ satisfies $|A_0| < 21 p^2$.
- In `fp12_mul_kara_pre`, each pre-expanded Karatsuba `fp2_mul_unred_pre` produces $v_{\mathrm{re}} = m_0 - m_1 \in (-p^2, p^2)$ and $v_{\mathrm{im}} = m_2 - m_0 - m_1 \in (-2 p^2, p^2)$. Across `fp6_mul_kara_unred`, `out0 = v0 + xi*(v12 - v1 - v2)` has magnitude $< (1 + 10 \cdot 6) p^2 = 61 p^2$, and `V01 - V0 - V1` has magnitude $< 3 \cdot 61 p^2 = 183 p^2$. Biasing `hi` by $+128 p$ in `fp_mont_red_signed9` handles any signed $|T| < 128 \cdot 2^{256} p \approx 677.2 p^2$ (over $3.7\times$ headroom), placing $\mathrm{hi}' \in [0, 256 p) < 2^{262}$.
- With $\mathrm{hi}_{\mathrm{top}} = \lfloor \mathrm{hi}' / 2^{250} \rfloor$ and $\mu_{64} = \lfloor 2^{314} / p \rfloor$, $q = \lfloor \mathrm{hi}_{\mathrm{top}} \mu_{64} / 2^{64} \rfloor$ satisfies $\mathrm{hi}' / p - 1.09 < q \le \mathrm{hi}' / p$, so $0 \le \mathrm{hi}' - q p < 2 p$ for all $\mathrm{hi}' \in [0, 2^{262})$. One conditional subtract of $p$ places $\mathrm{hi}'' \in [0, p)$, i.e. $0 \le T < 2^{256} p$, feeding standard 4-step `fp_mont_red_8` into canonical $[0, p)$. $\square$

---

## 4. Pure Base ARMv8-A Implementation & Live-Emulated `Ir` Counts

`kernels_gt.s` (`46,111` bytes, `1,345` static instructions, SHA-256 `2ca2e17f114b997a797b45494836978c5ab10864d4629d9eccf15e1115d7d9bc`) implements the complete inner trail loop in **pure base ARMv8-A** (`clang -target aarch64-linux-gnu -march=armv8-a -mgeneral-regs-only -Wall -Wextra -Werror -c` passes with `0` errors and `0` warnings; zero SIMD/NEON, zero `FEAT_LSE`, zero `FEAT_LS64`, zero `x18` usage).

`experiment.py` parses `kernels_gt.s` directly, verifies that only base ARMv8-A 64-bit integer mnemonics occur, and live-executes every kernel instruction-by-instruction on real 254-bit BN254 `G_T` elements and corner cases (`0`, `p-1`, `±600 p^2`, `2^64 - 1` 128-bit counter carries, `DP` hit exit `x0=1`, `R=1` phase-fallback exit `(x0=2, x1=j)`, and 20-step $\mathbb{Z}_{12}$ coalescence):

| Kernel / Execution Path | Live-Emulated Dynamic `Ir` | Description |
| --- | ---: | --- |
| `fp_mul_unred` | `64` | `4x64 * 4x64 -> 8x64` unreduced multiplication (zero spills) |
| `fp_mont_red_8` | `87` | `8x64 -> 4x64` canonical BN254 Montgomery REDC |
| `fp_mont_red_signed9` | `123` | Signed 9-limb `+128p` bias + Barrett-1-step + `fp_mont_red_8` |
| `gt_sq_gs` | `4,763` | Granger–Scott cyclotomic squaring (`18` muls, `12` REDCs) |
| `fp12_mul_kara_pre` | `9,687` | Pre-expanded lazy `2-3-2` Karatsuba `F_p12` mul (`54` muls, `12` REDCs) |
| `extract_z12_phase` (even / odd) | `311` / `550` | Exact Montgomery $\mathbb{Z}_{12}$ phase `e(R)` in `{0..11}` |
| `gt_rho_trail_run` prolog/epilog | `52` | Once per trail (`~2^88` steps); 128-bit limit & constants |
| `gt_rho_trail_run` DP-hit exit (`x0=1`) | `48` | Salted ARX hash + 88-bit DP check -> exit code `1` |
| `gt_rho_trail_run` fallback exit (`x0=2, x1=j`) | `4,890` | Returns `(x0=2, x1=j)` when `extract_z12_phase` returns `-1` |
| **In-loop `pure_sq` step (`50%`)** | **`4,850`** | Salted hash + 88b DP + 128b counters + `gt_sq_gs` + `(2a,2b) mod r` + branch |
| **In-loop `add2` even step** | **`14,909`** | `pure_sq` + `extract_z12_phase(even)` + `12x64` index + `fp12_mul_kara_pre` + `(a+c,b+d) mod r` |
| **In-loop `add2` odd step** | **`15,148`** | Same with `extract_z12_phase(odd)` |

To avoid any assumption on the parity distribution of `odd`, we conservatively charge the **worst-case `odd` cost (`15,148 Ir`) on 100% of `add2` steps**, giving an average per-step instruction cost of
$$\mathrm{Ir}_{\mathrm{step}} = 0.5 \times 4,850 + 0.5 \times 15,148 = 9,999.0 \text{ insns} = 0.49995 \text{ ref units/step} \quad (C = 20,000).$$

---

## 5. Complete `C = 20,000` Ledger, Failure Budget & Peak Memory Census

### 5.1 Collision-Time Scaling & `T_cap`

Between two distinct random orbits $[x] \ne [y]$, collisions are blocked only when both orbits select `pure_sq` (probability $q^2 = 1/4$) or when both select `add2` with the exact same multiplier $j$ and relative phase $0 \in \mathbb{Z}_{12}$ (probability $(1-q)^2 / (12 S) = 1/3072$). Thus the first-order collision rate is
$$\rho_{\mathrm{coll}} = 1 - \frac{1}{4} - \frac{1}{3072} = \frac{2303}{3072} \approx 0.749674, \qquad c_{\mathrm{theo}} = \frac{1}{\sqrt{\rho_{\mathrm{coll}}}} \approx 1.154951.$$
We apply an additional conservative `+2%` mixing buffer ($c_{\mathrm{mix}} = 1.02$, $c_{\mathrm{eff}} = 1.178050$). Under the standard Rayleigh collision-time heuristic over $N_{\mathrm{orb}} = (r-1)/12$ orbits, expected steps to DP collision (including single-trail DP overshoot $+2^{88}$) are
$$E[T_{\mathrm{coll}}] = c_{\mathrm{eff}} \sqrt{\frac{\pi N_{\mathrm{orb}}}{2}} + 2^{88} \approx 2^{125.5680}, \qquad T_{\mathrm{cap}} = \left\lceil 5.0 \cdot c_{\mathrm{eff}} \sqrt{N_{\mathrm{orb}}} \right\rceil + L_{\mathrm{cap}} \approx 2^{127.5642} < 2^{128}.$$

### 5.2 Complete Itemized Computation Ledger (`C = 20,000`)

| Stage | Itemized Derivation (Scalar Base ARMv8-A Instructions / `20,000`) | Work (`log2` units) |
| --- | --- | ---: |
| Input decode, `z^r = 1`, `12x64` table & `2^51` B DP zero-init | Decode/tower (`30k Ir`) + `z^r=1` (`382*9.7k`) + PRNG (`100k`) + `64` base `M_j` (Shamir `{g,z,gz}`) + `771` Frobs/pre-expand (`15k` ea) + full `2^51` B DP zero-init (`2*2^48 Ir`) | `34.7123` |
| Main $\mathbb{Z}_{12}$ DP Pollard-rho walk | $E[T_{\mathrm{coll}}] \times 9,999.0 / 20,000$ (`0.49995` u/step) + rare $\le 2/p$ phase fallback | `124.5679` |
| Fresh trail inits (hard cap `2^42` trails vs `E~2^37.57`) | `2^42 * (254*4,850 + 192*9,700 + 2,000 + 52) / 20,000` (Shamir `{g,z,gz}`) | `49.2744` |
| `L_cap = 20*2^88` trail restarts (`<= 2^14` vs `E~2^13.15` at `2^42`) | `2^14 * 20 * 2^88 * 0.49995` | `105.3218` |
| DP canonicalizations & table writes/probes (`<= 2^42`) | `2^42 * (10,000 + 2,000) / 20,000` | `41.2630` |
| Final linear solve `mod r`, `g^x == z` verify & output | XGCD/Fermat (`100k`) + `g^x == z` (`254*4,850 + 127*9,700`) + JSON (`5k`) | `7.0050` |
| **Opened-run expected work (`E_run`)** | Exact sum of all stages above | **`124.567872`** |
| **FIX-U gated expected work (`E[W]`)** | `1.0 + (K_GATE / 2^64) * E_run` | **`123.209562 <= 123.30`** |

### 5.3 Itemized Failure Budget (`lo_run = 9999 / 10000`) & Peak Memory

1. **Rayleigh truncation at $T_{\mathrm{cap}}$ ($5.0\sigma$):** $\exp(-5.0^2 / 2) = 3.727 \times 10^{-6}$.
2. **Either colliding trail truncated at $L_{\mathrm{cap}}$ before reaching a DP:** $2 \exp(-20) = 4.122 \times 10^{-9}$.
3. **Same-trail self-cycle before DP (exact geometric second moment $E[L(L-1)/2] = (2^d)^2$ over hard cap $2^{42}$ trails):** $\le 2^{42} \cdot (2^{88})^2 / N_{\mathrm{orb}} < 2.31 \times 10^{-10}$.
4. **DP table overflow (`> 2^42` slots vs mean $\le 2^{39.57}$ at `T_cap`):** $< 10^{-100}$ by Chernoff bound.
5. **Scalar rejection-sampling exhaustion (1,024 draws at $p > 0.757$):** $< 2^{43} \cdot 0.243^{1024} < 10^{-600}$.
6. **Degenerate collision ($\tilde{b}_1 \equiv \tilde{b}_2 \bmod r$):** exactly $1/r < 2^{-253}$ (Theorem 3).
7. **Fruitless cycles:** exactly $0$ (Theorem 2).
- **Total run failure probability:** $\le 3.732 \times 10^{-6} \ll 10^{-4} = 1 - \mathrm{lo\_run}$, so $\Pr[\text{success}] \ge (K_{\mathrm{GATE}} / 2^{64}) \cdot (9999 / 10000) \ge 39 / 100 = 0.39$.

**Peak Storage (`2^51.000000` bytes):** `2^42` DP hash slots $\times$ `512` B/slot (`384` B canonical tower Montgomery $\tilde{R}_{\mathrm{DP}}$ + `64` B $(\tilde{a}, \tilde{b})$ + `64` B hash/metadata) = `2^51` B, plus `771 * 1,728 + 768 * 64 = 1,381,440` B multiplier/Shamir/scalar tables, plus `65,536` B code/context/stack = `2,251,799,815,132,224` B (`memory_log2_bytes = 51.000000 <= 51.01`).

---

## 6. Disclosed Heuristics, Limitations & Reproducible Verification

- **Material Exploratory Heuristic:** While zero fruitless cycles (Theorem 2), exact $\mathbb{Z}_{12}$ coalescence (Theorem 1), exact $1/r$ degeneracy (Theorem 3), and exact ARMv8-A instruction counts and limb bounds (Theorem 4) are unconditional, the collision-time distribution over $G_T / \mathbb{Z}_{12}$ at production scale $r \approx 2^{253.6}$ relies on the standard Pollard-rho / Teske random-walk heuristic that the salted 128-bit ARX hash of $a_{0,\mathrm{mont}}$ partitions $G_T / \mathbb{Z}_{12}$ pseudorandomly without anomalous mixing slowdown beyond $c_{\mathrm{eff}} = 1.02 \cdot c_{\mathrm{theo}}$, yielding Rayleigh scaling $E[\min(T, T_{\mathrm{cap}})] \le E[T_{\mathrm{coll}}]$ and tail $\le \exp(-5^2/2)$.
- **Empirical Support & Scope Limitations:** `experiment.py` tests this exact walk (using `e(2*val)` matching production `e(R^2)`) across 600 independent trials on toy prime groups with $12 \mid r_t - 1$ (`r_t = 30,013` and `120,157`; single-walk ratios `1.2674 +/- 0.0445` and `1.0745 +/- 0.0424` — pooled `1.1710 +/- 0.0307` vs `c_theo = 1.1550`, `0` degen, `0` fails; multi-trail `d = 2` DP recovery `200/200`, `0` degen, `0` fails, `mean_states_visited = 140.04` vs `148.85` expected), and executes 256 full steps of the actual production 254-bit BN254 `G_T` walk (`121` pure-sq / `135` add2 with `M[e(R^2)][j]`, `58/64` buckets hit, verifying both bit-exact $\mathbb{Z}_{12}$ coalescence and $g^a z^b = R$ at step 256). These toy-group and short-walk experiments provide finite-scale evidence only, not an unconditional production proof at $2^{125}$-step scale.
- **Reproducible Verification:**
  ```sh
  echo '{}' | python3 experiment.py
  clang -target aarch64-linux-gnu -march=armv8-a -mgeneral-regs-only -Wall -Wextra -Werror -c kernels_gt.s -o /dev/null
  ```
