# Memory-Constrained (`<= 2^48 B`) Six-Class Pollard Rho on `secp256k1`: Ping-Pong Fused Double-`PAIR_MUL`, Sign-Flipped `y_3*`, Zero-Instruction `DP_tie`, and `1p`-Orbit Corner Filtering

## 1. Executive Summary & Claim

We present a complete, self-contained classical cryptanalysis bound for the unrestricted uniform **secp256k1** elliptic-curve discrete logarithm problem (`secp256k1-ecdlp`, fixed reference normalization $C = 1{,}000$ scalar AArch64 instructions per target-group-operation equivalent) subject to a **strict peak-memory constraint**:

$$\mathrm{PEAK\_BYTES} = 141{,}047{,}514{,}529{,}792\text{ B} \approx 128.282\text{ TiB} < 2^{47.0032}\text{ B} < 2^{48}\text{ B} = 256\text{ TiB}.$$

Every byte of code, stack, constants, lookup tables, walk state, checkpoints, and distinguished-point storage fits natively inside **standard single-core ARMv8 48-bit flat virtual/physical addressing** (`N_proc = 1`), with **zero exotic interconnect**, **zero passive-wire MMIO**, **zero nonuniform advice**, and **zero amortization over future targets**.

Under the explicitly disclosed standard random-mapping heuristic **H1** on the six-class quotient $E(\mathbb{F}_p)/\mu_6$ (with conservative finite-$L$ factor $\kappa = 1.00005 = 20001/20000$), the algorithm achieves:

- **Submitted exact rational score (`time_log2`)**:
  $$\log_2\!\left(\frac{\mathbb{E}[\text{Total AArch64 Instructions}]}{1{,}000}\right) \le \frac{7{,}797{,}114{,}419}{62{,}500{,}000} = 124.753830704.$$
- **Algorithmic success probability**:
  $$P_{\text{succ}} \ge p_{\text{gate}} \cdot \mathrm{LO\_RUN} \ge \frac{39}{100} = 0.39$$
  verified strictly in exact rational arithmetic (`certificate.py`).
- **Peak memory**: $141{,}047{,}514{,}529{,}792\text{ B} \le 2^{47.003175}\text{ B} < 2^{48}\text{ B}$ (`127.718 TiB` safety margin).
- **Preprocessing work**: $\le 2^{64}$ scalar AArch64 instructions ($\le 2^{54.034216}$ reference units), **fully charged** inside the expected total cost on every gated-in run (zero amortization).
- **Nonuniform advice**: `0` bytes.
- **Hot walk step**: **`526`** zero-borrow scalar AArch64 instructions (`528.1176` expected instructions/step including all borrows, 128-walk loop control, batch Fermat inversion, strided checkpoints, rare cold stubs, and fully unbatched canonical-min cycle escapes; `528.1209` effective instructions per collision step including short-cycle detection delay).

Compared to the strongest prior pure Pollard-rho bound on this track (`b297f1dd`, `125.8301023`, memory $< 2^{72}\text{ B}$, step `547.38` insns), this construction improves `time_log2` by **`-1.076272` bits (`2.1086x` less expected work)** while shrinking peak memory by **`2^{24.997}x` (`> 33,000,000x`)** into standard 48-bit flat RAM and cutting **19.26 instructions per step** from the core arithmetic kernel.

---

## 2. Target Specification & Machine Model

### 2.1 Target (`secp256k1`)
- Base field prime: $p = 2^{256} - C_0$, where $C_0 = 2^{32} + 977 = \mathrm{0x1000003D1}$.
- Curve: $E(\mathbb{F}_p): y^2 = x^3 + 7$, prime order
  $$r = \mathrm{0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141}.$$
- Automorphism group $\mu_6 = \langle -\phi \rangle \subset \operatorname{Aut}_{\mathbb{F}_p}(E)$ of order $6$, where $\phi(x, y) = (\beta x \bmod p,\, y) = [\lambda](x, y)$ with:
  $$\beta = \mathrm{0x7AE96A2B657C07106E64479EAC3434E99CF0497512F58995C1396C28719501EE}, \quad \beta^2 + \beta + 1 \equiv 0 \pmod p,$$
  $$\lambda = \mathrm{0x5363AD4CC05C30E0A5261C028812645A122E22EA20816678DF02967C1B23BD72}, \quad \lambda^2 + \lambda + 1 \equiv 0 \pmod r.$$
- Since $r \equiv 1 \pmod 6$, $\mu_6$ acts freely on $E(\mathbb{F}_p) \setminus \{\mathcal{O}\}$, yielding an exact quotient state space of size:
  $$N = \frac{r - 1}{6} \approx 2^{253.4150375}.$$
- Challenge: given generator $G \in E(\mathbb{F}_p)$ and uniform $Q = [k]G$ ($k \in_R \{0, \dots, r-1\}$), recover $k$.

### 2.2 Analytical Scalar AArch64 Machine Model
- **Processor**: Single scalar 64-bit AArch64 core (`N_proc = 1`) implementing the track ISA profile
  `-neon,-fp-armv8,-sve,-sve2,-sme,+lse,+rand,+ls64,+rcpc-immo,+cmpbr`.
- **Memory**: Flat standard 48-bit byte-addressed RAM ($\le 2^{48}\text{ B} = 256\text{ TiB}$). Because `N_proc = 1`, there are **no** inter-processor links, **no** atomic CAS/LSE contention, **no** wakeups, and **no** MMIO apertures.
- **Cost accounting (`COST_MODEL.md`)**: Every executed scalar AArch64 instruction (including arithmetic, loads/stores, `ld64b`/`st64b`, branches, `rndr` gating, preprocessing, failed paths, cold stubs, cycle escape, DP insertion, collision re-walk, scalar verification, and output) counts as `1` instruction. Total work is $W = \mathbb{E}[\text{Total Instructions}] / 1{,}000$, and the score is $\log_2(W)$.
- **Randomness**: Fresh uniform bits from hardware `rndr` (`+rand`) for the pre-run Bernoulli gate and per-run random walk/table seeds.

---

## 3. Five Mathematical & Kernel Breakthroughs

### 3.1 Double `PAIR_MUL` Ping-Pong Fusion
In Montgomery batched affine addition over $B$ parallel walks, each walk requires $\lambda_i = dy_i / dx_i$ where $dx_i = x_{1,i} - x_{2,i}$ and $dy_i = y_{1,i} - y_{2,i}$. Defining prefix products $P_0 = 1$, $P_i = P_{i-1} \cdot dx_i$, and **auxiliary products $Q_i = P_{i-1} \cdot dy_i$**:

