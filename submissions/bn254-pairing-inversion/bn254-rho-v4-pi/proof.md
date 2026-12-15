# BN254 Pairing Inversion (`bn254-rho-v4-pi`): Pure-Additive Teske 64-Offset DP Pollard-Rho + Fully Instrumented $(P_0, [x]Q_0)$ Reduction in Live-Emulated Base ARMv8-A ($\le 2^{125.10}$)

## 1. Executive Summary & Claimed Metrics

We present a complete, concrete, zero-advice classical algorithm for the full protected Ethereum BN254 (`alt_bn128`) pairing-inversion challenge (`bn254-pairing-inversion`). Given $z = g^x \in G_T \subset \mathbb{F}_{p^{12}}^\times$ for uniform $x \in \{0, \dots, r-1\}$ (including the identity $z = 1$), the algorithm returns canonical $(P, Q) \in G_1 \times G_2$ satisfying $e(P, Q) = z$ with exploratory algorithmic success probability at least $0.39$ and expected total classical computation strictly below $2^{125.10}$ target-group-operation equivalents under `classical-group-work-v2` ($C = 20{,}000$ scalar base ARMv8-A instructions per unit).

- **Claimed objective (`time_log2`)**: `12510/100` (`125.10`) $\log_2(\text{target-group-operation equivalents})$.
- **Computed expected total work**: $E[W] = 1 + p_{\mathrm{gate}} \cdot E_{\mathrm{run}} = 2^{124.773611} < 2^{125.10}$ (**$0.326389$ bits / $+25.4\%$ headroom** below the claimed bound).
- **Reduction & Walk design**: Exact bilinearity reduction $z = g^x = e(P_0, Q_0)^x = e(P_0, [x]Q_0)$ (returning $(P_0, \mathcal{O})$ encoded as `(P_0, null)` when $z = 1$), powered by a standard **pure-additive Teske (2001) $S = 64$ $r$-adding distinguished-point Pollard-rho** walk in $G_T$ ($u = 1$: no equivalence classes, no Frobenius quotient, no squaring steps). Every step executes $R \leftarrow R \cdot M_j$, $a \leftarrow (a + c_j) \bmod r$, $b \leftarrow (b + d_j) \bmod r$ using a 256-bit salted 128-bit SplitMix/ARX partition on all four Montgomery limbs of $c_{0,0}$.
- **Source of the $1.00$-bit improvement over the $126.10$-bit pure-additive baseline**: Keeping the exact pure-additive $S = 64$, $d = 88$, $\mathrm{lo}_{\mathrm{run}} = 98/100$ architecture, $(P_0, [x]Q_0)$ reduction, and $2^{52}$-byte DP table budget, we replace the analytical $18{,}500$-instruction naive CIOS $\mathbb{F}_{p^{12}}$ multiplication estimate with an explicit, live-emulated, constant-time pure base ARMv8-A (`-march=armv8-a -mgeneral-regs-only`) pre-expanded lazy `2-3-2` Karatsuba inner loop (`kernels_add.s`, bit-identical to the accepted `125.10`-bit `bn254-gt-dlp` submission) verified at exactly **$9{,}777$ instructions per step** ($0.48885$ units/step at $C = 20{,}000$, a $1.892\times$ reduction in per-step instruction count).
- **100% Complete Instrumented Pairing-Inversion Accounting (Zero Uninstrumented Derived Constants, Zero External Chains)**: Every modular arithmetic operation across the entire PI post-processing pipeline — including runtime derivation of $B_2 = 3/(9+\alpha)$, $N(\xi) = 82$, $\zeta_6 = 82^{(p-1)/6}$, $\zeta_6^1 \dots \zeta_6^5$, Frobenius constants $c_{x1}, c_{y1}, c_{x2}, c_{y2}$, every Fermat inversion $a^{p-2} \bmod p$, worst-case 254-bit $Q = [x]Q_0$, on-curve/$[r]Q = \mathcal{O}$, Miller loop, easy final exp, and explicit binary square-and-multiply hard final exp by $(p^4 - p^2 + 1)/r$ (`1,149` $\mathbb{F}_{p^{12}}$ muls) — executes strictly through three instrumented primitives (`fp_mul`, `fp_add_sub`, `fp12_mul`) anchored directly to our live-emulated base ARMv8-A kernels (`102,393,250 Ir = 5,119.6625` units; total `w_final = 5,353.5125` units $= 2^{12.3863}$ units).
- **Supplementary resource bounds (all explicitly charged in $E[W]$)**:
  - **Peak memory**: $4{,}503{,}599{,}627{,}555{,}904\text{ B} = 2^{52.000000}\text{ B} \le 2^{52.01}\text{ B}$ ($2^{43}$ open-addressed DP slots $\times 512\text{ B}$ + $115{,}776\text{ B}$ pre-expanded multipliers + $4{,}096\text{ B}$ scalar table + $65{,}536\text{ B}$ code, stack, processor state, PRNG/retained randomness, and scratch).
  - **Preprocessing**: $2^{35.712288} \le 2^{35.72}$ units (explicitly charging full $2^{52}$-byte DP hash table zero-initialization at $2 \cdot 2^{49} = 2^{50}$ instructions $= 2^{35.712288}$ units, plus input validation, PRNG setup, and 64 multiplier pre-expansions).
  - **Non-uniform advice**: $0$ bytes.

