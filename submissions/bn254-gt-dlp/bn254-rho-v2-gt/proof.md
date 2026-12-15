# BN254 $G_T$ DLP (`bn254-rho-v2-gt`): Pure-Additive Teske 64-Offset DP Pollard-Rho with Live-Emulated Base ARMv8-A Lazy `2-3-2` Karatsuba Arithmetic ($\le 2^{125.10}$)

## 1. Executive Summary & Claimed Metrics

We present a complete, concrete, zero-advice classical algorithm for the full protected Ethereum BN254 (`alt_bn128`) target-group discrete logarithm challenge (`bn254-gt-dlp`). Given $z = g^x \in G_T \subset \mathbb{F}_{p^{12}}^\times$ for uniform $x \in \{0, \dots, r-1\}$ (including the identity $z = 1 \iff x = 0$), the algorithm recovers $x$ with exploratory algorithmic success probability at least $0.39$ and expected total classical computation strictly below $2^{125.10}$ target-group-operation equivalents under `classical-group-work-v2` ($C = 20{,}000$ scalar base ARMv8-A instructions per unit).

- **Claimed objective (`time_log2`)**: `12510/100` (`125.10`) $\log_2(\text{target-group-operation equivalents})$.
- **Computed expected total work**: $E[W] = 1 + p_{\mathrm{gate}} \cdot E_{\mathrm{run}} = 2^{124.773611} < 2^{125.10}$ (**$0.326389$ bits / $+25.4\%$ headroom** below the claimed bound).
- **Walk design**: Standard **pure-additive Teske (2001) $S = 64$ $r$-adding distinguished-point Pollard-rho** in the full prime-order group $G_T$ ($u = 1$: no equivalence classes, no Frobenius quotient, no squaring steps). Every step executes $R \leftarrow R \cdot M_j$, $a \leftarrow (a + c_j) \bmod r$, $b \leftarrow (b + d_j) \bmod r$ using a 256-bit salted 128-bit SplitMix/ARX partition on all four Montgomery limbs of $c_{0,0}$.
- **Source of the $1.00$-bit improvement over the $126.10$-bit pure-additive baseline**: Keeping the exact pure-additive $S = 64$, $d = 88$, $\mathrm{lo}_{\mathrm{run}} = 98/100$ architecture and $2^{52}$-byte DP table budget, we replace the analytical $18{,}500$-instruction naive CIOS $\mathbb{F}_{p^{12}}$ multiplication estimate with an explicit, live-emulated, constant-time pure base ARMv8-A (`-march=armv8-a -mgeneral-regs-only`) pre-expanded lazy `2-3-2` Karatsuba inner loop (`kernels_add.s`) verified at exactly **$9{,}777$ instructions per step** ($0.48885$ units/step at $C = 20{,}000$, a $1.892\times$ reduction in per-step instruction count).
- **Supplementary resource bounds (all explicitly charged in $E[W]$)**:
  - **Peak memory**: $4{,}503{,}599{,}627{,}555{,}904\text{ B} = 2^{52.000000}\text{ B} \le 2^{52.01}\text{ B}$ ($2^{43}$ open-addressed DP slots $\times 512\text{ B}$ + $115{,}776\text{ B}$ pre-expanded multipliers + $4{,}096\text{ B}$ scalar table + $65{,}536\text{ B}$ code, stack, processor state, PRNG/retained randomness, and scratch).
  - **Preprocessing**: $2^{35.712288} \le 2^{35.72}$ units (explicitly charging full $2^{52}$-byte DP hash table zero-initialization at $2 \cdot 2^{49} = 2^{50}$ instructions = $2^{35.712288}$ units, plus input validation, PRNG setup, and 64 multiplier pre-expansions).
  - **Non-uniform advice**: $0$ bytes.

---

## 2. Pinned BN254 Target Profile & Representation

All constants match the protected `tracks/bn254-gt-dlp/target-profile.json` exactly (verified bit-for-bit in `experiment.py` including $e(P_0, Q_0) = g$ via pure-stdlib optimal Ate pairing):

- Curve parameter: $u = \texttt{0x44e992b44a6909f1}$, Ate loop count $6u + 2 = \texttt{0x19d797039be763ba8}$.
- Base field prime ($254$ bits, $p < 2^{254}$):
  $$p = 36u^4 + 36u^3 + 24u^2 + 6u + 1 = \texttt{0x30644e72e131a029b85045b68181585d97816a916871ca8d3c208c16d87cfd47}.$$