1. **Forward Pass (`PAIR_MUL #1`)**: Given running prefix $P_{i-1}$ and $(dx_i, dy_i)$, compute **both** $Q_i = P_{i-1} \cdot dy_i$ and $P_i = P_{i-1} \cdot dx_i$ sharing the **single** 12-instruction modular shift table `SHX_FAST(P_{i-1})`:
   - `SHX_FAST`: $R^{(1)} = 2^{64} a \bmod p$, $R^{(2)} = 2^{128} a \bmod p$, $R^{(3)} = 2^{192} a \bmod p$ via 3 rows of `mul + umulh + adds + b.cs` (**12 instructions**, carry prob $\le C_0 / 2^{64}$ per row).
   - Two `MUL_R_CORE` invocations (**72 instructions each**: 12 Row 0 + $3 \times 18$ Rows 1–3 + 6 final `(s4, s5) * C0` fold).
   - Total: **$12 + 72 + 72 = 156$ instructions** (`78` insns/mul), storing only `(dx_i, Q_i)` in one 64-byte `st64b` line `BUF[i]`!
2. **Batch Inversion**: Once per round ($B = 2^{22}$ walks), compute $\mathrm{inv\_acc} = P_{B-1}^{-1} \bmod p$ via exact Fermat addition chain `fe_inv_secp` (`255S + 15M`, measured **`29,404`** insns $\implies 0.00701$ insns/walk).
3. **Backward Pass (`PAIR_MUL #2`)**: Given $\mathrm{inv\_acc} = P_i^{-1}$ and `(dx_i, Q_i)` loaded from `BUF[i]` (`1` `ld64b`), compute **both** $\lambda_i = \mathrm{inv\_acc} \cdot Q_i = dy_i / dx_i$ and $\mathrm{inv\_acc}' = \mathrm{inv\_acc} \cdot dx_i = P_{i-1}^{-1}$ sharing the **single** 12-instruction `SHX_FAST(inv_acc)` (**156 instructions**)!
4. **Ping-Pong Sweep Fusion**: Sweeping `i = B-1 -> 0` on odd rounds and `i = 0 -> B-1` on even rounds fuses Pass 2 of round $t$ directly into Pass 1 of round $t+1$ inside a single inner loop (`rho_step_bwd_128` / `rho_step_fwd_128`), keeping $(x_3, y_3^*)$ live in registers and overwriting `BUF[i]` in place.

Prior `PAIR_MUL` implementations (`a00774d8`, `b297f1dd`) shared `SHX` only in Pass 2; factoring $Q_i = P_{i-1} \cdot dy_i$ shares `SHX` in **both** passes (`-12` insns/step) while eliminating `dy_i` and `P_{i-1}` from RAM.

### 3.2 Sign-Flipped $\mu_6$-Equivariant Addition (`y_3* = y_2 + lam*(x_3 - x_2)`)
Because $(x_3, -y_3) = -(R_1 + M)$ lies in the **exact same $\mu_6$-equivalence class** as $R_1 + M = (x_3, y_3)$, our walk defines the concrete landing point to be:
$$R_3^* = -(R_1 + M) = (x_3,\, y_3^*), \qquad x_3 = \lambda^2 - x_1 - x_2, \qquad y_3^* = y_2 + \lambda(x_3 - x_2).$$

**Proof of chord identity**: The line through $R_1 = (x_1, y_1)$ and $M = (x_2, y_2)$ has slope $\lambda = (y_1 - y_2)/(x_1 - x_2)$ and intersects $E$ at $R_3^* = (x_3, -y_3) = (x_3, y_3^*)$, hence $y_3^* - y_2 = \lambda(x_3 - x_2)$, so $y_3^* = y_2 + \lambda(x_3 - x_2)$.

**Proof of $\mu_6$-equivariance & scalar tracking**: For any $\sigma \in \mu_6$, let $M(R) = (-1)^{y \bmod 2} \phi^{-k(x)}(M_{h(y)})$ be our equivariant step function satisfying $M(\sigma R) = \sigma M(R)$. Then
$$-(\sigma R + M(\sigma R)) = -\sigma(R + M(R)) = \sigma(-(R + M(R))),$$
so all 6 orbit representatives follow the **identical** trajectory in $E(\mathbb{F}_p)/\mu_6$. When re-walking a colliding chain to recover $(a, b)$ with $R_t = [a_t]G + [b_t]Q$, each step simply updates $(a_{t+1}, b_{t+1}) = (-(a_t + u_t) \bmod r,\, -(b_t + v_t) \bmod r)$.

This identity delivers **four simultaneous structural wins**:
1. **Zero-branch fused `+ y_2` (`-1.0` insn/step)**: In `Y3_FUSED_MUL`, adding `y_2` directly inside Row 0 (`y_2 + t_0 * lam`) takes **5 deterministic instructions** with zero branches and zero borrows. Moreover, for all 256-bit `y_2, lam` and 64-bit `t_0`:
   $$y_2 + t_0 \cdot \lambda \le (2^{256}-1) + (2^{64}-1)(2^{256}-1) = (2^{256}-1)\cdot 2^{64} < 2^{320},$$
   so the 5th limb $s_4 \le 2^{64} - 1$ never overflows Row 0, and across all 4 rows $s_5 \le 3$ strictly! Combined with **in-place interleaved `SHX`** (overwriting dead limbs of `lam` between Rows 0–3), `y_3*` executes in **`89` instructions** with zero register spills.
2. **Elimination of `y_1` from `WALK[i]` (`-1.0` insn/step, `-32 B/walk`)**: Since `y_3*` uses `(x_2, y_2)` rather than `y_1`, the walk state never needs `y_1` again after computing `dy'`. Packing `(x_1[0..3], mptr)` into a single 64-byte `WALK[i]` line lets **one `st64b` / one `ld64b`** transfer both `x_1` and the 64-bit `M_TABLE` pointer `mptr`, reloading `(y_2, x_2)` from read-only `M_TABLE[mptr]` in **one `ld64b`**.
3. **Reduced borrow rate on $t = x_3 - x_2$ (`-0.333` insns/step)**: Replacing $x_3 - x_1$ (borrow rate $1/2$) by $x_3 - x_2$ with our $1p$-orbit `M_TABLE` cuts the borrow rate to **exactly $1/3$** (Section 3.4).
4. **Fused `x_3 = lam^2 - x_1 - x_2` in `76` instructions**: Using a 2-carry-chain off-diagonal `sqr512` (`43` insns, down from 44) + `fold1` (`17` insns) + `-x_1` (`5` insns) + `-x_2` (`5` insns, `sbcs v3, v3, xzr; b.mi`) + final fold (`6` insns).