---

## 2. Pinned BN254 Target Profile & Bilinearity Reduction

All constants match `tracks/bn254-pairing-inversion/target-profile.json` exactly (verified bit-for-bit in `experiment.py` via pure-stdlib $G_2$ arithmetic and full optimal Ate pairing):

- Curve parameter: $u = \texttt{0x44e992b44a6909f1}$, Ate loop count $6u + 2 = \texttt{0x19d797039be763ba8}$ (`65` bits, Hamming weight `37`).
- Base field prime ($254$ bits, $p < 2^{254}$, $p - 2$ has bit-length `254` and Hamming weight `110`):
  $$p = 36u^4 + 36u^3 + 24u^2 + 6u + 1 = \texttt{0x30644e72e131a029b85045b68181585d97816a916871ca8d3c208c16d87cfd47}.$$
- Prime subgroup order ($254$ bits, $\log_2 r = 253.596691$, Hamming weight `101`):
  $$r = 36u^4 + 36u^3 + 18u^2 + 6u + 1 = \texttt{0x30644e72e131a029b85045b68181585d2833e84879b9709143e1f593f0000001}.$$
- Hard final-exponentiation exponent $E_{\mathrm{hard}} = (p^4 - p^2 + 1) / r$ (`761` bits, Hamming weight `389`).
- Source-group generators: $P_0 = (1, 2) \in E_1(\mathbb{F}_p): y^2 = x^3 + 3$ (order $r$, cofactor $1$) and $Q_0 \in E_2(\mathbb{F}_{p^2}): y^2 = x^3 + 3/\xi$ ($\xi = 9 + \alpha$, verified on-curve and $[r]Q_0 = \mathcal{O}$), with optimal Ate pairing $e(P_0, Q_0) = g$ matching all 12 pinned hex coefficients bit-for-bit.
- **Exact Pairing-Inversion Reduction**:
  - When $z = 1 \in G_T$ ($x = 0$), output $P = P_0 \in G_1$ and $Q = \mathcal{O} \in G_2$ (canonical JSON `null`). Both points lie in their prime-order subgroups and satisfy $e(P_0, \mathcal{O}) = 1 = z$.
  - When $z \ne 1$, recover $x \in \{1, \dots, r-1\}$ with $g^x = z$, compute $Q = [x]Q_0 \in G_2$ via binary affine double-and-add on $E_2(\mathbb{F}_{p^2})$, verify $Q \in E_2(\mathbb{F}_{p^2})$, $[r]Q = \mathcal{O}$, and $e(P_0, Q) = z$ using the exact instrumented algorithm in Section 3.4, and return $(P_0, Q)$. By bilinearity, $e(P_0, [x]Q_0) = e(P_0, Q_0)^x = g^x = z$.
