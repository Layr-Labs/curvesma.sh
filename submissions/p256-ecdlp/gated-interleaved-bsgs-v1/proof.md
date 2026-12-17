# Zero-Heuristic Single-Table Gated Dual-Pair BSGS on NIST P-256 (`gated-interleaved-bsgs-v1`)

## 1. Problem Statement & Headline Result

We target the `Holindauer/curvesmash/p256-ecdlp` track under the `classical-group-work-v2` cost model:

- **Curve**: NIST P-256 (`secp256r1`, SEC 2 v2.0 Section 2.4.2), $E(\mathbb{F}_p): y^2 = x^3 - 3x + b$, where
  - $p = 2^{256} - 2^{224} + 2^{192} + 2^{96} - 1 = \texttt{0xffffffff00000001000000000000000000000000ffffffffffffffffffffffff}$,
  - $r = \texttt{0xffffffff00000000ffffffffffffffffbce6faada7179e84f3b9cac2fc632551}$ (prime, cofactor $1$),
  - $P = (P_x, P_y)$ is the standard generator.
- **Challenge**: Given $Q = [x]P$ for $x \sim \mathrm{Unif}(\{0, \dots, r-1\})$ (with $Q = \mathcal{O} \iff x = 0$) and fresh independent algorithm coins, output $x$ with unconditional success probability $\ge 0.39$.
- **Cost Metric**: $\log_2(\mathbb{E}[W_{\text{insns}}] / C)$ where $W_{\text{insns}}$ is total expected scalar AArch64 instruction equivalents across all processors (including all preprocessing, memory zeroing, routing, barriers, failed trials, verification, scalar extraction, and output) and $C = 1{,}000$ is the fixed normalization constant.

**Main Theorem (Unconditional, Zero Heuristics).** The concrete classical algorithm specified below and implemented in `p256_arith.s` and `p256_kernels.s` recovers $x$ for every valid input $Q = [x]P$ with unconditional success probability
$$\Pr[\text{output} = x] \ge 0.39001 > 0.39,$$
using expected total work
$$\log_2\!\left(\frac{\mathbb{E}[W_{\text{insns}}]}{1{,}000}\right) \in [126.72849441084782,\; 126.72849441084873] \le \frac{25{,}345{,}699}{200{,}000} = 126.728495,$$
with zero heuristic assumptions, zero nonuniform advice ($0$ bytes), expected preprocessing work $\le 2^{116.675799}$ units (included in total work), flat 64-bit per-node memory $2{,}688{,}455{,}542{,}397{,}501{,}568 \text{ B} \le 2^{61.221484} \text{ B} < 2^{64} \text{ B}$, and total cluster peak memory $\le 2^{133.221484} \text{ B}$.

---

## 2. Algorithm Specification

### 2.1 Pre-Walk 64-Bit Randomized Run Gate

1. Decode $Q$ canonically, verify $Q \in E(\mathbb{F}_p)$ and $[r]Q = \mathcal{O}$. If $Q = \mathcal{O}$, output $x = 0$ immediately.
2. Draw a uniform 64-bit integer $u_{\text{gate}} \in \{0, \dots, 2^{64} - 1\}$ from $64$ independent unbiased coins.
3. Let $K_{\text{gate}} = 7{,}194{,}414{,}686{,}021{,}903{,}965$, so $p_{\text{gate}} = K_{\text{gate}} / 2^{64} \approx 0.390010001617$.
4. If $u_{\text{gate}} \ge K_{\text{gate}}$, immediately abort and output $0$ (total work $\le 2^{24}$ instructions).
5. Otherwise ($u_{\text{gate}} < K_{\text{gate}}$), execute the Single-Table Dual-Pair BSGS run below.

### 2.2 Target Randomization & Exact 2D Dual-Pair Covering Bijection

Draw a uniform random shift $s \in \{0, \dots, r-1\}$ (by rejection sampling on 256 random bits) and set $Q' = Q + [s]P = [x']P$ where $x' = (x + s) \bmod r$ is uniformly distributed on $\{0, \dots, r-1\}$ independently of $x$. If $Q' = \mathcal{O}$, then $x = (-s) \bmod r$ is verified and output immediately.