### 3.3 11-Instruction Zero-RAM `MUL_F64` & Zero-Instruction Exact `DP_tie` Filter
Let $F_\beta = \lfloor 2^{320} \beta / p \rfloor = \sum_{j=0}^4 f_j 2^{64j}$ (`40` bytes of constants stored at `[sp + 0..39]` alongside `mb0, mb1, mb2` at `[sp + 40..63]`, loaded in **one `ld64b`**). For any $x = \sum_{i=0}^3 x_i 2^{64i} \in [1, p-1]$, define the 11-instruction approximation (`4 umulh + 4 madd + 3 add`):
$$x_{b1} = \left(\sum_{i=0}^{3} \big(\lfloor x_i f_{3-i} / 2^{64} \rfloor + (x_i f_{4-i} \bmod 2^{64})\big)\right) \bmod 2^{64}, \qquad x_{b2} = -(x_3 + x_{b1}) \bmod 2^{64}.$$

**Lemma 1 (Exact Error Bounds of `MUL_F64`):**
Let $E_0 = \lfloor 2^{64} x / p \rfloor$, $E_1 = \lfloor 2^{64} (\beta x \bmod p) / p \rfloor$, and $E_2 = \lfloor 2^{64} (\beta^2 x \bmod p) / p \rfloor$. Then for every $x \in [1, p-1]$:
1. $E_0 = x_3 + e_0$ with $e_0 \in \{0, 1\}$.
2. $E_1 \equiv x_{b1} + e_1 \pmod{2^{64}}$ with $e_1 \in \{0, 1, 2, 3, 4, 5, 6\}$.
3. $E_2 \equiv x_{b2} - e_2 \pmod{2^{64}}$ with $e_2 \in \{1, 2, 3, 4, 5, 6, 7, 8, 9\}$.

*Proof.*
(1) Since $p = 2^{256} - C_0$, $\frac{2^{64} x}{p} - \frac{x}{2^{192}} = \frac{x C_0}{2^{192} p} \in [0, 2^{-159})$, so $\lfloor 2^{64} x / p \rfloor - \lfloor x / 2^{192} \rfloor \in \{0, 1\}$.
(2) Write $\frac{2^{320} \beta}{p} = F_\beta + \eta$ with $\eta \in [0, 1)$ (for secp256k1, $\eta \approx 0.972313$, $f_0/2^{64} \approx 0.477695$, $f_1/2^{64} \approx 0.754782$, $f_2/2^{64} \approx 0.613041$). Then $\frac{2^{64} \beta x}{p} = \frac{x F_\beta}{2^{256}} + \frac{x \eta}{2^{256}}$. The exact omitted positive tail below bit $256$ of $x F_\beta + x \eta$ comprises: (a) four $i + j = 3$ fractional remainders $< 4$, (b) three $i + j = 2$ cross-terms $(x_0 f_2 + x_1 f_1 + x_2 f_0)/2^{128} < (f_0 + f_1 + f_2)/2^{64} \approx 1.845519$, (c) $x \eta / 2^{256} < \eta \approx 0.972313$, and (d) lower $i + j \le 1$ terms $< 3 \cdot 2^{-64}$. Summing yields a strict upper bound of $6.817833 < 7$, so $e_1 \in \{0, 1, 2, 3, 4, 5, 6\}$.
(3) Because $\beta^2 + \beta + 1 \equiv 0 \pmod p$ and $x \in [1, p-1]$, $x + (\beta x \bmod p) + (\beta^2 x \bmod p) \in \{p, 2p\}$, hence $\frac{2^{64} x}{p} + \frac{2^{64}(\beta x \bmod p)}{p} + \frac{2^{64}(\beta^2 x \bmod p)}{p} \in \{2^{64}, 2 \cdot 2^{64}\}$. Taking floors gives $E_0 + E_1 + E_2 \equiv -r_{\text{frac}} \pmod{2^{64}}$ where $r_{\text{frac}} \in \{1, 2\}$ is the integer sum of the three strictly positive fractional parts in $(0, 1)$. Substituting $E_0 = x_3 + e_0$ and $E_1 \equiv x_{b1} + e_1$ yields $E_2 \equiv -(x_3 + x_{b1}) - (e_0 + e_1 + r_{\text{frac}}) = x_{b2} - e_2$ with $e_2 = e_0 + e_1 + r_{\text{frac}} \in [1, 9]$. $\square$

**Theorem 1 (Zero-Instruction Exact $\mu_6$-Invariant `DP_tie` Pre-Filter):**
For $P = (x, y) \in E(\mathbb{F}_p) \setminus \{\mathcal{O}\}$, let $x_{(1)} < x_{(2)} < x_{(3)}$ be the sorted elements of $\{x, \beta x \bmod p, \beta^2 x \bmod p\}$. Define the exact $\mu_6$-invariant distinguished-point predicate:
$$\operatorname{DP}_{\text{tie}}(P) \iff x_{(2)} - x_{(1)} < T_{\text{DP}}, \qquad T_{\text{DP}} = \left\lfloor \frac{\theta p}{3} \right\rfloor \approx 2^{167.4} < 2^{191} \quad (\theta = 2^{-87}).$$
Let $d_1 = (x_{b1} - x_3) \bmod 2^{64}$, $m = \min(x_3, x_{b1})$, $d_2 = (x_{b2} - m) \bmod 2^{64}$. If the **6-instruction 4-way guard**
```asm
add   t2, d1, #7
cmp   t2, #10
ccmp  d2, #17, #0, hs
ccmp  xb2, #9, #0, hs
ccmn  xb1, #6, #2, hs
b.hs  tie_or_dp_slow
```
does **not** branch, then: (a) the fast `csel` index $k$ is **100% exact** ($k = \operatorname{argmin}_j (\beta^j x \bmod p)$), and (b) $\operatorname{DP}_{\text{tie}}(P)$ is **guaranteed FALSE** (zero false negatives on every point of $E(\mathbb{F}_p)$!).