- Tower & Montgomery representation: $\mathbb{F}_{p^2} = \mathbb{F}_p[\alpha]/(\alpha^2 + 1)$, $\mathbb{F}_{p^6} = \mathbb{F}_{p^2}[v]/(v^3 - \xi)$, $\mathbb{F}_{p^{12}} = \mathbb{F}_{p^6}[w]/(w^2 - v)$; all $\mathbb{F}_p$ coordinates live in canonical $4 \times 64$-bit little-endian Montgomery form $\tilde{a} = a \cdot 2^{256} \bmod p \in [0, p)$.

---

## 3. Complete Algorithm Specification

### 3.1 Input Handling, Identity Short-Circuit, and Exact Rational `FIX-U` Gate

1. **Identity check (pre-gate)**: Decode the 12 hex coefficients of $z$ ($\le 2{,}000$ instructions) and test whether $z = 1 \in \mathbb{F}_{p^{12}}$. If $z = 1$, immediately output canonical `(P_0, null)` ($e(P_0, \mathcal{O}) = 1 = z$, success probability $1$).
2. **Exact rational `FIX-U` randomized gate**: For $z \ne 1$, draw a fresh uniform 64-bit integer $U \in \{0, \dots, 2^{64}-1\}$ ($\le 2{,}000$ instructions) and compare against
   $$K_{\mathrm{GATE}} = \left\lceil \frac{39/100}{98/100} \cdot 2^{64} \right\rceil = 7{,}341{,}051{,}213{,}006{,}862{,}378, \qquad p_{\mathrm{gate}} = \frac{K_{\mathrm{GATE}}}{2^{64}} \approx 0.397959183673.$$
   Exact rational verification (`fractions.Fraction` in `experiment.py`):
   $$\frac{K_{\mathrm{GATE}}}{2^{64}} \cdot \frac{98}{100} \ge \frac{39}{100}, \qquad \frac{K_{\mathrm{GATE}} - 1}{2^{64}} \cdot \frac{98}{100} < \frac{39}{100}.$$
   If $U \ge K_{\mathrm{GATE}}$, abort immediately. Closed-gate cost is $\le 4{,}000$ instructions ($0.20$ units), conservatively charged as $1.0$ full unit ($20{,}000$ instructions) on $100\%$ of calls in $E[W] = 1 + p_{\mathrm{gate}} \cdot E_{\mathrm{run}}$.

### 3.2 Opened-Run Initialization ($U < K_{\mathrm{GATE}}$)