- Prime subgroup order ($254$ bits, $\log_2 r = 253.596691$):
  $$r = 36u^4 + 36u^3 + 18u^2 + 6u + 1 = \texttt{0x30644e72e131a029b85045b68181585d2833e84879b9709143e1f593f0000001}.$$
- Tower isomorphism: $\mathbb{F}_{p^2} = \mathbb{F}_p[\alpha]/(\alpha^2 + 1)$, $\mathbb{F}_{p^6} = \mathbb{F}_{p^2}[v]/(v^3 - \xi)$ with $\xi = 9 + \alpha$, $\mathbb{F}_{p^{12}} = \mathbb{F}_{p^6}[w]/(w^2 - v)$. A polynomial-basis challenge $z = \sum_{i=0}^{11} c_i w^i$ maps bijectively via $g_k = (c_{2k} + 9 c_{2k+6}) + c_{2k+6}\alpha$, $h_k = (c_{2k+1} + 9 c_{2k+7}) + c_{2k+7}\alpha$ ($k \in \{0,1,2\}$).
- Montgomery domain: Every $\mathbb{F}_p$ coordinate is stored in canonical $4 \times 64$-bit little-endian Montgomery form $\tilde{a} = a \cdot R_{\mathrm{mont}} \bmod p \in [0, p)$ where $R_{\mathrm{mont}} = 2^{256} \bmod p$. Because $p < 2^{254}$, we have $4p < 2^{256}$, giving two spare top bits in every 4-limb residue and enabling signed 9-limb lazy Karatsuba accumulation without carry overflow.

---

## 3. Complete Algorithm Specification

### 3.1 Input Handling, Identity Short-Circuit, and Exact Rational `FIX-U` Gate

1. **Identity check (pre-gate)**: Decode the 12 hex coefficients of $z$ ($\le 2{,}000$ instructions) and test whether $z = 1 \in \mathbb{F}_{p^{12}}$ (i.e., $c_0 = 1$ and $c_1 = \dots = c_{11} = 0$). If $z = 1$, immediately output canonical scalar `0` ($g^0 = 1 = z$, success probability $1$).
2. **Exact rational `FIX-U` randomized gate**: For $z \ne 1$, draw a fresh uniform 64-bit integer $U \in \{0, \dots, 2^{64}-1\}$ ($\le 2{,}000$ instructions) and compare against the exact integer threshold
   $$K_{\mathrm{GATE}} = \left\lceil \frac{39/100}{98/100} \cdot 2^{64} \right\rceil = 7{,}341{,}051{,}213{,}006{,}862{,}378, \qquad p_{\mathrm{gate}} = \frac{K_{\mathrm{GATE}}}{2^{64}} \approx 0.397959183673.$$
   Exact rational verification (asserted in `experiment.py` using `fractions.Fraction`):
   $$\frac{K_{\mathrm{GATE}}}{2^{64}} \cdot \frac{98}{100} \ge \frac{39}{100}, \qquad \frac{K_{\mathrm{GATE}} - 1}{2^{64}} \cdot \frac{98}{100} < \frac{39}{100}.$$
   If $U \ge K_{\mathrm{GATE}}$, abort immediately. The total closed-gate cost is $\le 4{,}000$ instructions ($0.20$ units), conservatively charged as $1.0$ full unit ($20{,}000$ instructions) unconditionally on $100\%$ of calls in $E[W] = 1 + p_{\mathrm{gate}} \cdot E_{\mathrm{run}}$.

### 3.2 Opened-Run Initialization ($U < K_{\mathrm{GATE}}$)