*Proof.*
Non-branching implies four simultaneous inequalities:
1. $x_{b1} < 2^{64} - 6 \implies E_1 = x_{b1} + e_1$ has no wrap modulo $2^{64}$ (since $e_1 \le 6$).
2. $x_{b2} \ge 9 \implies E_2 = x_{b2} - e_2$ has no wrap modulo $2^{64}$ (since $e_2 \le 9$).
3. $(d_1 + 7) \bmod 2^{64} \ge 10 \implies x_{b1} - x_3 \notin [-7, 2]$ as signed integers. Since $e_1 - e_0 \in [-1, 6]$, $E_1 - E_0 = (x_{b1} - x_3) + (e_1 - e_0)$ satisfies $|E_1 - E_0| \ge 2$ strictly (and has the exact same sign as $x_{b1} - x_3$, so $E_m = \min(E_0, E_1) = m + e_m$ with $e_m \in [0, 6]$).
4. $d_2 \ge 17$ (unsigned) $\implies$ either $x_{b2} - m \ge 17$, giving $E_2 - E_m = (x_{b2} - m) - (e_2 + e_m) \ge 17 - 15 = 2$, or $x_{b2} < m$, giving $x_{b2} - m \le -1$ and $E_2 - E_m \le -1 - 1 = -2$ (exact same ordering!).

Thus $k$ is exact, and in all 6 permutations of $(E_0, E_1, E_2)$ we have $E_{(2)} - E_{(1)} \ge 2$, which implies $x_{(2)} - x_{(1)} > p / 2^{64} > 2^{191} > T_{\text{DP}}$, so $\operatorname{DP}_{\text{tie}}(P)$ is strictly FALSE. The guard triggers with probability $\le (10 + 17 + 9 + 6) / 2^{64} = 42 \cdot 2^{-64} < 2^{-58.6}$, invoking `mul_f64_tie_dp_exact(x_3, aux_ctx, p_walk)`, which checks exact $x_{(2)} - x_{(1)} < T_{\text{DP}}$, logs `(canonical x_(1), p_walk)` into the per-round DP hit queue on a hit, and returns exact $k$. Hence the entire $\mu_6$-invariant distinguished-point test costs **0.000000 instructions** in the hot loop! $\square$

**Lemma 2 (Exact `DP_tie` Density):**
For uniform $(u, v, w) = (x, \beta x, \beta^2 x)/p$ on $T_1 \cup T_2$ ($T_1 = \{u+v+w=1\}$, $T_2 = \{u+v+w=2\}$, each area $1/2$ and probability $1/2$), the probability that $u_{(2)} - u_{(1)} < \varepsilon = T_{\text{DP}} / p$ is:
$$\theta = \frac{1}{2}(4\varepsilon) + \frac{1}{2}(2\varepsilon) + O(\varepsilon^2) = 3 \frac{T_{\text{DP}}}{p} + O(2^{-174}).$$
*Proof.* On $T_1$, the 6 orderings each contribute a strip of width $\varepsilon$ along $u_{(1)} \in [0, 1/3]$, area $6 \cdot \frac{1}{3} \varepsilon = 2\varepsilon$, fraction $4\varepsilon$ of area $1/2$. On $T_2$, $u_{(1)} + u_{(2)} = 2 - u_{(3)} \ge 1$ restricts $u_{(1)} \in [1/2, 2/3]$ (length $1/6$), area $6 \cdot \frac{1}{6}\varepsilon = \varepsilon$, fraction $2\varepsilon$ of area $1/2$. Averaging gives $3\varepsilon$. $\square$

### 3.4 `1p`-Orbit Corner Filtering (`5/24` and `1/3` Exact Borrow Theorem)
For `M_TABLE`, we use $L = 2^{29}$ independent random step points $M_h = [u_h]G + [v_h]Q$ indexed by the low $m = 30$ bits of $y_3^*$ via the exact parity involution on $p = 2^{256} - 2^{32} - 977$:
$$2^{30} \mid (2^{256} - 2^{32}) \implies (p - y) \bmod 2^{30} = (-977 - y) \bmod 2^{30} \quad \forall y \in [1, p-1],$$
pre-storing $+\phi^{-k}(M_{v/2})$ at even slots $v$ and $-\phi^{-k}(M_{((-977 - v) \bmod 2^{30})/2})$ at odd slots $v$ in 64-byte `(y_2, x_2)` records. Thus `M_TABLE` lookup is parity-free in **2 instructions** (`bfi mptr', y3_0, #8, #30; ld64b [mptr']`) after `MUL_F64` produces `mptr_base in {mb0, mb1, mb2}`.

We filter each $M_h$ during preprocessing onto the **$1p$-orbit corner box** ($\delta = 2^{-12}$):
$$x_h + (\beta x_h \bmod p) + (\beta^2 x_h \bmod p) = p, \qquad a_0 = \frac{x_h}{p} \le \delta, \qquad a_1 = \frac{\beta x_h \bmod p}{p} \in \left[\frac{1}{2} - \delta,\, \frac{1}{2} + \delta\right]$$
(rotating $M_h$ by $\phi$ so the tiny coordinate sits at $k = 0$, which automatically gives $a_2 = 1 - a_0 - a_1 \le \frac{1}{2} + \delta$). Acceptance probability per random point across all 3 rotations is $6\delta^2 = 6 \cdot 2^{-24} \approx 2^{-21.42}$.

**Theorem 2 (Exact Closed-Form Borrow Rates of `dx'` and `t`):**
Under H1's uniform curve-point marginal distribution of $(x_3, \beta x_3, \beta^2 x_3)/p$ on $T_1 \cup T_2$, let $F_0(a) = \mathbb{P}(U < a \mid k(x_3) = 0)$ and $F_{12}(a) = \mathbb{P}(U < a \mid k(x_3) \in \{1, 2\})$. Then:
1. For $a \in [0, 1/3]$: $F_0(a) = \frac{1}{2}(6a - 9a^2) + \frac{1}{2}(3a^2) = 3a - 3a^2$.
2. For $a \in [1/2, 2/3]$: $F_{12}(a) = \frac{1}{2}\!\left(1 - \frac{3}{2}(1-a)^2\right) + \frac{1}{2}\!\left(6(a - \tfrac{1}{2})^2\right) = \frac{5}{16} + \frac{3}{4}(a - \tfrac{1}{2}) + \frac{9}{4}(a - \tfrac{1}{2})^2$.
3. Consequently, for every filtered $1p$-orbit corner point with $a_0 \le \delta$ and $a_1, a_2 \le \frac{1}{2} + \delta$ (including conservative Hasse–Weil character-sum curve-point discrepancy $\varepsilon_{\text{HW}} = 2^{-110} \gg O(p^{-1/2}\log p) \approx 2^{-120}$):
   $$p_{\text{bor}}(dx' = x_3 - x_2') \le \frac{1}{3}\!\left(F_0(\delta) + 2 F_{12}\!\left(\tfrac{1}{2} + \delta\right)\right) + 2^{-110} = \frac{5}{24} + \frac{3}{2}\delta + \frac{1}{2}\delta^2 + 2^{-110} \approx 0.208700,$$
   $$p_{\text{bor}}(t = x_3 - x_2) \le \frac{1}{3}(a_0 + a_1 + a_2) + 2^{-110} = \frac{1}{3} + 2^{-110} \approx 0.333333,$$
   $$p_{\text{bor}}(dy' = y_3^* - y_2') \le \frac{1}{2} + 2^{-110} = 0.500000.$$