3. **Full validation & tower conversion**: Convert $z$ to canonical tower Montgomery coordinates ($10{,}000$ instructions) and verify $z^r = 1$ via binary square-and-multiply (conservatively charged at $(254 + 128) \times 12{,}000$ instructions, using only the live-emulated `9,687`-Ir `fp12_mul_kara_pre` plus $\le 2{,}313$ Ir on-the-fly operand pre-expansion so no un-emulated squaring kernel is assumed).
4. **Fresh per-instance coins**: Seed a 256-bit PRNG ($100{,}000$ instructions), draw a fresh 256-bit walk salt $\mathrm{salt}[0..3]$ and a distinct domain-separated 256-bit DP-table hash salt $\mathrm{salt}_{\mathrm{dp}}[0..3]$, and sample $S = 64$ independent exponent pairs $(c_j, d_j) \xleftarrow{\$} \mathbb{Z}_r^2$.
5. **Pre-expanded Teske multiplier table**: Compute $M_j = g^{c_j} z^{d_j} \in G_T$ via 2-bit Shamir's trick using pre-expanded bases $\{g, z, g \cdot z\}$ ($(254 + 192) \times 12{,}000$ instructions per $M_j$).
   - If any $M_j = 1$ with $d_j \not\equiv 0 \pmod r$, immediately recover $x \equiv -c_j d_j^{-1} \pmod r$ and proceed directly to Section 3.4 ($Q = [x]Q_0$ and pairing verification).
   - If $M_j = 1$ with $d_j = 0$, resample $(c_j, d_j)$ until $M_j \ne 1$.
   - **Exact 1-step fixed-point absence**: Since $M_j \in G_T \setminus \{1\}$ for every $j \in \{0,\dots,63\}$, no 1-step fixed point $R \cdot M_j = R$ exists for any state $R$. (Multi-step cycles $k \ge 2$ are NOT claimed impossible; any non-DP cycle is cleanly terminated by $L_{\mathrm{cap}}$.)
   - Pre-expand each $M_j$ into $54$ Montgomery $\mathbb{F}_p$ values ($1{,}728\text{ B}$ per entry; $67 \times 1{,}728 = 115{,}776\text{ B}$ including $\{g, z, g\cdot z\}$).
6. **DP hash table zero-initialization**: Allocate $2^{43}$ open-addressed slots $\times 512\text{ B} = 2^{52}\text{ B}$ ($4\text{ PiB}$) and zero-initialize all $2^{49}$ 8-byte words explicitly before walking (charged in full at $2 \cdot 2^{49} = 2^{50}$ instructions $= 2^{35.712288}$ units).

### 3.3 Pure-Additive DP Walk, Caps, and Discrete-Log Recovery

7. **Partition & distinguished-point predicate**: Read all four 64-bit Montgomery limbs $w_0, w_1, w_2, w_3$ of $c_{0,0}$ and apply the bijective 256-bit-salted 128-bit SplitMix/ARX mixer (`gt_add_trail_run`, $C_1 = \texttt{0xbf58476d1ce4e5b9}$, $C_2 = \texttt{0x94d049bb133111eb}$) to produce $(h_0, h_1) \in \{0,\dots,2^{64}-1\}^2$:
   - **88-bit DP predicate**: $(h_0 = 0) \land ((h_1 \bmod 2^{24}) = 0)$, density $2^{-88}$.
   - **Disjoint 6-bit offset index**: $j(R) = \lfloor h_1 / 2^{24} \rfloor \bmod 64 \in \{0,\dots,63\}$.
8. **Step & trail caps**:
   - Per-trail cap $L_{\mathrm{cap}} = 20 \cdot 2^{88} \approx 2^{92.321928} < 2^{128}$ (128-bit `trail_len` inside `gt_add_trail_run`).
   - Global step cap $T_{\mathrm{cap}} = \lceil 5.0 \sqrt{r} \rceil + L_{\mathrm{cap}} \approx 2^{129.120274} < 2^{192}$ (192-bit `total_steps` in outer trail manager; inner loop receives $\min(L_{\mathrm{cap}}, T_{\mathrm{cap}} - \mathrm{total\_steps}) \le L_{\mathrm{cap}} < 2^{93} \ll 2^{128}$).
   - Upon return, the outer manager adds `trail_len` to 192-bit `total_steps`. If `ret == 1` (DP hit), the outer host computes an independent 128-bit SplitMix/ARX table-lookup digest $(h^{\mathrm{dp}}_0, h^{\mathrm{dp}}_1)$ from the four Montgomery limbs of $c_{0,1}$ (or $c_{0,0}$ keyed with domain-separated 256-bit $\mathrm{salt}_{\mathrm{dp}}$; $\approx 25$ instructions, inside the `12,000 Ir/trail` `w_dp_io` budget) and indexes the $2^{43}$-slot open-addressed DP table by `slot = h_dp0 & ((1 << 43) - 1)` (full 43 independent bits), linear-probing and comparing all 384 bytes of $R$. On DP collision $(R, a, b)$ vs stored $(R, a', b')$: if $b \not\equiv b' \pmod r$, solve $x = (a' - a)(b - b')^{-1} \bmod r$ (`100,000 Ir`) and verify $g^x = z$ (`381 * 12,000 Ir`). If `ret == 0` (`trail_len == L_cap` without hitting a DP), discard the trail and start a fresh random trail (hard cap $2^{15}$ restarts). Degenerate collisions ($b \equiv b' \pmod r$), $50\%$ DP fill cap ($2^{42}$ inserts), exceeding the $2^{15}$ restart cap, or reaching $T_{\mathrm{cap}}$ abort cleanly inside $1 - \mathrm{lo}_{\mathrm{run}} = 0.02$.