3. **Full validation & tower conversion**: Convert $z$ to canonical tower Montgomery coordinates ($10{,}000$ instructions) and verify $z^r = 1$ via binary square-and-multiply (conservatively charged at $(254 + 128) \times 12{,}000$ instructions, using only the live-emulated `9,687`-Ir `fp12_mul_kara_pre` plus $\le 2{,}313$ Ir on-the-fly operand pre-expansion so no un-emulated squaring kernel is assumed).
4. **Fresh per-instance coins**: Seed a 256-bit PRNG ($100{,}000$ instructions) and draw:
   - A fresh 256-bit walk salt $\mathrm{salt}[0..3] \in \{0,\dots,2^{64}-1\}^4$ and a distinct domain-separated 256-bit DP-table hash salt $\mathrm{salt}_{\mathrm{dp}}[0..3]$,
   - $S = 64$ independent exponent pairs $(c_j, d_j) \xleftarrow{\$} \mathbb{Z}_r^2$ ($j \in \{0,\dots,63\}$).
5. **Pre-expanded Teske multiplier table**: Compute $M_j = g^{c_j} z^{d_j} \in G_T$ via 2-bit Shamir's trick using pre-expanded bases $\{g, z, g \cdot z\}$ ($(254 + 192) \times 12{,}000$ instructions per $M_j$).
   - If any $M_j = 1$ with $d_j \not\equiv 0 \pmod r$, immediately recover $x \equiv -c_j d_j^{-1} \pmod r$, verify $g^x = z$, and output $x$.
   - If $M_j = 1$ with $d_j = 0$, resample $(c_j, d_j)$ until $M_j \ne 1$.
   - **Exact 1-step fixed-point absence**: Since $M_j \in G_T \setminus \{1\}$ for every $j \in \{0,\dots,63\}$, no 1-step fixed point $R \cdot M_j = R$ exists for any state $R$. (Multi-step cycles $k \ge 2$ where $\sum_{t=0}^{k-1} (c_{j_t}, d_{j_t}) \equiv (0,0) \pmod r$ are NOT claimed impossible; any non-DP cycle is cleanly terminated by the per-trail cap $L_{\mathrm{cap}}$.)
   - Pre-expand each $M_j$ into $54$ Montgomery $\mathbb{F}_p$ values ($54 \times 32\text{ B} = 1{,}728\text{ B}$ per entry, $64 \times 1{,}728 = 110{,}592\text{ B}$ total, plus $3 \times 1{,}728 = 5{,}184\text{ B}$ for $\{g, z, g\cdot z\}$) storing $(B_0, B_1, B_0 + B_1)$ with each $\mathbb{F}_{p^6}$ component pre-expanded into the 6 Karatsuba $\mathbb{F}_{p^2}$ pairs $(b_0, b_1, b_2, b_0+b_1, b_0+b_2, b_1+b_2)$ and each $\mathbb{F}_{p^2}$ pair stored as $(u_0, u_1, u_0+u_1)$.
6. **DP hash table zero-initialization**: Allocate an open-addressed linear-probing table of $2^{43}$ slots $\times 512\text{ B} = 2^{52}\text{ B}$ ($4\text{ PiB}$). Each 512-byte slot stores full canonical $R$ ($384\text{ B}$), $a \bmod r$ ($32\text{ B}$), $b \bmod r$ ($32\text{ B}$), and 64 bytes of occupancy/hash-tag metadata. Zero-initialize all $2^{49}$ 8-byte words explicitly before walking (charged in full at $2 \cdot 2^{49} = 2^{50}$ instructions $= 2^{35.712288}$ units).

### 3.3 Pure-Additive DP Walk, Caps, and Collision Resolution

7. **Partition & distinguished-point predicate**: Given current state $R \in G_T$, read all four 64-bit Montgomery limbs $w_0, w_1, w_2, w_3$ of the $\mathbb{F}_p$ coordinate $c_{0,0} = \frac{1}{12}\mathrm{Tr}_{\mathbb{F}_{p^{12}}/\mathbb{F}_p}(R)$ and apply the bijective 256-bit-salted 128-bit SplitMix/ARX mixer (`gt_add_trail_run`):
   $$x = (w_0 \oplus s_0) \oplus (w_2 \oplus s_2), \qquad y = (w_1 \oplus s_1) \oplus (w_3 \oplus s_3),$$
   $$x \leftarrow (x \oplus (x \gg 30)) \cdot C_1 \bmod 2^{64}, \qquad y \leftarrow (y \oplus (y \gg 30)) \cdot C_2 \bmod 2^{64},$$
   $$x \leftarrow x \oplus y, \qquad y \leftarrow y \oplus (x \gg 27),$$
   $$x \leftarrow (x \oplus (x \gg 27)) \cdot C_2 \bmod 2^{64}, \qquad y \leftarrow (y \oplus (y \gg 31)) \cdot C_1 \bmod 2^{64},$$
   $$h_0 = x \oplus (x \gg 31), \qquad h_1 = y \oplus (y \gg 31),$$
   with odd constants $C_1 = \texttt{0xbf58476d1ce4e5b9}$, $C_2 = \texttt{0x94d049bb133111eb}$.
   - **88-bit DP predicate**: $\mathrm{isDP}(R) \iff (h_0 = 0) \land ((h_1 \bmod 2^{24}) = 0)$, density $2^{-88}$.
   - **Disjoint 6-bit offset index**: $j(R) = \lfloor h_1 / 2^{24} \rfloor \bmod 64 \in \{0,\dots,63\}$ (strictly disjoint bits from the 88-bit DP predicate).