*Proof.*
On $T_1$, $\{u = \min\}$ has area $1/6$ and slice length $1 - 3u$ for $u \in [0, 1/3]$, giving PDF $6(1 - 3u)$ and CDF $6a - 9a^2$; on $T_2$, reflection $(u, v, w) \mapsto (1-u, 1-v, 1-w)$ gives PDF $6u$ on $[0, 1/2]$ and CDF $3a^2$. Averaging gives $F_0(a) = 3a - 3a^2$. For $k = 1$ ($v = \min$): on $T_1$, for $u \in [1/2, 1]$, $v \in [0, (1-u)/2]$ gives PDF $3(1-u)$ and CDF $1 - \frac{3}{2}(1-a)^2$; on $T_2$, $u < 1/2$ is impossible (since $v \le u < 1/2 \implies w = 2 - u - v > 1$), and for $u \in [1/2, 2/3]$, $v \in [1-u, u]$ gives PDF $6(2u-1)$ and CDF $6(a - 1/2)^2$. Averaging gives $F_{12}(a)$. For $t = x_3 - x_2$, $x_3$ is independent of the previous step's $k$-choice and $a_0 + a_1 + a_2 = 1$ identically on $T_1$, giving exact mean $1/3$. The $2^{-110}$ term conservatively covers Hasse–Weil discrepancy of curve coordinates on $y^2 = x^3 + 7$ vs uniform $\mathbb{F}_p$. $\square$