### 3.4 100% Instrumented Preimage Construction & Optimal Ate Pairing Verification (`w_pi_extra`)

Every modular arithmetic operation in the PI post-processing pipeline — including all derived constant constructions ($B_2 = 3/(9+\alpha)$, $N(\xi) = 9^2 + 1^2 = 82$, $\zeta_6 = 82^{(p-1)/6}$, $\zeta_6^1 \dots \zeta_6^5$, Frobenius constants $c_{x1}, c_{y1}, c_{x2}, c_{y2}$) and every Fermat inversion `fp_inv(a) = fp_pow(a, P - 2)` (`253 + 110 = 363` `fp_mul` calls directly counted by `OpCounter`) — executes strictly through **only three** instrumented primitives anchored to our live-emulated `kernels_add.s` routines (zero bare `pow(..., P)` calls, zero uninstrumented derived constants, zero un-reproduced addition chains):
- `fp_mul`: live-emulated `fp_mul_unred` (`64 Ir`) + `fp_mont_red_8` (`87 Ir`) = `151 Ir`, charged conservatively at **`200 Ir`** (`+49 Ir` call/load/store/loop margin).
- `fp_add_sub`: live-emulated `fp_add_mod` (`13 Ir`; `fp_sub_mod` symmetric `13 Ir`), charged conservatively at **`50 Ir`** (`+37 Ir` call/load/store/loop margin).
- `fp12_mul`: live-emulated `fp12_mul_kara_pre` (`9,687 Ir`) + 42-`fp_add_mod` on-the-fly operand pre-expansion (`42 * 50 = 2,100 Ir`, sum `11,787 Ir`), charged conservatively at **`12,000 Ir`**.

Executing the exact affine `g2_mul`, `g2_on_curve`, and `pairing_bn254` routines (with exact binary square-and-multiply `fp12_pow(f2, E_HARD)` where $E_{\mathrm{hard}} = (p^4 - p^2 + 1)/r$ has `761` bits and Hamming weight `389`, executing $760 + 389 = 1{,}149$ `fp12_mul` calls) directly through `OpCounter` in `experiment.py` yields the following exact worst-case instruction breakdown:

| PI Post-Processing Stage | `fp_mul` (`200 Ir`) | `fp_add_sub` (`50 Ir`) | `fp12_mul` (`12,000 Ir`) | Exact Priced `Ir` | Units ($/20{,}000$) |
|---|---:|---:|---:|---:|---:|
| $Q = [x]Q_0$ worst-case 254-bit scalar (`(1<<254)-1`, incl. all Fermat `fp_inv`) | `192,280` | `10,373` | `0` | `38,974,650` | `1,948.7325` |
| On-curve check (incl. $B_2 = 3/(9+\alpha)$) + $[r]Q = \mathcal{O}$ (`r` fixed) | `134,601` | `7,153` | `0` | `27,277,850` | `1,363.8925` |
| Optimal Ate Miller loop + Frobenius (incl. dynamic `cx1,cy1,cx2,cy2`) | `86,195` | `7,873` | `166` | `19,624,650` | `981.2325` |
| Easy final exp $(p^6 - 1)(p^2 + 1)$ (incl. $82$, $\zeta_6 = 82^{(p-1)/6}$, $\zeta_6^{1..5}$) | `884` | `346` | `2` | `218,100` | `10.9050` |
| Hard final exp binary square-and-multiply `fp12_pow(f2, E_HARD)` | `0` | `0` | `1,149` | `13,788,000` | `689.4000` |
| Loop/branch control, Montgomery in/out conversion & canonical JSON `(P_0, Q)` | — | — | — | `2,510,000` | `125.5000` |
| **Total PI post-processing (`w_pi_extra`)** | **`413,960`** | **`25,745`** | **`1,317`** | **`102,393,250`** | **`5,119.6625`** |