Fix $W_Y = 4{,}096 = 2^{12}$ and even row counts $W_{X,\text{baby}}, W_{X,\text{giant}}$ defined by:
- $N_{\text{nodes}} = 2^{72} = 4096^6$, $E_{\text{wave,baby}} = 2^{11} = 2{,}048$, $E_{\text{wave,giant}} = 2^{12} = 4{,}096$.
- $K_{\text{baby,wave}} = 2{,}124{,}900{,}000$ (even), $W_{X,\text{baby}} = N_{\text{nodes}} \cdot E_{\text{wave,baby}} \cdot K_{\text{baby,wave}}$,
- $M = 2 W_{X,\text{baby}} W_Y = 168{,}351{,}922{,}526{,}560{,}290{,}952{,}521{,}540{,}068{,}966{,}400{,}000 \approx 2^{126.9854} < r/2$.
- Stride $S = 2M + 1 = 336{,}703{,}845{,}053{,}120{,}581{,}905{,}043{,}080{,}137{,}932{,}800{,}001$.
- $K_{\text{giant,wave}} = \lceil r / (2 W_Y N_{\text{nodes}} E_{\text{wave,giant}} S) \rceil$ rounded up to even, giving
  $$G = 2 W_{X,\text{giant}} W_Y = 343{,}898{,}921{,}792{,}802{,}342{,}531{,}381{,}889{,}937{,}698{,}717{,}696 \approx 2^{128.0160},$$
  which satisfies $G \cdot S \ge r$.

**Lemma 1 (Exact Gap-Free 2D Dual-Pair Bijection).** Let $W_X$ be even and $W_Y \ge 1$. For $k \in \{0, \dots, W_X/2 - 1\}$, $b \in \{0, 1\}$, and $j \in \{0, \dots, W_Y - 1\}$, define
$$r_{k,b} = 4k W_Y + 2W_Y + b, \qquad y_j = 2j + 1.$$
Then the $2 W_X W_Y$ integers $\{r_{k,b} + y_j, \; r_{k,b} - y_j\}$ form an exact bijection onto $\{1, 2, \dots, 2 W_X W_Y\}$.

*Proof.* For fixed $k$, as $j$ runs over $0, \dots, W_Y - 1$, $y_j = 2j+1$ runs over all odd integers in $[1, 2W_Y - 1]$. For $b = 0$, $r_{k,0} \pm y_j = 4kW_Y + (2W_Y \pm (2j+1))$ runs over all odd integers in $[4kW_Y + 1, 4(k+1)W_Y - 1]$. For $b = 1$, $r_{k,1} \pm y_j = 4kW_Y + (2W_Y + 1 \pm (2j+1))$ runs over all even integers in $[4kW_Y + 2, 4(k+1)W_Y]$. Taking the union over $b \in \{0,1\}$ and $k \in \{0, \dots, W_X/2 - 1\}$ covers $\{1, \dots, 2 W_X W_Y\}$ exactly once without gaps or duplicates. $\square$

Applying Lemma 1 to the baby grid ($X_{k,b} = [r_{k,b}]P$, $Y_j = [2j+1]P$) produces all $x$-coordinates $x([u]P)$ for $u \in \{1, \dots, M\}$. Because $M < r/2$ and $r$ is odd, all $M$ baby $x$-coordinates are pairwise distinct, and $X_{k,b} \ne \pm Y_j$ holds identically (zero exceptional $\Delta x = 0$ cases in the baby phase).

Applying Lemma 1 to the giant grid ($X^{(g)}_{k,b} = Q' + [r_{k,b} S]P$, $Y^{(g)}_j = [(2j+1)S]P$) produces all $x$-coordinates $x(Q' + [vS]P)$ for $v \in \{1, \dots, G\}$.