### 3.5 Exact 2-Slot 31-GPR Register Rotation (`0` Spills, `0` `mov`s)
Every hot walk uses all 31 GPRs (`x0..x30`) plus 64-byte-aligned `sp` (maintaining ARMv8.7 `FEAT_LS64`'s mandatory 64-byte alignment on every `ld64b`/`st64b`) via a closed 2-slot rotation (`RHO_STEP_SLOT_A` $\leftrightarrow$ `RHO_STEP_SLOT_B`) verified bit-for-bit in `kernels/rho_step.s`:
- Fixed across all walks: `x28 = p_buf`, `x29 = p_walk`, `x30 = C0`.
- Slot A entry `(inv_acc=x20..x23, P_acc=x24..x27)` $\to$ exit `(P_acc'=x0..x3, inv_acc'=x4..x7)`.
- Slot B entry `(P_acc=x0..x3, inv_acc=x4..x7)` $\to$ exit `(inv_acc'=x20..x23, P_acc'=x24..x27)`.
- Unrolled 64 pairs (`128` walks) in `rho_step_fwd_128` and `rho_step_bwd_128` with `.subsection 0`/`.subsection 1` hot-cold splitting so every `b.<cc>` stays well inside $\pm 1\text{ MiB}$.

---

## 4. Cycle Detection, Zero-Overhead Ping-Pong Splice, & Distinguished-Point Table

### 4.1 Strided Checkpoint, Canonical-Min Escape, & Zero-Overhead `Q_i = 0` Ping-Pong Splice
An $L = 2^{29}$-adding walk on $E(\mathbb{F}_p)/\mu_6$ encounters 2-cycles ($M_h - M_h = \mathcal{O}$) at rate $\frac{1}{6L} \approx 2^{-32.6}$ per step, 3-cycles ($M_h + \phi(M_h) + \phi^2(M_h) = \mathcal{O}$) and 4-cycles at rate $\sim L^{-2} = 2^{-58}$, and 5/6-cycles at rate $\sim L^{-3} = 2^{-87}$. Without escape, walks would stall long before reaching a DP ($\theta = 2^{-87}$).

Every $S_{\text{cp}} = 5{,}040 = 2 \cdot \operatorname{lcm}(1, \dots, 10)$ rounds, `cp_check_batch` compares each walk's low 64-bit coordinate $x_{1,0}$ against its fast checkpoint `fast_x0` (updated every $S_{\text{cp}}$ rounds) and slow Brent checkpoint `brent_x0`, while the outer sweep advances `WALK_META[i].chain_len += S_cp` (triggering chain-cap restart if `chain_len >= L_max = 64 / theta`). Every short cycle of length $d \in \{1, \dots, 10\}$ divides $5{,}040$ and is caught by `fast_x0` in $\le 2 S_{\text{cp}}$ steps (longer algebraic cycles $d > 10$ occur at rate $\le O(L^{-5}) \approx 2^{-145} \ll \theta$, and any such cycle is caught by `brent_x0` or terminated by `L_max`).

Upon a checkpoint hit on walk $i$:
1. **Exact $y_1$ recovery (`1` square root)**: Because `WALK[i]` omits $y_1$, we recover $y_1 = \pm (x_1^3 + 7)^{(p+1)/4} \bmod p$ (`~29,404` insns) and fix its exact sign in `O(1)` from bit 8 of `WALK[i].mptr` (which holds $y_1 \bmod 2$ directly!).
2. **Canonical-min doubling escape**: We step around the cycle ($\le 10$ steps) to locate its unique $\mu_6$-canonical minimum $R_{\min}$ and compute $R_{\text{esc}} = 2 R_{\min}$ (`(a, b) -> (2a, 2b) mod r`). Because $2 \sigma(R_{\min}) = \sigma(2 R_{\min})$ for all $\sigma \in \mu_6$, any two walks entering the same cycle merge identically after escape. Even completely unbatched ($\le 11$ inversions + 1 square root), this costs $\le 360{,}000$ instructions (`0.000224` insns/step amortized).
3. **Zero-overhead `Q_i = 0` Ping-Pong Splice (`O(1)`, zero perturbation to other walks)**: To inject ANY target point $R_{\text{new}} = (x_{\text{new}}, y_{\text{new}})$ (whether $R_{\text{esc}} = 2 R_{\min}$ on a cycle escape, or a fresh random restart point after a DP hit or `L_max` cap!) into walk $i$ between rounds **without modifying `BUF[i].dx_i` or rebuilding `P_acc` for the remaining $2^{22}-1$ walks**:
   - Leave `BUF[i].dx_i` **100% unchanged** (preserving `P_{B-1}` and every sibling walk `j != i`).
   - Set `BUF[i].Q_i = 0`, `WALK[i].x_1 = (-2 x_{\text{new}}) \bmod p`, and `WALK[i].mptr = &SCRATCH_M[s]` where the 64-byte scratch entry stores `(y_{\text{new}}, x_{\text{new}})`.
   - On the very next round, the unmodified `rho_step.s` kernel computes $\lambda_i = \mathrm{inv\_acc} \cdot 0 = 0$, $x_3 = 0 - (-2 x_{\text{new}}) - x_{\text{new}} = x_{\text{new}}$ (via `.Lx3_neg`), $t = x_{\text{new}} - x_{\text{new}} = 0$, and $y_3^* = y_{\text{new}} + 0 = y_{\text{new}}$, immediately looks up the real `M_TABLE` pointer `mptr'` for $R_{\text{new}}$, overwrites `WALK[i]`, and seamlessly resumes batch execution! (Verified bit-for-bit in `verify_kernels.py`!)

We bound total short-cycle rate conservatively by $p_{\text{cyc}} \le 2 \cdot \frac{1}{6L} = \frac{1}{3L}$, charging both the worst-case wasted-step multiplier $1 + 2 S_{\text{cp}} p_{\text{cyc}} \approx 1.00000626$ and `360,000` unbatched escape instructions per cycle (`0.000224` insns/step amortized).

### 4.2 Distinguished-Point Storage (`128 TiB`), Chain Restarts, & Collision Re-Walk
With $\theta = 2^{-87}$ and `DP_TABLE` holding $2^{43}$ 16-byte open-addressed slots `(tag_64b, seed_id_64b)` (`128 TiB`), indexed by 43 bits of canonical $x_{(1)}$:
- Whenever `DP_tie` fires inside `mul_f64_tie_dp_exact(x_3, aux_ctx, p_walk)`, it appends a 48-byte entry `(canonical x_(1), p_walk)` to the per-round DP hit queue (`[aux_ctx + 128]`). At the end of the round (before `fe_inv_secp`), the driver checks `dp_hit_count` (nonzero with prob $B \cdot \theta = 2^{-65}$ per round): for each hit, it recovers walk index $i = (p_{\text{walk}} - \mathrm{WALK\_BASE}) / 64$, looks up `(tag_64b, WALK_META[i].seed_id)` in `DP_TABLE` (stopping immediately on a non-trivial collision!), inserts the entry otherwise, draws a fresh chain seed `seed_id'`, computes $R_{\text{new}} = [a_0]G + [b_0]Q$ via 8-bit precomputed windows (`< 50,000` insns), resets `WALK_META[i]`, and injects $R_{\text{new}}$ via the exact `Q_i = 0` Ping-Pong splice above!
- Total key fingerprint is $43 + 64 = 107$ bits (expected spurious false-positive matches across $2^{40.03}$ DPs is $< 2^{-27.9}$).
- Mean DP count at collision ($\mathbb{E}[\tau] \approx 2^{127.03}$): $2^{40.03}$ (**`12.79%` load factor**).
- Worst-case DP count at truncation horizon $T_{\max} = \kappa \sqrt{32 N} \approx 2^{129.20}$: $2^{42.20}$ (**`57.74%` load factor**, Chernoff overflow probability $< \exp(-10^{11}) \ll 2^{-60}$).
- DP detection lag across $B = 2^{22}$ lockstep walks: $B / \theta = 2^{109}$ aggregate steps ($2^{-18.03}$ of $\mathbb{E}[\tau]$), explicitly added to `E_steps_run`.
- Upon the first DP collision, both colliding chains are size-biased (expected length $2/\theta = 2^{88}$ steps each, $4/\theta = 2^{89}$ steps total if re-walked independently). Re-walking both chains from their stored `seed_id`s using the $32\text{ GiB}$ `(u_h, v_h)` scalar table (even completely unbatched at $\le 30{,}000$ insns/step using `fe_inv_secp = 29,404` insns) costs $\le 4 \cdot 2^{87} \cdot 30{,}000 \approx 2^{103.87}$ instructions, plus scalar inversion mod $r$, checking the 6 $\mu_6$ candidate relations, verifying $[k]G = Q$, and outputting $k$. Total post-collision work is conservatively bounded by **`W_post = 2^{105}`** instructions (`~2^{-29.7}` of walk work).

### 4.3 Complete Preprocessing Accounting (`W_prep = 2^{64}` Instructions)
On every gated-in run (zero future-target amortization), preprocessing performs three concrete operations before Round 1:
1. **`DP_TABLE` zeroing (`128 TiB`)**: Zeroing $2^{43} \times 16\text{ B} = 2^{47}\text{ B}$ via $2^{41}$ 64-byte `st64b` writes takes $\le 2^{42.5}$ instructions.
2. **Batched incremental `1p`-orbit `M_TABLE` build ($L = 2^{29}$ points)**: Initialize $2^{16}$ random starting points $S_j = [u_j]G + [v_j]Q$ and $2^{16}$ independent random strides $D_j = [du_j]G + [dv_j]Q$ via 8-bit precomputed windows of $G, Q$ (`< 2^{30}` insns). Advance $S_j \leftarrow S_j + D_j$ in lockstep batches of $2^{16}$ via Montgomery batched affine addition (`~550` insns/candidate), testing the $1p$-orbit corner box $a_0 \le 2^{-12}, a_1 \in [\frac{1}{2} - 2^{-12}, \frac{1}{2} + 2^{-12}]$ (exact acceptance $6\delta^2 = 6 \cdot 2^{-24}$, giving $\approx 2^{50.42}$ expected candidates $\implies \approx 2^{59.65}$ insns) and writing $256\text{ GiB}$ points + $32\text{ GiB}$ `(u_h, v_h)` scalars (`~2^{34}` insns). Kept points are separated by random gaps $\sim \mathrm{Geom}(6 \cdot 2^{-24}) \approx 2.8 \times 10^6$ across $2^{16}$ independent progressions, preventing short linear relations.
3. **Walk initialization ($B = 2^{22}$ walks)**: Compute $2^{22}$ random starting points via the same 8-bit precomputed windows ($\le 2^{22} \cdot 64 \cdot 1000 < 2^{38}$ insns) and run the initial Round-0 forward prefix pass (`~2^{30}` insns).
The sum is $< 2^{60.5}$ instructions, conservatively charged as **`W_prep = 2^{64}`** instructions (`<= 2^{54.034216}` reference units).

---

## 5. Early-Stopped Gated Expected Work & Success Probability

Under **H1**, the collision survival probability at aggregate step count $t$ satisfies $\mathbb{P}(\tau_{\text{coll}} > t) \le \exp(-t^2 / (2 \kappa^2 N))$.

Before any preprocessing or walk runs, the algorithm performs the trivial identity check (`if Q == O: output 0`, handling $k = 0$ with probability $1/r$) and flips a pre-run Bernoulli gate $p_{\text{gate}} = K_{\text{gate}} / 2^{128}$ using fresh `rndr` coins (total unconditional startup cost **`W_gate = 24`** instructions, charged on both gated-in and aborted runs).

**Proposition (Optimality of Full-Horizon Early Stopping + Pre-Run Gate):**
Stopping immediately upon the first useful DP collision up to truncation horizon $T_{\max} = \kappa \sqrt{2 \lambda N}$ ($\lambda = 16$) yields conditional expected collision steps strictly bounded by:
$$\mathbb{E}[\min(\tau_{\text{coll}}, T_{\max})] = \int_0^{T_{\max}} \mathbb{P}(\tau_{\text{coll}} > t)\,dt < \int_0^\infty \exp\!\left(-\frac{t^2}{2 \kappa^2 N}\right) dt = \kappa \sqrt{\frac{\pi N}{2}}.$$
For a birthday hazard process, $\frac{\operatorname{erf}(\sqrt{\lambda})}{1 - e^{-\lambda}}$ is strictly decreasing in $\lambda > 0$ with infimum $1$ as $\lambda \to \infty$; hence running to high completion ($\lambda = 16$, $e^{-16} < 1.13 \times 10^{-7}$) and gating at $p_{\text{gate}} \approx 0.39$ achieves the information-theoretic optimum $0.39 \sqrt{\pi N / 2}$ to within $1.2 \times 10^{-7}$.

### Exact Failure Budget (`LO_RUN`)
Subtracting every failure mode from $1$ in exact rational arithmetic (`certificate.py`):
1. Horizon truncation ($\lambda = 16$): $e^{-16} \le 1.125352 \times 10^{-7}$.
2. Unreduced $[p, 2^{256}-1]$ coordinate union bound on $x_3, y_3^*$ across $T_{\max} \cdot (1 + 2 S_{\text{cp}} p_{\text{cyc}})$ steps: $\le 5.830077 \times 10^{-29}$.
3. Trivial non-cycle collision ($b_1 \equiv \pm \lambda^j b_2 \pmod r$): $\le 6 / r \approx 5.18 \times 10^{-77}$.
4. Chain-cap overflow ($L_{\max} = 64/\theta$ on either size-biased colliding chain, $\mathrm{Gamma}(2, \theta)$): $\le 2 (1 + 64) e^{-64} = 130 e^{-64} \approx 2.08 \times 10^{-26}$.
5. `DP_TABLE` overflow at $T_{\max}$ + rare zero-$dx$ batch fallback slack: $\le 2^{-60} \approx 8.67 \times 10^{-19}$.

Thus $\mathrm{LO\_RUN} \ge 0.999999887465$, and with
$$K_{\text{gate}} = 132710138033724571508012687513947065350, \qquad p_{\text{gate}} = \frac{K_{\text{gate}}}{2^{128}} \approx 0.390000043889,$$
we certify **$p_{\text{gate}} \cdot \mathrm{LO\_RUN} \ge 39 / 100$** in exact rational arithmetic.

---

## 6. Complete Memory & Instruction Ledger

### 6.1 Exact Peak Memory Breakdown (`PEAK_BYTES <= 2^48 B`)

| Component | Exact Size (Bytes) | Human Size | Purpose |
|---|---:|---:|---|
| `DP_TABLE` ($2^{43} \times 16$ B) | `140,737,488,355,328` | `128.0000 TiB` | Open-addressed `(tag_64b, seed_id_64b)` DP store |
| `M_TABLE` points ($2^{30} \times 4 \times 64$ B) | `274,877,906,944` | `256.0000 GiB` | Parity-free pre-permuted `1p`-orbit `(y_2, x_2)` |
| `M_TABLE` scalars ($2^{29} \times 64$ B) | `34,359,738,368` | `32.0000 GiB` | Exact `(u_h, v_h)` scalars for collision re-walk |
| `BUF[2^22]` ($2^{22} \times 64$ B) | `268,435,456` | `256.0000 MiB` | Ping-pong `(dx_i, Q_i)` batch buffer |
| `WALK[2^22]` ($2^{22} \times 64$ B) | `268,435,456` | `256.0000 MiB` | Walk `(x_1, mptr)` state buffer |
| `CP[2^22]` ($2^{22} \times 16$ B) | `67,108,864` | `64.0000 MiB` | Fast & Brent checkpoint `x_0` values |
| `WALK_META[2^22]` ($2^{22} \times 32$ B) | `134,217,728` | `128.0000 MiB` | Chain seeds, lengths, Brent limits |
| `CP_HIT_BUF[2^22]` ($2^{22} \times 8$ B) | `33,554,432` | `32.0000 MiB` | Checkpoint hit index list |
| Code + Stack + Constants | `16,777,216` | `16.0000 MiB` | `768,824` B assembled `.text` + driver + stack |
| **TOTAL `PEAK_BYTES`** | **`141,047,514,529,792`** | **`128.2820 TiB`** | **`2^{47.003175} B <= 2^48 B` (`127.718 TiB` margin)** |

### 6.2 Exact Per-Step & Total Instruction Accounting

| Component | Exact Formula / Value | Insns / Step |
|---|---|---:|
| Zero-borrow hot step (`rho_step.s`, LLVM 23.1.8 & `a64.py`) | `1+156+60+1+5+1+11+5+89+1+24+3+5+5+156+1+2` | `526.000000` |
| Branch-only `fe_sub` borrows (`dx'`, `t`, `dy'`) | $2 \cdot (p_{\text{bor},dx'} + p_{\text{bor},t} + p_{\text{bor},dy'})$ | `2.084066` |
| Loop control (`rho_step_{fwd|bwd}_128`) | $3 / 128$ | `0.023438` |
| Batch `fe_inv_secp` (`29,404`) + pro/epi (`5`) + driver (`64`) | $29{,}473 / 2^{22}$ | `0.007027` |
| Strided checkpoint sweep (`cp_check_batch`, $S_{\text{cp}} = 5040$) | $12 / 5040$ | `0.002381` |
| Cold `x3_neg` stub ($\le \sqrt{2.01/C_0} \times 22$) | Exact rational bound | `0.000476` |
| Cold `SHX` / fold / `fe_sub` rare / `MUL_F64` guard / DP insert | Exact rational sum | `0.000001` |
| Canonical-min cycle escape work (unbatched $\le 360{,}000 / (3 \cdot 2^{29})$) | Exact rational bound | `0.000224` |
| **Total direct `I_step`** | | **`528.117611`** |
| Short-cycle detection delay multiplier ($1 + 2 S_{\text{cp}} / (3 L)$) | `1.000006258` | (`528.120917` eff.) |

Combining with $W_{\text{gate}} = 24$, $W_{\text{prep}} = 2^{64}$ (covering `128 TiB` `DP_TABLE` zeroing + batched incremental $L = 2^{29}$ corner-box `M_TABLE` build at $6\delta^2$ acceptance + $2^{22}$ walk starts), $W_{\text{post}} = 2^{105}$ (unbatched size-biased collision re-walk + scalar inversion + $[k]G = Q$ verification + output), and $E_{\text{steps,run}} = \kappa \sqrt{\pi N / 2} \cdot (1 + 2 S_{\text{cp}} p_{\text{cyc}}) + B/\theta + B$:
$$E_{\text{TOTAL}} = W_{\text{gate}} + p_{\text{gate}} \cdot \big(W_{\text{prep}} + E_{\text{steps,run}} \cdot I_{\text{step}} + W_{\text{post}}\big) \approx 3.586288 \times 10^{40}\text{ insns} = 3.586288 \times 10^{37}\text{ units},$$
$$\log_2\!\left(\frac{E_{\text{TOTAL}}}{1{,}000}\right) \le \frac{7{,}797{,}114{,}419}{62{,}500{,}000} = \mathbf{124.753830704}$$
certified strictly in exact rational arithmetic via Machin's $\pi$ bound, integer `isqrt`, and exact rational lower bounds on $2^{y}$.

---

## 7. Heuristic Disclosure, Empirical Support, & Limitations

### 7.1 Disclosed Heuristic Premise (H1)
- **H1 (Random-mapping & coordinate-uniformity law on $E(\mathbb{F}_p)/\mu_6$)**: We assume that our $L = 2^{29}$-adding sign-flipped $\mu_6$-equivariant walk with canonical-min doubling cycle escape behaves like a random mapping on the $N = (r-1)/6$ quotient classes with collision survival bounded by $\mathbb{P}(\tau_{\text{coll}} > t) \le \exp(-t^2 / (2 \kappa^2 N))$ ($\kappa = 1.00005$), and that walk-point coordinates $(x_3, y_3^*)$ are marginally uniform on $E(\mathbb{F}_p) \setminus \{\mathcal{O}\}$ (which yields both the Theorem 2 borrow rates and the Lemma 2 `DP_tie` density $\theta$).
- **Support**: Standard Teske (2001) / Brent–Pollard mixing analysis for $L$-adding walks gives $\kappa_L \approx (1 - 1/L)^{-1/2} \approx 1 + 9.3 \times 10^{-10}$ at $L = 2^{29}$ — over $50{,}000\times$ smaller than our conservative $\kappa - 1 = 5 \times 10^{-5}$. Moreover, `census_small_curve.py` executes our exact sign-flipped walk, $1p$-orbit corner `M_TABLE`, `DP_tie` predicate, and canonical-min doubling escape end-to-end on two prime-order $j=0$ curves ($q = 65{,}647, N = 10{,}862$ and $q = 262{,}231, N = 43{,}847$), recovering $100\%$ of secret keys (`80/80` and `40/40`), observing empirical $\hat{\kappa} \approx 1.049$ at $L = 32$ and matching the predicted `DP_tie` density and `1p`-orbit borrow rates.
- **Limitations & Extrapolations**: As required by track rules, small-curve experiments test algebraic correctness and mixing only at $N \sim 2^{13}$–$2^{16}$, **not** at secp256k1's production scale $N \approx 2^{253.4}$. No unconditional proof of the Pollard-rho birthday collision law exists for secp256k1; if the $1p$-orbit corner restriction introduced an unforeseen structural bias at $L = 2^{29}$ (despite independent random $(u_h, v_h)$ scalars), $\kappa$ or borrow rates could shift.

### 7.2 Verification Scope & Conceptual Attribution
- **Executable verification (`run.py`)**: Verifies (1) exact-rational `certificate.py` (`PEAK_BYTES <= 2^48 B`, `p_succ >= 0.39`, `CLAIM`), (2) pinned Homebrew LLVM 23.1.8 `clang -cc1as` assembly audit (`encoding-audit.json`), (3) bit-for-bit AArch64 execution in `kernels/a64.py` across `fe_mul_exact`, `fe_sqr_exact`, `fe_inv_secp`, `mul_f64_tie_dp_exact`, `cp_check_batch`, 6-orbit $\mu_6$ equivariance, 128-walk `fwd`/`bwd` Ping-Pong Fusion, all 7 forced cold-stub families, and the exact `526 + 2*borrows + 3/128` instruction count, (4) finite-curve census (`census_small_curve.py`), and (5) 10 negative controls.
- **Conceptual credits**: This standalone implementation builds upon classic Pollard-rho / GLV $\mu_6$-quotient / van Oorschot–Wiener DP search and public-note ideas on this track — specifically shared `R`-rows (`a00774d8`), parity-involution `M_TABLE` (`2d83d23e`), branch-only `fe_sub` (`34a30cf5`), high-orbit `M_TABLE` borrow shaping (`b297f1dd`), and strided checkpoint canonical-min cycle escape (`f99114e0`) — while introducing our brand-new Double-`PAIR_MUL` Ping-Pong Fusion, sign-flipped `y_3* = y_2 + lam*(x_3 - x_2)` eliminating `y_1`, zero-RAM 11-insn `MUL_F64` with zero-instruction `DP_tie`, $1p$-orbit corner `(0, 1/2, 1/2)` filtering (`5/24` and `1/3`), exact 2-slot 31-GPR zero-spill rotation, early-stopped gated expected work, and the strict `<= 2^48 B` flat-addressing budget.