For every $x \in \{1,\dots,r-1\}$, binary double-and-add on $Q_0$ performs at most `253` doublings and `253` distinct point additions (strictly bounded component-wise by `k = (1<<254)-1`, directly asserted against the random sample $x$ in `experiment.py`), and for every $Q \in G_2 \setminus \{\mathcal{O}\}$ the `[r]Q == O` and `pairing_bn254(P0, Q)` operation counts are deterministic constants matching the table above identically.

---

## 4. Pure Base ARMv8-A Arithmetic & Live Emulation (`kernels_add.s`)

`kernels_add.s` (`27,350` bytes, `815` static instructions, SHA-256 `45a15275220788e7120495cfe0cca2327be287b34a4c043f6969abaa8b7d4500`, bit-identical to our accepted `bn254-gt-dlp` submission) is strictly pure base ARMv8-A (`-march=armv8-a -mgeneral-regs-only`, zero SIMD/NEON, zero `FEAT_LSE`/`FEAT_LS64`, zero `x18`) and compiles cleanly with `0` warnings under `clang -Werror`. `experiment.py` embeds a SHA-256-verified `zlib+base64` copy (cross-checked bit-for-bit against sibling `kernels_add.s` when present) so the single-file Docker runner executes every emulation check with zero external file dependencies:

| Kernel / Path | Description | Exact Measured `Ir` | Verification in `experiment.py` |
|---|---|---:|---|
| `fp_add_mod` | Branchless 4-limb canonical addition modulo $p$ | `13` | Bit-exact on edge cases + 8 random pairs |
| `fp_mul_unred` | $4 \times 64 \times 4 \times 64 \to 8 \times 64$ unreduced product | `64` | Bit-exact on edge cases + 8 random pairs |
| `fp_mont_red_8` | Canonical 8-limb $\to$ 4-limb BN254 Montgomery REDC | `87` | Bit-exact against $(a b R_{\mathrm{mont}}^{-1}) \bmod p$ |
| `fp_mont_red_signed9` | 9-limb signed lazy accumulator ($\lvert\text{hi}\rvert < 128 p$) $\to [0, p)$ | `123` | Bit-exact across $[-600 p^2, +600 p^2]$ ($5\times$ Karatsuba bound) |
| `fp12_mul_kara_pre` | Pre-expanded lazy `2-3-2` Karatsuba $\mathbb{F}_{p^{12}}$ mul (`54` $\mathbb{F}_p$ muls + `12` REDCs) | `9,687` | Bit-exact on 6 random BN254 $G_T$ pairs |
| `fr_add_mod` | Branchless 4-limb addition modulo $r$ | `21` | Verified inside 20-step trail loop |
| `gt_add_trail_run` prologue/epilogue | Callee-saved register setup + cap/DP exit | `52` / `47` | Return `0` (cap), `1` (88b DP), `sp` restored |
| **`gt_add_trail_run` per step** | **Mixer (`23`) + DP (`3`) + 128b `trail_len` (`7`) + `M_j` mul (`9,692`) + `a,b` mod $r$ (`51`) + `b` (`1`)** | **`9,777`** | **Constant-time: `195,592 == 52 + 20 * 9,777`; bit-exact `g^a z^b == R`** |