**Lemma 2 (Guaranteed Coverage).** For every $x' \in \{0, \dots, r-1\}$, there exists a unique $v^* \in \{1, \dots, G\}$ and $u^* \in \{-M, \dots, M\}$ such that $(x' + v^* S) \bmod r \equiv u^* \pmod r$ (if $x' + v^* S \equiv 0 \pmod r$, then $u^* = 0$ and the point $Q' + [v^* S]P = \mathcal{O}$ triggers the $\Delta x = 0$ or identity branch directly, immediately yielding $x = (-v^* S - s) \bmod r$; otherwise $|u^*| \in \{1, \dots, M\}$ and $x(Q' + [v^* S]P) = x([|u^*|]P)$).

*Proof.* Since $G \cdot S \ge r$, the $G$ intervals $I_v = [vS - M, vS + M]$ of width $S = 2M + 1$ for $v = 1, \dots, G$ tile $G \cdot S \ge r$ consecutive integers, so every residue $-x' \pmod r$ lies in at least one $I_v$. Taking the smallest such $v^* \in \{1, \dots, G\}$ gives $u^* = (x' + v^* S) \bmod r \in [-M, M]$. $\square$

### 2.3 Dual-Pair X-Coordinate Arithmetic & Montgomery Batch Inversion

For any two affine points $X = (x_0, y_0)$ and $Y = (x_1, y_1)$ with $x_0 \ne x_1$, let $d = (x_1 - x_0)^{-1} \bmod p$. Then both $x$-coordinates of $X + Y$ and $X - Y$ share the single inverse $d$:
$$s_+ = (y_1 - y_0) d, \quad s_- = (y_1 + y_0) d, \quad x(X + Y) = s_+^2 - (x_0 + x_1), \quad x(X - Y) = s_-^2 - (x_0 + x_1).$$
Each dual pair costs $2\mathbf{M} + 2\mathbf{S} + 5\mathbf{A}$ plus $1$ shared inversion. Using Montgomery's trick over batches of $B_{\text{inv}} = 256$ dual pairs ($512$ points) amortizes the inversion to $3\mathbf{M} + 1\mathbf{A}$ per pair plus $1/256$ of a single $\mathbb{F}_p$ inversion ($255\mathbf{S} + 15\mathbf{M}$ via standard P-256 addition chain). If any $\Delta x = x_1 - x_0 = 0$ occurs during a giant batch, `p256_batch_inv_fwd_step` returns $0$ immediately; since $X = \pm Y$ implies $Q' + [(r_{k,b} \pm y_j)S]P = \mathcal{O}$, checking both candidate scalars immediately recovers $x$.

### 2.4 Exact 3-Wise Independent $\mathbb{F}_p$ Quadratic Hash

Draw three independent uniform keys $c_0, c_1, c_2 \sim \mathrm{Unif}(\mathbb{F}_p)$ once per active run (broadcast to all $2^{72}$ nodes). For any canonical $x \in \mathbb{F}_p$, `p256_hash_fp3` computes:
$$H(x) = \bigl(c_0 + (c_1 R^{-1}) x + (c_2 R^{-2}) x^2\bigr) \bmod p, \qquad h(x) = H(x) \bmod 2^{127},$$
using two Montgomery multiplications and two modular additions (Horner form with $R = 2^{256} \not\equiv 0 \pmod p$).

**Lemma 3 (Exact 3-Wise Independence & Uniformity Bias).** Because $R \in \mathbb{F}_p^\times$, the map $(c_0, c_1, c_2) \mapsto (c_0, c_1 R^{-1}, c_2 R^{-2})$ is a bijection on $\mathbb{F}_p^3$. By Vandermonde invertibility over the prime field $\mathbb{F}_p$, for any three pairwise distinct $x_1, x_2, x_3 \in \mathbb{F}_p$, the triple $(H(x_1), H(x_2), H(x_3))$ is **exactly uniform** on $\mathbb{F}_p^3$. Consequently:
1. Conditioned on any fixed value of $H(x^*)$ for the target $x$-coordinate $x^*$, the remaining hashes $\{H(x) : x \ne x^*\}$ are **exact pairwise independent** and marginally uniform on $\mathbb{F}_p$.
2. For $h(x) = H(x) \bmod 2^{127}$, every residue $v \in \{0, \dots, 2^{127} - 1\}$ has probability at most
   $$\Pr[h(x) = v] \le \frac{\lfloor p / 2^{127} \rfloor + 1}{p} = \frac{P_{\text{bias}}}{2^{127}}, \qquad P_{\text{bias}} = \frac{2^{127}(\lfloor p / 2^{127} \rfloor + 1)}{p} \approx 1 + 2^{-129}.$$

We split the 127-bit hash $h(x)$ into:
- Low 72 bits ($6 \times 12$-bit radix-4096 digits): home node address $u \in \{0, \dots, 2^{72} - 1\}$.
- High 55 bits: home bucket index $b \in \{0, \dots, 2^{55} - 1\}$.

### 2.5 Flat 64-Bit Cluster Architecture, 6-Stage Routing & Wave Early Stopping

The cluster consists of $N_{\text{nodes}} = 2^{72} = 4096^6$ scalar AArch64 nodes connected in a 6-stage radix-4096 butterfly (6D torus/butterfly with degree 4096 per stage). Each node holds flat 64-bit addressable local RAM ($< 2^{64}$ bytes):
- **Baby Arena**: $C_{\text{arena}} = 37{,}432{,}401{,}592{,}320{,}002$ slots $\times 64$ bytes $= 2{,}395{,}673{,}701{,}908{,}480{,}128$ bytes. Each 64-byte record stores $(x[0..3], u[0..1], \text{next}, 0)$.
- **Hash Bucket Heads**: $B_{\text{buckets}} = 2^{55}$ 8-byte pointers $= 288{,}230{,}376{,}151{,}711{,}744$ bytes.
- **Ping-Pong Routing Buffers**: $2 \times 4096 \times C_{\text{port}} \times 64$ bytes $= 4{,}551{,}464{,}335{,}704{,}064$ bytes, where $C_{\text{port}} = 8{,}681{,}229{,}278$.
- **Local Tables, Scratch & Stack**: $2 W_Y \cdot 64 + B_{\text{inv}} \cdot 128 + 2^{20} = 1{,}605{,}632$ bytes.
- **Total Per-Node RAM**: $2{,}688{,}455{,}542{,}397{,}501{,}568 \text{ B} \le 2^{61.221484} \text{ B} < 2^{64} \text{ B}$.

**Baby Phase ($E_{\text{wave,baby}} = 2{,}048$ waves).** Each wave partitions $W_{X,\text{baby}} / E_{\text{wave,baby}}$ rows evenly across all $2^{72}$ nodes. Each node generates $m_{\text{wave}} = 2 W_Y K_{\text{baby,wave}} = 17{,}407{,}180{,}800{,}000$ baby packets, hashes each with `p256_hash_fp3`, routes them through 6 radix-4096 scatter stages (`p256_route_stage_lo` for stages 0..4, `p256_route_stage_s5` for stage 5) with explicit per-port drop checks (`cur >= end`), and inserts arrived packets into its local arena/buckets via `p256_home_insert`.

**Giant Phase ($E_{\text{wave,giant}} = 4{,}096$ waves with early stopping).** Wave $w \in \{0, \dots, 4095\}$ covers the contiguous scalar block $B_{\text{wave}} = (G / E_{\text{wave,giant}}) \cdot S$ of giant indices $v$. All $2^{72}$ nodes generate their share of wave $w$, hash, route through the 6 stages, and probe the local baby table via `p256_home_probe` (exact 256-bit $x$-coordinate equality, zero false positives). On a match $(u, v)$, the home node tests both candidate signs $x_{\pm} = (\pm u - vS - s) \bmod r$ via $[x_{\pm}]P = Q$. At the end of wave $w$, a 6-stage radix-4096 OR-reduction barrier propagates `found` across the cluster; if `found == 1`, the giant phase halts immediately and a 6-stage reverse-tree extraction delivers the 256-bit scalar $x$ to node $0$ for canonical JSON output.

---

## 3. Unconditional Per-Instance Success Probability Proof (Zero Heuristics)

Fix any valid challenge $Q = [x]P$ ($x \ne 0$) and any realized shift $s$ (with $Q' \ne \mathcal{O}$). By Lemma 2, there is a unique target match $(|u^*|, v^*)$ with common $x$-coordinate $x^* = x([|u^*|]P) = x(Q' + [v^* S]P)$. The active run fails to recover $x$ **only if** the target baby packet is dropped at its home arena, or the target baby packet is dropped at one of the 6 routing stages in its baby wave, or the target giant packet is dropped at one of the 6 routing stages in its giant wave.

Condition on the target hash value $H(x^*)$ (which fixes the target's home node $u_{\text{home}}^*$ and routing path across all 6 stages). By Lemma 3, all other distinct $x$-coordinates $x_j \ne x^*$ remain **exact pairwise independent** and uniform on $\mathbb{F}_p$.

1. **Home Arena Drop ($p_{\text{drop,arena}}$).** All $M$ baby points have distinct $x$-coordinates. Let $L_{\text{arena}}$ be the number of other baby packets hashing to $u_{\text{home}}^*$. Then $\mathbb{E}[L_{\text{arena}} \mid H(x^*)] \le \mu_{\text{node}} = (M / 2^{72}) P_{\text{bias}}$ and by pairwise independence $\mathrm{Var}(L_{\text{arena}} \mid H(x^*)) \le \mu_{\text{node}}$. Since $C_{\text{arena}} = \lfloor 1.05 \mu_{\text{node}} \rfloor + 2$, Chebyshev's inequality gives
   $$\Pr[L_{\text{arena}} \ge C_{\text{arena}} \mid H(x^*)] \le \frac{\mu_{\text{node}}}{(C_{\text{arena}} - \mu_{\text{node}})^2} \le 1.122023 \times 10^{-14}.$$

2. **Baby Routing Port Drop ($p_{\text{drop,route,baby}}$).** At stage $t \in \{0, \dots, 5\}$, the target baby packet traverses a specific node-port pair $(u_t^*, d_t^*)$ reachable by $4096^t$ source nodes in its wave. Each other baby packet from those $4096^t$ nodes hits $(u_t^*, d_t^*)$ with probability $\le 4096^{-(t+1)} P_{\text{bias}}$, so the expected load of other packets is $\le (m_{\text{wave}} / 4096) P_{\text{bias}} \le \mu_{\text{port}} = 1 + (\max(m_{\text{wave}}, g_{\text{wave}}) / 4096) P_{\text{bias}}$, and variance $\le \mu_{\text{port}}$ (all baby $x$'s distinct). With $C_{\text{port}} = 2(\lfloor \mu_{\text{port}} \rfloor + 2)$, summing Chebyshev over $6$ stages gives
   $$p_{\text{drop,route,baby}} \le \frac{6 \mu_{\text{port}}}{(C_{\text{port}} - \mu_{\text{port}})^2} \le 1.382293 \times 10^{-9}.$$

3. **Giant Routing Port Drop ($p_{\text{drop,route,giant}}$).** In a giant wave, each $x$-coordinate can appear at most **twice** (if both $P_v$ and $-P_v$ lie in the same wave). Thus there is at most $1$ twin packet sharing $x^*$ (accounted for by the $+1$ in $\mu_{\text{port}}$), and grouping all other packets by $x$-coordinate yields $\mathrm{Var}(L \mid H(x^*)) \le 2 \mu_{\text{port}}$ (since $(I_x + I_x)^2 = 4 I_x$ vs $2$ items). Summing Chebyshev over $6$ stages gives
   $$p_{\text{drop,route,giant}} \le \frac{12 \mu_{\text{port}}}{(C_{\text{port}} - \mu_{\text{port}})^2} \le 2.764586 \times 10^{-9}.$$

Taking the union bound and averaging over $H(x^*)$ yields the unconditional active-run success lower bound:
$$p_{\text{run}} \ge 1 - (p_{\text{drop,arena}} + p_{\text{drop,route,baby}} + p_{\text{drop,route,giant}}) \ge 1 - 4.146890 \times 10^{-9} = 0.9999999958531106.$$
Multiplying by the independent gate probability $p_{\text{gate}} = K_{\text{gate}} / 2^{64}$ gives:
$$\Pr[\text{success}] \ge p_{\text{gate}} \cdot p_{\text{run}} \ge 0.39001 > 0.39.$$

---

## 4. Exact Scalar AArch64 Machine Model & Cost Ledger

All hot-loop kernels are supplied as complete, pure scalar AArch64 assembly (general-purpose registers only, no SIMD/NEON, no `x18`, all 12 SP-modifying instructions strictly 64-byte aligned) in `p256_arith.s` and `p256_kernels.s`, and parsed directly by `ledger.py` (with `.macro`/`.endm` expansion verified 1-for-1 against `clang` / `otool -tV`):

| Kernel | File | Assembled Insns | Role |
| --- | --- | ---: | --- |
| `p256_mod_add` | `p256_arith.s` | 24 | Canonical $(a+b) \bmod p$ |
| `p256_mod_sub` | `p256_arith.s` | 18 | Canonical $(a-b) \bmod p$ |
| `p256_mont_mul` | `p256_arith.s` | 125 | 4-round shift-add Montgomery multiply |
| `p256_mont_sqr` | `p256_arith.s` | 104 | 4-round shift-add Montgomery square |
| `p256_dual_x_pair` | `p256_kernels.s` | 572 | Dual-pair $x(X \pm Y)$ from shared $d^{-1}$ |
| `p256_batch_inv_fwd_step` | `p256_kernels.s` | 162 | Batch-inv forward product + $\Delta x = 0$ check |
| `p256_batch_inv_bwd_step` | `p256_kernels.s` | 259 | Batch-inv backward inverse extraction |
| `p256_hash_fp3` | `p256_kernels.s` | 313 | Exact 3-wise $\mathbb{F}_p$ quadratic hash |
| `p256_route_stage_lo` | `p256_kernels.s` | 21 (19 body) | Radix-4096 scatter stages 0..4 + drop check |
| `p256_route_stage_s5` | `p256_kernels.s` | 21 (19 body) | Radix-4096 scatter stage 5 + drop check |
| `p256_home_insert` | `p256_kernels.s` | 21 | Home arena insert & bucket prepend |
| `p256_home_probe` | `p256_kernels.s` | 26 (14 loop) | Exact 256-bit $x$ bucket-chain probe |

### 4.1 Per-Point & Whole-Run Accounting (Exact `Fraction` in `ledger.py`)

- **Arithmetic per point**: For $B_{\text{inv}} = 256$ dual pairs ($512$ points), $C_{\text{fp\_inv}} = 255 \cdot 104 + 15 \cdot 125 + 64 = 28{,}459$ insns, and $C_{\text{batch}} = 256(162+12) + 28{,}459 + 256(259+12) + 256(572+24) = 294{,}955$ insns, giving $576.083984375$ insns/point.
- **Hashing per point**: $313 + 6 = 319.0$ insns/point.
- **6-Stage Routing per point**: $6 \times (19 + 4) = 138.0$ insns/point (including $4$ insns/pkt/stage link handoff).
- **Home Insert (Baby)**: $21 + 4 = 25.0$ insns/point $\implies C_{\text{baby}} = 1058.083984375$ insns/point.
- **Home Probe (Giant)**: Expected chain length $\le (M / 2^{127}) P_{\text{bias}} \approx 0.989484$ (by Lemma 3), giving $C_{\text{home,giant}} = 16 + 14 \cdot \mathbb{E}[\text{chain}] \approx 29.852771$ insns/point $\implies C_{\text{giant}} \approx 1062.936756$ insns/point.
- **Expected Giant Waves (Early Stopping)**: Because $x' = (x+s) \bmod r$ is uniform on $\{0, \dots, r-1\}$, each giant wave $w \in \{0, \dots, 4095\}$ covers $B_{\text{wave}}$ consecutive residues. If no drop occurs, execution halts at wave $W_{\text{hit}}$; if a drop occurs (prob $\le p_{\text{drop,total}}$), at most all $4096$ waves run. Exact summation gives $\mathbb{E}[\text{giant waves}] / 4096 \approx 0.494507$.
- **All Non-Hot Costs Charged in Full**: Bucket zeroing ($2 \cdot 2^{55} \cdot 2^{72}$ insns, $0.094\%$ of run), per-node $Y$-tables & start jumps ($(2 W_Y \cdot 1000 + 2 \cdot 10^6) 2^{72}$ insns), all $X$-row advances ($(W_{X,\text{baby}} + W_{X,\text{giant}}) \cdot 2000$ insns), all wave barriers & routing-pointer resets ($8.86 \times 10^{-12}$ of run), input validation & gate ($2^{24}$ insns), and verification + reverse-tree extraction ($2^{24} + 2000 \cdot 2^{72}$ insns).
- **Final Score**:
  $$\mathbb{E}[W_{\text{units}}] = \frac{(1 - p_{\text{gate}}) \cdot 2^{24} + p_{\text{gate}} \cdot W_{\text{run}}}{1{,}000}, \qquad \log_2(\mathbb{E}[W_{\text{units}}]) \le \frac{25{,}345{,}699}{200{,}000} = 126.728495.$$

---

## 5. Supporting Evidence & Limitations

- `ledger.py` reproduces every integer, probability, memory bound, and the exact pure-`Fraction` log2 enclosure directly from `p256_arith.s` and `p256_kernels.s`.
- `experiment.py` (stdlib-only, `python3 -I` compatible) verifies full-width NIST P-256 Montgomery arithmetic, dual-pair $x$-coordinate formulas, batch inversion, `p256_hash_fp3` Horner evaluation, exhaustive toy-prime 3-wise independence, and exact small-curve 2D dual-pair BSGS recovery (including identity, $\Delta x = 0$, and wave early stopping).
- **Limitations**: This is an analytic classical construction requiring exponential cluster memory ($2^{133.22}$ bytes across $2^{72}$ nodes, $2^{61.22}$ bytes/node) and is not a practical break of NIST P-256. Small-scale experiments validate exact algebraic and algorithmic invariants at their stated scale, not a full-size execution.