8. **Step & trail caps**:
   - Per-trail cap: $L_{\mathrm{cap}} = 20 \cdot 2^{88} \approx 2^{92.321928} < 2^{128}$, tracked in the 128-bit register-backed counter `trail_len` inside `gt_add_trail_run`.
   - Global step cap: $T_{\mathrm{cap}} = \lceil 5.0 \sqrt{r} \rceil + L_{\mathrm{cap}} \approx 2^{129.120274} < 2^{192}$, tracked in a 192-bit (3-limb) counter `total_steps` by the outer trail manager. Before each trail, the outer manager samples fresh $(a_0, b_0) \xleftarrow{\$} \mathbb{Z}_r^2$, initializes $R_0 = g^{a_0} z^{b_0}$ via Shamir's trick, sets `trail_len = 0`, and invokes `gt_add_trail_run(state, ctx, lim_lo, lim_hi)` with $\mathrm{lim} = \min(L_{\mathrm{cap}}, T_{\mathrm{cap}} - \mathrm{total\_steps}) \le L_{\mathrm{cap}} < 2^{93} \ll 2^{128}$.
   - Upon return, the outer manager adds `trail_len` to 192-bit `total_steps`. If `ret == 1` (DP hit), the outer host computes an independent 128-bit SplitMix/ARX table-lookup digest $(h^{\mathrm{dp}}_0, h^{\mathrm{dp}}_1)$ from the four Montgomery limbs of $c_{0,1}$ (or $c_{0,0}$ keyed with the domain-separated 256-bit $\mathrm{salt}_{\mathrm{dp}}$; $\approx 25$ instructions, well within the `12,000 Ir/trail` `w_dp_io` budget) and indexes the $2^{43}$-slot open-addressed DP table by `slot = h_dp0 & ((1 << 43) - 1)` (full 43 independent bits, unaffected by the 88 zero DP bits of $(h_0, h_1)$), linear-probing and comparing all 384 bytes of $R$. On collision with stored $(R, a', b')$:
     - If $b \not\equiv b' \pmod r$, compute $x = (a' - a)(b - b')^{-1} \bmod r$ via extended Euclidean algorithm ($100{,}000$ instructions), verify $g^x = z$ in $G_T$ ($(254 + 127) \times 12{,}000$ instructions), and output canonical 64 lowercase hex characters (`{"x": "<64 lowercase hex>"}`, $5{,}000$ instructions).
     - If $b \equiv b' \pmod r$ (degenerate collision, probability $1/r$ for independent trails) or the hard insert cap $2^{42}$ ($50\%$ load factor) or global cap `total_steps >= T_cap` is reached, abort (counted inside the $2\%$ failure allowance $1 - \mathrm{lo}_{\mathrm{run}}$).
   - If `ret == 0` (`trail_len == L_cap` without hitting a DP), discard the trail and start a new random trail (hard cap $2^{15}$ restarts; exceeding this cap aborts inside $1 - \mathrm{lo}_{\mathrm{run}}$).

---

## 4. Pure Base ARMv8-A Arithmetic & Live Emulation (`kernels_add.s`)

The companion assembly artifact `kernels_add.s` (`27,350` bytes, `815` static instructions, SHA-256 `45a15275220788e7120495cfe0cca2327be287b34a4c043f6969abaa8b7d4500`) uses strictly **base ARMv8-A scalar general-purpose instructions** (`-march=armv8-a -mgeneral-regs-only`), with zero SIMD/NEON, zero `FEAT_LSE`/`FEAT_LS64`, and zero `x18` usage. It assembles cleanly with zero warnings under `clang -target aarch64-linux-gnu -march=armv8-a -mgeneral-regs-only -Wall -Wextra -Werror -c`.

Because the shared verifier runs `experiment.py` in isolation inside its Docker sandbox, `experiment.py` embeds a `zlib+base64` copy of `kernels_add.s` pinned to `EMBEDDED_ASM_SHA256` and asserts bit-for-bit equality against sibling `kernels_add.s` whenever present. `experiment.py` parses and live-emulates every instruction on a strict pure-Python AArch64 scalar CPU emulator (rejecting any non-base mnemonic or `x18` access) and measures exact dynamic instruction counts (`Ir`):

| Kernel / Path | Description | Exact Measured `Ir` | Verification in `experiment.py` |
|---|---|---:|---|
| `fp_mul_unred` | $4 \times 64 \times 4 \times 64 \to 8 \times 64$ unreduced product | `64` | Bit-exact on edge cases + 8 random pairs |
| `fp_mont_red_8` | Canonical 8-limb $\to$ 4-limb BN254 Montgomery REDC | `87` | Bit-exact against $(a b R_{\mathrm{mont}}^{-1}) \bmod p$ |
| `fp_mont_red_signed9` | 9-limb signed lazy accumulator ($\lvert\text{hi}\rvert < 128 p$) $\to [0, p)$ | `123` | Bit-exact across $[-600 p^2, +600 p^2]$ ($5\times$ Karatsuba bound) |
| `fp12_mul_kara_pre` | Pre-expanded lazy `2-3-2` Karatsuba $\mathbb{F}_{p^{12}}$ mul (`54` $\mathbb{F}_p$ muls + `12` REDCs) | `9,687` | Bit-exact on 6 random BN254 $G_T$ pairs |
| `fr_add_mod` | Branchless 4-limb addition modulo $r$ | `21` | Verified inside 20-step trail loop |
| `gt_add_trail_run` prologue/epilogue | Callee-saved register setup + cap/DP exit | `52` / `47` | Return `0` (cap), `1` (88b DP), `sp` restored |
| **`gt_add_trail_run` per step** | **Mixer (`23`) + DP (`3`) + 128b `trail_len` (`7`) + `M_j` mul (`9,692`) + `a,b` mod $r$ (`51`) + `b` (`1`)** | **`9,777`** | **Constant-time: `195,592 == 52 + 20 * 9,777`; bit-exact `g^a z^b == R`** |

### Lazy Karatsuba Accumulator Bound Proof
In `fp2_mul_unred_pre`, both $s_a = (a_0 + a_1) \bmod p$ and $s_b = (b_0 + b_1) \bmod p$ are reduced into $[0, p)$ before multiplying; because $s_a s_b - (a_0 b_0 + a_1 b_1) \equiv a_0 b_1 + a_1 b_0 \pmod p$ (the omitted $\pm p$-multiples vanish identically under final Montgomery reduction $\bmod\, p$), no carry-correction is needed and checking all four wrap cases $(k_a, k_b) \in \{0,1\}^2$ directly yields $\lvert c_0 \rvert, \lvert c_1 \rvert < p^2$. Across `fp6_mul_kara_unred`, combining the 6 unreduced $\mathbb{F}_{p^2}$ products with $\xi = 9 + \alpha$ (`acc9_mul_xi`: $9x - y$ and $x + 9y$) gives component magnitudes $< 31 p^2$, and the final outer $\mathbb{F}_{p^{12}}$ combination (`acc9_sub2_red_signed9` / `acc9_add_red` with $\xi$) produces 9-limb signed accumulators bounded strictly by $< 93 p^2 < 120 p^2 < 30 p \cdot 2^{256} < 128 p \cdot 2^{256}$ (since $p < 2^{254}$). Adding the constant bias $128 p \cdot 2^{256}$ makes the upper 5 limbs non-negative and $< 256 p$; Barrett quotient estimation using $\mu_{64} = \lfloor 2^{314}/p \rfloor$ reduces the upper 4 limbs into $[0, p)$ with at most one conditional subtraction, followed by `fp_mont_red_8` yielding canonical $[0, p)$.

---

## 5. Complete Cost Ledger ($C = 20{,}000$), Success Analysis & Disclosed Heuristics

### 5.1 Disclosed Heuristic Premises, Support, and Limitations
Consistent with `rules.md`, we explicitly disclose every non-unconditional premise:
1. **Teske (2001) pure-additive $S = 64$ $r$-adding collision scaling**: Under the standard Pollard-rho random-walk / Teske heuristic, the pure-additive $S = 64$ walk on $G_T$ has expected steps to first collision $c_{\mathrm{Teske}} \sqrt{\pi r / 2}$ with $c_{\mathrm{Teske}} = (1 - 1/64)^{-1/2} = 1.007905$, Rayleigh tail $\Pr[T > \alpha c_{\mathrm{Teske}} \sqrt{r}] \approx \exp(-\alpha^2/2)$, and geometric DP trail lengths $L \sim \mathrm{Geom}(2^{-88})$ with overshoot $\mathbb{E}[L] = 2^{88}$.
2. **Scope of empirical evidence**: Small-scale experiments cannot prove production $2^{126}$-step asymptotics; they verify the implementation, algebraic invariants, and mixer behavior at their measured scope:
   - **Production 254-bit BN254 $G_T$ walk (`2,048` steps)** using the exact `kernels_add.s` mixer on $c_{0,0}$ Montgomery limbs: bit-exact $g^a z^b = R$, all `64/64` buckets visited ($\chi^2_{63} = 74.12$), `119` $d=4$ DP hits (expected `128`), lag-1 bucket match rate `0.01514` (expected `0.01563`).
   - **Toy 254-bit prime-field subgroups** ($p_t$ of exact 254-bit length near BN254 $p$, prime orders $r_1 = 15{,}101$ and $r_2 = 60{,}013$, feeding 4-limb Montgomery coordinates into the **exact same `mix_128`** function): single-walk empirical ratios `1.0082 ± 0.0394` ($r_1$) and `1.0044 ± 0.0373` ($r_2$) match $c_{\mathrm{Teske}} = 1.007905$ (`200/200` recovery, `0` degenerate, `0` fails on both); multi-trail DP recovery on $r_2 = 60{,}013$ ($d = 2, L_{\mathrm{cap}} = 80, T_{\mathrm{cap}} = 1305$) achieves `200/200` recovery (`0` degenerate, `0` fails, `2` restarts, `mean_states_visited = 319.38` vs theoretical `313.46`).
3. **Robustness margin**: Rather than relying on tight mixing assumptions, the claimed bound `125.10` preserves **$0.326389$ bits ($+25.4\%$)** of headroom above the Teske $S=64$ expectation, and $\mathrm{lo}_{\mathrm{run}} = 98/100$ reserves a $2\%$ failure allowance (over $4{,}300\times$ larger than the modeled tail).

### 5.2 Complete Instruction & Unit Ledger ($C = 20{,}000$ Ir/unit)

| Cost Component | Formula / Justification | Expected Units | $\log_2(\text{units})$ |
|---|---|---:|---:|
| Precomputation & DP table zero-init (`w_precomp`) | Decode+validate `z^r=1` (`230.70 u`) + PRNG (`5 u`) + `64` $M_j$ (`17,126.40 u`) + `67` pre-exp (`50.25 u`) + full $2^{52}\text{ B}$ zero-init (`2^50 / 20000 u`) | $5.6295 \times 10^{10}$ | `35.7123` |
| Main pure-additive walk (`w_walk`) | $(c_{\mathrm{Teske}}\sqrt{\pi r / 2} + 2^{88}) \times (9{,}777 / 20{,}000)$ | $9.1361 \times 10^{37}$ | `126.1029` |
| Trail initializations (`w_trail_inits`) | Hard cap $2^{43}$ trails ($14.57\times E[\text{trails}]$) $\times ((446 \times 12{,}000 + 2{,}052) / 20{,}000)$ | $2.3547 \times 10^{15}$ | `51.0645` |
| $L_{\mathrm{cap}}$ trail restarts (`w_restarts`) | Hard cap $2^{15}$ restarts ($26.3\times E[\text{restarts}]$) $\times 20 \cdot 2^{88} \times (9{,}777 / 20{,}000)$ | $9.9151 \times 10^{31}$ | `106.2894` |
| DP lookup/write I/O & host counter (`w_dp_io`) | Hard cap $2^{43}$ trails $\times (12{,}000 / 20{,}000)$ | $5.2777 \times 10^{12}$ | `42.2630` |
| Final solve & verification (`w_final`) | EEA (`100k Ir`) + $g^x = z$ verify (`381 * 12,000 Ir`) + JSON (`5k Ir`) | $233.85$ | `7.8694` |
| **Total opened-run work $E_{\mathrm{run}}$** | Sum of all six rows above | **$9.1361 \times 10^{37}$** | **`126.102919`** |
| **Total expected work $E[W]$** | $1 + (K_{\mathrm{GATE}}/2^{64}) \cdot E_{\mathrm{run}}$ | **$3.6358 \times 10^{37}$** | **`124.773611`** |
| **Claimed score bound** | **`12510/100` (`125.10`)** | **$4.5588 \times 10^{37}$** | **`125.100000`** |

### 5.3 Slowdown Sensitivity & Failure-Budget Verification

| Slowdown Assumption $c$ | $\log_2 E[W]$ | Headroom vs `125.10` | Rayleigh Tail at $T_{\mathrm{cap}} \approx 5\sqrt{r}$ |
|---|---:|---:|---:|
| $c_{\mathrm{Teske}} = 1.007905$ (Teske $S = 64$) | `124.773611` | **`+0.326389` bits** | `4.530e-06` |
| $c = 1.05$ ($+5\%$ slowdown) | `124.832641` | **`+0.267359` bits** | `1.191e-05` |
| $c = 1.20$ ($+20\%$ slowdown) | `125.025286` | **`+0.074714` bits** | `1.699e-04` |
| $c = 1.25$ ($+25\%$ slowdown) | `125.084179` | **`+0.015821` bits** | `3.355e-04` |

Other failure probabilities inside an opened run:
- Either colliding trail exceeding $L_{\mathrm{cap}} = 20 \cdot 2^{88}$ (Erlang-2 sum of start-to-collision + collision-to-DP segments, union bound over both colliding trails): $\le 2 (1 + 20) e^{-20} = 42 e^{-20} = 8.657 \times 10^{-8}$.
- Self-cycle before DP across $\le 2^{43}$ trails (using exact geometric second moment $\mathbb{E}[L(L-1)/2] = (2^{88})^2$): $\le 2^{43} \cdot 2^{176} / r = 3.849 \times 10^{-11}$.
- Degenerate collision ($b \equiv b' \pmod r$): $1/r = 4.569 \times 10^{-77}$.
- DP table exceeding $50\%$ fill ($2^{42}$ inserts before $T_{\mathrm{cap}} \approx 2^{129.12}$, where expected inserts are $2^{41.12}$): Chernoff bound $< 2^{-1000}$.
- Exceeding hard $2^{15}$ $L_{\mathrm{cap}}$-restart cap ($\Pr[\mathrm{Bin}(2^{42}, e^{-20}) > 2^{15}]$, where mean $\approx 9{,}065 \approx 2^{13.15}$, vs $4{,}927 \approx 2^{12.27}$ at $T_{\mathrm{cap}}$): Chernoff bound $< 2^{-1000}$.
- **Total modeled failure probability**: $\le 4.617 \times 10^{-6} \ll 0.02 = 1 - \mathrm{lo}_{\mathrm{run}}$ (`4,332x` safety margin; and still $< 3.4 \times 10^{-4} \ll 0.02$ even at $c = 1.25$). Thus overall algorithmic success probability satisfies
  $$\Pr[\text{success}] = \frac{1}{r} + \left(1 - \frac{1}{r}\right) \frac{K_{\mathrm{GATE}}}{2^{64}} \cdot \mathrm{lo}_{\mathrm{run}} > \frac{39}{100}.$$

---

## 6. Reproducibility

Run the pure-stdlib self-contained verifier (`experiment.py`, ~4-5 seconds):
```bash
echo '{}' | python3 experiment.py
```
And verify base ARMv8-A assembly cleanliness independently:
```bash
clang -target aarch64-linux-gnu -march=armv8-a -mgeneral-regs-only -Wall -Wextra -Werror -c kernels_add.s -o /tmp/kernels_add.o
```