In `fp2_mul_unred_pre`, both $s_a = (a_0 + a_1) \bmod p$ and $s_b = (b_0 + b_1) \bmod p$ are reduced into $[0, p)$ before multiplying (the omitted $\pm p$-multiples vanish identically under final Montgomery reduction $\bmod\, p$, so no carry-correction is needed and all four wrap cases $(k_a, k_b) \in \{0,1\}^2$ directly yield $\lvert c_0 \rvert, \lvert c_1 \rvert < p^2$); combining through `fp6_mul_kara_unred` ($< 31 p^2$) and outer $\mathbb{F}_{p^{12}}$ (`acc9_mul_xi`) bounds all 9-limb signed accumulators strictly by $< 93 p^2 < 120 p^2 < 30 p \cdot 2^{256} < 128 p \cdot 2^{256}$, ensuring exact bias-shifted Barrett quotient reduction and canonical Montgomery output $[0, p)$ without overflow.

---

## 5. Complete Cost Ledger ($C = 20{,}000$), Success Analysis & Disclosed Heuristics

### 5.1 Disclosed Heuristic Premises, Support, and Limitations
1. **Teske (2001) pure-additive $S = 64$ $r$-adding collision scaling**: Expected steps to first collision $c_{\mathrm{Teske}} \sqrt{\pi r / 2}$ with $c_{\mathrm{Teske}} = (1 - 1/64)^{-1/2} = 1.007905$, Rayleigh tail $\Pr[T > \alpha c_{\mathrm{Teske}} \sqrt{r}] \approx \exp(-\alpha^2/2)$, and geometric DP trail lengths $L \sim \mathrm{Geom}(2^{-88})$ with overshoot $2^{88}$.
2. **Scope of empirical support**: Small experiments verify implementation fidelity, algebraic invariants, complete instrumented PI post-processing counts, and mixer behavior only at their measured scope (never proving production asymptotics):
   - **Production 254-bit BN254 $G_T$ walk (`2,048` steps)** using exact `kernels_add.s` mixer: bit-exact $g^a z^b = R$, `64/64` buckets visited ($\chi^2_{63} = 74.12$), `119` $d=4$ DP hits (expected `128`), lag-1 bucket match rate `0.01514` (expected `0.01563`).
   - **Toy 254-bit prime-field subgroups** ($r_1 = 15{,}101$, $r_2 = 60{,}013$, exact 254-bit primes, exact 4-limb Montgomery coordinates + exact `mix_128`): single-walk empirical ratios `1.0082 ± 0.0394` ($r_1$) and `1.0044 ± 0.0373` ($r_2$) match $c_{\mathrm{Teske}} = 1.007905$ (`200/200` recovery, `0` degen, `0` fails on both); multi-trail DP recovery on $r_2 = 60{,}013$ ($d=2, L_{\mathrm{cap}}=80, T_{\mathrm{cap}}=1305$) recovers `200/200` (`0` degen, `0` fails, `2` restarts, `mean_states_visited = 319.38` vs `313.46`).
   - **Bilinearity reduction & complete instrumented PI verification**: Direct pure-stdlib BN254 optimal Ate pairing confirms $e(P_0, Q_0) = g$, $Q = [x]Q_0 \in G_2$ with $[r]Q = \mathcal{O}$ and $e(P_0, Q) = g^x$, identity $e(P_0, \mathcal{O}) = 1$, and complete primitive counts yielding `102,393,250 Ir = 5,119.6625` units.
3. **Robustness margin**: `125.10` preserves **$0.326389$ bits ($+25.4\%$)** of headroom above the Teske $S=64$ expectation, and $\mathrm{lo}_{\mathrm{run}} = 98/100$ reserves a $2\%$ failure allowance ($> 4{,}300\times$ the modeled tail).

### 5.2 Complete Instruction & Unit Ledger ($C = 20{,}000$ Ir/unit)

| Cost Component | Formula / Justification | Expected Units | $\log_2(\text{units})$ |
|---|---|---:|---:|
| Precomputation & DP table zero-init (`w_precomp`) | Decode+validate `z^r=1` (`230.70 u`) + PRNG (`5 u`) + `64` $M_j$ (`17,126.40 u`) + `67` pre-exp (`50.25 u`) + full $2^{52}\text{ B}$ zero-init (`2^50 / 20000 u`) | $5.6295 \times 10^{10}$ | `35.7123` |
| Main pure-additive walk (`w_walk`) | $(c_{\mathrm{Teske}}\sqrt{\pi r / 2} + 2^{88}) \times (9{,}777 / 20{,}000)$ | $9.1361 \times 10^{37}$ | `126.1029` |
| Trail initializations (`w_trail_inits`) | Hard cap $2^{43}$ trails ($14.57\times E[\text{trails}]$) $\times ((446 \times 12{,}000 + 2{,}052) / 20{,}000)$ | $2.3547 \times 10^{15}$ | `51.0645` |
| $L_{\mathrm{cap}}$ trail restarts (`w_restarts`) | Hard cap $2^{15}$ restarts ($26.3\times E[\text{restarts}]$) $\times 20 \cdot 2^{88} \times (9{,}777 / 20{,}000)$ | $9.9151 \times 10^{31}$ | `106.2894` |
| DP lookup/write I/O & host counter (`w_dp_io`) | Hard cap $2^{43}$ trails $\times (12{,}000 / 20{,}000)$ | $5.2777 \times 10^{12}$ | `42.2630` |
| Final solve & fully instrumented PI verification (`w_final`) | GT solve/verify (`233.85 u`) + instrumented `[x]Q_0` (`1,948.7325 u`) + on-curve/$B_2$/`[r]Q=O` (`1,363.8925 u`) + Ate pairing incl. `cx,cy,ZETA6^i` & binary hard exp (`1,681.5375 u`) + ctrl/Mont/JSON (`125.50 u`) | $5{,}353.51$ | `12.3863` |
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
- Self-cycle before DP across $\le 2^{43}$ trails: $\le 2^{43} \cdot 2^{176} / r = 3.849 \times 10^{-11}$.
- Degenerate collision ($b \equiv b' \pmod r$): $1/r = 4.569 \times 10^{-77}$.
- DP table exceeding $50\%$ fill ($2^{42}$ inserts before $T_{\mathrm{cap}}$): Chernoff bound $< 2^{-1000}$.
- Exceeding hard $2^{15}$ $L_{\mathrm{cap}}$-restart cap ($\Pr[\mathrm{Bin}(2^{42}, e^{-20}) > 2^{15}]$, where mean $\approx 9{,}065 \approx 2^{13.15}$, vs $4{,}927 \approx 2^{12.27}$ at $T_{\mathrm{cap}}$): Chernoff bound $< 2^{-1000}$.
- **Total modeled failure probability**: $\le 4.617 \times 10^{-6} \ll 0.02 = 1 - \mathrm{lo}_{\mathrm{run}}$ (`4,332x` safety margin; and $< 3.4 \times 10^{-4} \ll 0.02$ even at $c = 1.25$). Thus overall algorithmic success probability satisfies
  $$\Pr[\text{success}] = \frac{1}{r} + \left(1 - \frac{1}{r}\right) \frac{K_{\mathrm{GATE}}}{2^{64}} \cdot \mathrm{lo}_{\mathrm{run}} > \frac{39}{100}.$$

---

## 6. Reproducibility

Run the pure-stdlib self-contained verifier (`experiment.py`, ~4-6 seconds):
```bash
echo '{}' | python3 experiment.py
```
And verify base ARMv8-A assembly cleanliness independently:
```bash
clang -target aarch64-linux-gnu -march=armv8-a -mgeneral-regs-only -Wall -Wextra -Werror -c kernels_add.s -o /tmp/kernels_add.o
```
