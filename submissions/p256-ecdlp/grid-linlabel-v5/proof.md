# P-256 ECDLP: Unconditional 2D-Grid Paired Linearized-Label Search on Baseline Scalar AArch64 (`time_log2 <= 124.998353`)

## 1. Target, Cost Model, and Scope of Claim

- **Target group**: NIST P-256 (`secp256r1`), prime-order subgroup $E(\mathbb{F}_p)$ of order $r$ with cofactor $1$ and $a = -3 \pmod p$, using the exact constants in `tracks/p256-ecdlp/target-profile.json`:
  - $p = \texttt{0xFFFFFFFF00000001000000000000000000000000FFFFFFFFFFFFFFFFFFFFFFFF}$
  - $r = \texttt{0xFFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551}$
  - $b = \texttt{0x5AC635D8AA3A93E7B3EBBD55769886BC651D06B0CC53B0F63BCE3C3E27D2604B}$
  - $P = (G_x, G_y)$ with $G_x = \texttt{0x6B17D1F2E12C4247F8BCE6E563A440F277037D812DEB33A0F4A13945D898C296}$, $G_y = \texttt{0x4FE342E2FE1A7F9B8EE7EB4A7C0F9E162BCE33576B315ECECBB6406837BF51F5}$.
- **Problem**: Given a single cold challenge $Q = [x]P$ with $x \in [0, r)$ uniform (including $Q = \mathcal{O} \implies x = 0$), recover $x$ with probability at least $0.39$ over uniform challenges and fresh algorithm coins, with zero amortization across targets and zero uncharged advice.
- **Cost basis (`classical-group-work-v2`)**: $W = R / C$ where $C = 1{,}000$ baseline 64-bit scalar ARMv8-A instruction equivalents per unit (not a measured P-256 point-addition cost). All arithmetic, memory loads/stores, addressing, routing/relay/home insertion, hash-chain traversal, bounded scalar sampling, preprocessing, candidate resolution, verification, barrier, and run-gate instructions are charged explicitly. Only pure baseline 64-bit integer scalar ARMv8-A instructions (`-fno-tree-vectorize -mgeneral-regs-only`, registers `x0`–`x17`, `x19`–`x30`, `sp`) are used; no SIMD/NEON, SVE, LSE, LS64, `DC ZVA`, or giant lookup tables are used.
- **Disclosed model premises and zero random-walk heuristics**:
  1. **Zero cryptanalytic/random-walk heuristics**: No pseudorandom walk or Teske/$H_T$ heuristic is used. All collision-rate, stopping-time, cap-overflow, and expected-work bounds are proved **unconditionally** via fixed-$s$ Arratia–Goldstein–Gordon Chen–Stein Poisson approximation ($b_3(s) \equiv 0$ identically), single-pair union bounds without "first-collision" conditioning, pairwise-independence Chebyshev and truncated-Bernoulli Chernoff bounds, exact Montgomery sign-negation pairing, and Plancherel + Weil–Bombieri $L^2$ bounds over an explicit runtime uniform shift $s \in \mathbb{F}_p$.
  2. **Machine model**: A $2^{37} \times 2^{37}$ 2D mesh of $N_{\text{nodes}} = 2^{74}$ homogeneous 64-bit ARMv8-A scalar nodes, each with strictly $< 2^{63}$ bytes of natively 64-bit-addressable local RAM (`5,190,961,521,605,214,208` bytes, strictly $< 2^{62.170708}$ B) and blocking row/column message ports where every packet write, 2-hop relay forward, and home-node read/insert is executed and charged in verified ARMv8-A instructions.
  3. **Expected work with 64-bit run gate and finite deterministic worst-case cap across all paths**: The primary claimed score $\log_2(\mathbb{E}[W_{\text{total}}]) \le \frac{124998353}{1000000} = 124.998353$ is an **expected** total computation bound using a 64-bit coin-flip gate ($K_{\text{gate}} = 7{,}194{,}869{,}684{,}287{,}485{,}123$, $p_{\text{gate}} = K_{\text{gate}} / 2^{64} \approx 0.390034667$, drawn as a single raw 64-bit word with zero retries). The gate cost ($64 \cdot N_{\text{nodes}}$ instructions) is charged on **every** run; closed gates return $\bot$ and count as failures in the overall success probability $p_{\text{overall}} = p_{\text{gate}} \cdot p_{\text{run}} \ge 0.390001 > 0.39$. Every scalar draw in $[0, p)$, $[0, r)$, or $[1, r-1]$ uses **bounded rejection sampling with deterministic cap $T_{\text{rej}} = 16$** raw 256-bit uniform words and an explicit abort branch (zero unbounded retry loops anywhere in the algorithm). Every disclosed upper bound uses strict upward rounding (`ceil` at $10^{-6}$, asserted against exact values in `experiment.py`): opened-run expected cost $\le 2^{126.356679}$ units, strict deterministic per-run worst-case cap across all execution paths $\le 2^{130.908119}$ units, preprocessing $\le 2^{119.204159}$ units (included in total work), peak per-node memory $\le 2^{62.170708}$ B, and peak cluster memory $\le 2^{136.170708}$ B.
- **Evidence scope**: `experiment.py` deterministically constructs and simulates exact byte-for-byte `grid_kernels_p256.s` (SHA-256 `bd032f4878eccfca6ae67b3ed137d4bbf1a44520516b19a5c53b7f8c3c2bbd35`), verifies bit-exact shifted P-256 paired labels, edge cases (`dx == 0`, `REC_MAX` clamp, `CHAIN_CAP = 64` truncation, bounded $T_{\text{rej}} = 16$ scalar sampling, zero-retry `SampleFinitePoint()`, dual-sign mod-$r$ recovery, 512-bit Barrett quotient, and exact Montgomery sign-pairing), executes 40 end-to-end 4×4 mesh trials on $E/\mathbb{F}_{10007}$ ($r = 10193$), and evaluates the exact rational cost ledger with upward-ceiling assertions. It does not execute a full-scale P-256 attack, and this submission makes no claim of a practical break of P-256.

---

## 2. Algorithm Specification

### 2.1 Global Parameters and 2D Mesh Layout

| Parameter | Value | Role |
| --- | ---: | --- |
| $N_{\text{nodes}}$ | $2^{74}$ ($2^{37} \times 2^{37}$ mesh) | 74-bit node ID $\text{nid} = (\text{row} \ll 37) \mid \text{col}$ |
| $G$ | $16{,}384 = 2^{14}$ | Independent fixed points $X_{n,a}$ per node |
| $R_{\text{grp}}$ | $16{,}384 = 2^{14}$ | Bulk-synchronous early-stopping rounds |
| $L_{\text{grp}}$ | $103{,}421{,}800$ ($< 2^{27}$) | $Y$-steps per node per round ($L_{\text{total}} = R_{\text{grp}} L_{\text{grp}} \approx 1.694 \times 10^{12}$) |
| $\Delta N$ | $N_{\text{nodes}} \cdot 2 G L_{\text{grp}} \approx 6.401 \times 10^{34}$ | Leaves generated per round across cluster |
| $N_{\max}$ | $R_{\text{grp}} \cdot \Delta N \approx 1.049 \times 10^{39}$ | Deterministic maximum leaves per opened run ($\lambda_{\max} \approx 9.500$) |
| $HB$ | $56$ | $2^{56}$ 8-byte bucket heads per node ($2^{130}$ buckets total) |
| $\text{REC\_MAX}$ | $2^{57}$ | Max 32-byte home records per node ($4\text{ EiB}$) |
| $\text{RELAY\_MAX}$ | $2^{46}$ | Max 40-byte relay entries per node per round ($2.5\text{ PiB}$) |
| $\text{CHAIN\_CAP}$ | $64$ | Deterministic max hash-chain probes per arriving leaf |
| $\text{CAND\_CAP}$ | $2^{26} = 67{,}108{,}864$ | Deterministic max cross-node candidate pairs per node per round ($1\text{ GiB}$) |
| $T_{\text{rej}}$ | $16$ | Deterministic max 256-bit attempts per bounded scalar rejection draw |
| $K_{\text{gate}}$ | $7{,}194{,}869{,}684{,}287{,}485{,}123$ | Minimal 64-bit run gate ($p_{\text{gate}} = K_{\text{gate}} / 2^{64} \approx 0.390034667$) |

### 2.2 Run Gate, Bounded Scalar Sampling, and Zero-Retry Setup

1. **Run gate (charged on every run)**: The coordinator draws one raw uniform 64-bit word $U_{\text{gate}} \in [0, 2^{64})$. If $U_{\text{gate}} \ge K_{\text{gate}}$, it halts immediately and outputs $\bot$ (counted as failure; $64 \cdot N_{\text{nodes}}$ instructions charged on every run).
2. **Input validation and special cases**: Validate $Q \in E(\mathbb{F}_p)$. If $Q = \mathcal{O}$ output $0$; if $Q = P$ output $1$; if $Q = -P$ output $r - 1$. Otherwise $PQ = P + Q \ne \mathcal{O}$ is finite and computed once.
3. **Bounded $T_{\text{rej}} = 16$ scalar rejection sampling (strictly finite across all paths)**: To draw a uniform integer in a target range $[\ell, \ell + M)$ with $M \in \{p, r, r - 1\}$:
   - Execute a fixed loop of at most $T_{\text{rej}} = 16$ iterations. In iteration $t \in \{1, \dots, 16\}$, draw four raw uniform 64-bit words forming $w_t \in [0, 2^{256})$. If $w_t < M$, accept and return $\ell + w_t$.
   - If all 16 tries satisfy $w_t \ge M$, set `rej_abort = 1`, broadcast abort over the 74-stage mesh tree, and halt with $\bot$.
   - **Exactness and independence of the accepted draw**: Conditioned on accepting on attempt $t^* \in \{1, \dots, 16\}$, $w_{t^*}$ is conditionally uniform on $[0, M)$ identically for every $t^*$; therefore the accepted scalar is **exactly uniform** on $[\ell, \ell + M)$ and **statistically independent** of the abort event $A_{\text{rej}} = \{\forall t \le 16,\; w_t \ge M\}$.
   - **Global abort bound**: Since $r - 1 \le M < 2^{256}$ and $\rho_{\max} := (2^{256} - (r - 1)) / 2^{256} < 2^{-31}$, each draw fails with probability $\le \rho_{\max}^{16} < 2^{-496}$. Across all $N_{\text{nodes}}(2 G + 2) + 1 \approx 2^{89.01}$ scalar draws in the entire cluster, $\delta_{\text{rej}} \le (N_{\text{nodes}}(2G+2)+1)\rho_{\max}^{16} < 2^{-406}$. Worst-case sampling cost per node is at most $(2G+2) \cdot 16 \cdot 25 \approx 1.31 \times 10^7$ instructions, well inside our charged $5 \times 10^{11}$ insts/node setup budget.
4. **Random shift broadcast**: The coordinator draws $s \in [0, p)$ via bounded rejection ($T_{\text{rej}} = 16$) and broadcasts $(Q, PQ, s)$ down the 74-stage binary tree.
5. **Zero-retry `SampleFinitePoint()` (all-path bounded)**:
   - Draw $u \in [0, r)$ and $v \in [0, r)$ **once** each via bounded rejection ($T_{\text{rej}} = 16$).
   - Compute $R = [u]P + [v]Q$ via 256-step Shamir's trick using precomputed $P, Q, PQ$.
   - If $R = \mathcal{O}$ and $v \ne 0$: compute $x = (-u) v^{-1} \bmod r$, verify $[x]P = Q$, broadcast halt, and output $x$ (early success).
   - If $R = \mathcal{O}$ and $v = 0$: broadcast abort and halt with $\bot$ (probability $1/r^2$ per call; globally $\delta_{v0} = N_{\text{nodes}} G / r^2 < 2^{-423}$).
   - **Exact conditional uniformity**: Because every finite point $R_0 \in E(\mathbb{F}_p) \setminus \{\mathcal{O}\}$ has exactly $r$ preimages $(u, v) \in [0, r)^2$ satisfying $[u]P + [v]Q = R_0$ (one for each $v \in [0, r)$), conditioned on the initialization-clean event $E_{\text{init}}$ (no rejection abort and no $R = \mathcal{O}$ hit across all $N_{\text{nodes}} G$ calls), every $X_{n,a}$ is **exactly independent uniform** on $E(\mathbb{F}_p) \setminus \{\mathcal{O}\}$, every $(c_{n,0}, s_n)$ is **exactly independent uniform** on $[1, r-1]^2$, and $s$ is **exactly uniform** on $\mathbb{F}_p$. Moreover, any $R = \mathcal{O}, v \ne 0$ hit strictly increases success probability and terminates at work $\le \text{inst\_preproc} < \mathbb{E}[\text{work} \mid E_{\text{init}}]$. Thus $\Pr[\text{fail}] \le \delta_{\text{global}} + \Pr[\text{fail} \mid E_{\text{init}}]$ and $\mathbb{E}[\text{work}] \le \mathbb{E}[\text{work} \mid E_{\text{init}}]$ with $\delta_{\text{global}} = \delta_{\text{rej}} + \delta_{v0} \approx 6.93 \times 10^{-128}$.
6. **Per-node initialization**: Each node $n$ zeroes `ht_heads[2^56]` via `grid_zero_heads` ($0.5625$ insts/head), constructs $G = 16{,}384$ independent points $X_{n,a}$ via `SampleFinitePoint()` populating `x_table[a]` (224 B each), draws $(c_{n,0}, s_n) \in [1, r-1]^2$ via bounded rejection ($T_{\text{rej}} = 16$), initializes 256 consecutive starting points $Y_{n,m} = [c_{n,0} + m s_n]P$ ($m = 0, \dots, 255$) stepped in parallel by $S_{n,256} = [256 s_n]P$ via 256-lane Montgomery batch affine addition (producing the exact progression $Y_{n,u} = [c_{n,0} + u s_n]P$), and zeroes `exc_flags[G]` ($128\text{ KiB}$) once.

### 2.3 Paired Linearized 167-Bit Shifted Fractional Labels

For finite $X = (x_X, y_X)$ and $Y = (x_Y, y_Y)$ with $dx = x_Y - x_X \ne 0 \pmod p$, let $i = dx^{-1} \bmod p$ and $w = i^2 \bmod p$. Both $X + Y$ and $X - Y$ share the single inversion $i$:
$$x(X \pm Y) + s \equiv \underbrace{(s - x_Y) - x_X + (y_Y^2 + y_X^2) w}_{M(X, Y)} \;\mp\; \underbrace{(2 y_Y)(y_X w)}_{D(X, Y)} \pmod p.$$
For any residue $c \in [0, p-1]$, define $g_k(c) = \lfloor ((c \cdot 2^{64k} \bmod p) \cdot 2^{256}) / p \rfloor$ ($k = 0, 1, 2, 3$), and for any 4-limb integer $u = \sum_{k=0}^3 u_k 2^{64k} \in [0, 2^{256}-1]$ (including semi-reduced $[p, 2^{256}-1]$), define $\mathrm{Lab}_{192}(u; g) = \sum_{k=0}^3 \lfloor u_k g_k / 2^{64} \rfloor \pmod{2^{192}}$. In Montgomery form ($R = 2^{256} \bmod p$), `grid_pair_step_p256` computes $w_m = dx^{-2} R \bmod p$ and $z_m = y_X dx^{-2} R \bmod p$, fuses $g_S[k] = (g_k(y_Y^2 R^{-1}) + g_k(y_X^2 R^{-1})) \bmod 2^{256}$ on the fly inside a single 77-instruction loop, and forms:
$$M_{192} = \big(\mathrm{Lab}_{192}(w_m; g_S) + T_{192}(-x_X) + T_{192}(s - x_Y)\big) \bmod 2^{192}, \qquad D_{192} = \mathrm{Lab}_{192}(z_m; g(2 y_Y R^{-1})),$$
$$L_+ = (M_{192} - D_{192}) \bmod 2^{192}, \qquad L_- = (M_{192} + D_{192}) \bmod 2^{192}.$$

**Lemma 1 (Exact `[-21, +8]` ULP Worst-Case Error Bound).** *For all finite $X, Y \in E(\mathbb{F}_p)$ with $x_X \ne x_Y$, all shifts $s \in \mathbb{F}_p$, and all semi-reduced inputs $w_m, z_m \in [0, 2^{256}-1]$, let $E_\pm = \lfloor ((x(X \pm Y) + s) \bmod p) 2^{192} / p \rfloor$. Then $(L_\pm - E_\pm) \bmod 2^{192} \in [-21, +8]$ (specifically $[-13, +8]$ for $X + Y$ and $[-21, 0]$ for $X - Y$).*

*Proof.* Each $g_k$ truncates by $< 2^{-256}$; summing $g_S[k] \bmod 2^{256}$ and multiplying by $w_{m,k} < 2^{64}$ incurs error in $(-2, 0]$ ULPs (units of $2^{-192}$) plus right-shift truncation in $(-1, 0]$ ULPs per limb, hence $(-12, 0]$ ULPs across 4 limbs (adding a multiple of $p$ to $w_m$ shifts $w_m / p \bmod 1$ by $0$). Adding $T_{192}(-x_X)$ and $T_{192}(s - x_Y)$ gives $e_M \in (-14, 0]$ ULPs; similarly $e_D \in (-8, 0]$ ULPs. Against $E_\pm$ (truncation $\epsilon_{\text{exp}} \in [0, 1)$), $\Delta_+ = e_M - e_D + \epsilon_{\text{exp}} \in (-14, +9) \cap \mathbb{Z} = [-13, +8]$ and $\Delta_- = e_M + e_D + \epsilon_{\text{exp}} \in (-22, +1) \cap \mathbb{Z} = [-21, 0]$. $\square$

Taking the top **167 bits** $\mathrm{Lab}_{167} = L_\pm \gg 25$ leaves a **25-bit guard band** (`L0[0..24]`): whenever $E_\pm \bmod 2^{25} \in [21, 2^{25} - 9]$, $\mathrm{Lab}_{167} = E_\pm \gg 25$ identically.

**Lemma 2 (Fixed-$s$ Deterministic Safe-Interior Bound, Zero Weil).** *For EVERY fixed shift $s \in \mathbb{F}_p$, let $S_{\text{good}}(s) = \{P \in E(\mathbb{F}_p) \setminus \{\mathcal{O}\} : \lfloor ((x(P)+s) \bmod p) 2^{192} / p \rfloor \bmod 2^{25} \in [21, 2^{25}-9]\}$. Then:*
$$\frac{|E(\mathbb{F}_p) \setminus S_{\text{good}}(s)|}{r - 1} < \eta_{\text{guard}} := \frac{61}{2^{25}} \approx 1.818 \times 10^{-6}.$$

*Proof.* Each of the 30 bad residues mod $2^{25}$ occurs in $2^{167}$ integers $q \in [0, 2^{192}-1]$, and each $q$ corresponds to at most $\lfloor p / 2^{192} \rfloor + 1$ values of $x \in \mathbb{F}_p$, yielding at most $30 \cdot 2^{167} (p/2^{192} + 1) = 30 p / 2^{25} + 30 \cdot 2^{167}$ bad $x$-coordinates. Because every $x \in \mathbb{F}_p$ has at most **2** curve points $(x, \pm y)$ on $E(\mathbb{F}_p)$, $|E(\mathbb{F}_p) \setminus S_{\text{good}}(s)| \le 60(\lfloor p / 2^{25} \rfloor + 1) + 60 \cdot 2^{167} < \frac{61}{2^{25}}(r - 1)$ (verified exactly in `experiment.py`). $\square$

### 2.4 Exact 32-Byte Packet, 2-Hop Routing, and Home-Record Bit Layout

The 167-bit label `(L2[63..0], L1[63..0], L0[63..25])` partitions into `dst_row` (`L2[27..63]`, 37b), `dst_col` (`(L2[0..26] << 10) | L1[54..63]`, 37b), `h_idx` (`(L1[0..53] << 2) | L0[62..63]`, 56b), and `K_rem` (`L0[25..61]`, 37b). Each emitted leaf writes a 32-byte packet `(w0, w1, w2, w3)` + 8-byte `dst_col`:
- `w0`: `dst_row` (`27..63`) `|` `X_idx` (`13..26`, 14b) `|` `sign` (`12`, 1b) `|` `src_nid_hi` (`2..11`, 10b) `|` `u_hi2` (`0..1`, 2b)
- `w1`: `L1` untouched (`0..53` = `h_idx[2..55]`)
- `w2`: `src_nid_lo` (`0..63`, 64b)
- `w3`: `h_idx[0..1]` (`62..63`, 2b) `|` `K_rem` (`25..61`, 37b) `|` `u_lo25` (`0..24`, 25b)

Each round $g \in \{0, \dots, R_{\text{grp}} - 1\}$ runs: (1) `grid_pair_step_p256` ($L_{\text{grp}}$ steps, skipping any `dx == 0` via `exc_flags` cleared on exit), sending packets to relay `(row, dst_col)`; (2) `grid_relay_step` (capped at `RELAY_MAX`), forwarding to home `(dst_row, col)`; (3) `grid_home_step` (clamping `in_count` to `REC_MAX - rec_cur`), inserting 32-byte record `[next_idx, w3, src_nid_lo, w0]`, walking up to `CHAIN_CAP = 64` prior records comparing `w3 >> 25` (exact 37-bit `K_rem` check because `w3[62..63]` is part of `h_idx` and thus identical across every entry in the bucket), logging cross-node matches into `cand_buf[CAND_CAP]`, and recording `round_end_idx[g] = rec_cur` ($128\text{ KiB}$); (4) candidate resolution (14-step binary search in `round_end_idx`, 2-hop source query, dual-sign mod-$r$ inversion, `[x]P == Q` verification) and a 74-stage binary-tree OR-barrier halting immediately on recovery.

---

## 3. Unconditional Success Probability Proof (Fixed-$s$, Zero First-Collision Conditioning)

All analysis in Section 3 conditions on the initialization-clean event $E_{\text{init}}$ (probability $\ge 1 - \delta_{\text{global}}$ excluding helpful early solves) and on **an arbitrary fixed shift $s \in \mathbb{F}_p$**. Because every bound below holds uniformly for **every** fixed $s \in \mathbb{F}_p$, it holds unconditionally after averaging over $s$.

### 3.1 Fixed-$s$ Arratia–Goldstein–Gordon Chen–Stein Bound ($b_3(s) \equiv 0$)

For $1 \le g \le R_{\text{grp}}$, let $\mathcal{I}_g$ be all unordered cross-node incidence pairs $e = \{\alpha_1, \alpha_2\}$ ($n_1 < n_2$) generated in rounds $0, \dots, g - 1$ ($N_g = g \cdot \Delta N$ leaves total). For fixed $s \in \mathbb{F}_p$, define $J_e(s) = \mathbf{1}[P_{\alpha_1} = \pm P_{\alpha_2} \text{ and } P_{\alpha_1} \in S_{\text{good}}(s)]$ and $W_g(s) = \sum_{e \in \mathcal{I}_g} J_e(s)$.

Because $s$ is **fixed**, $S_{\text{good}}(s)$ is a fixed deterministic subset of $E(\mathbb{F}_p) \setminus \{\mathcal{O}\}$, and $J_e(s)$ depends **exclusively** on the independent local randomness of nodes $n_1$ and $n_2$. Let $B_e \subset \mathcal{I}_g$ be all pairs sharing at least one node with $\{n_1, n_2\}$. Then for every $e' \notin B_e$, $J_e(s)$ and $J_{e'}(s)$ depend on disjoint node sets and are **strictly mutually independent** conditioned on $s$: **$b_3(s) \equiv 0$ identically for every $s \in \mathbb{F}_p$**.

- **Exact mean lower bound**: For $n_1 < n_2$, $P_{\alpha_1}$ and $P_{\alpha_2}$ are independent uniform on $E(\mathbb{F}_p) \setminus \{\mathcal{O}\}$ (given $E_{\text{init}}$), so $\Pr[J_e(s) = 1 \mid s] = \frac{2 |S_{\text{good}}(s)|}{(r - 1)^2} \ge \frac{2(1 - \eta_{\text{guard}})}{r}$ by Lemma 2. Summing over $|\mathcal{I}_g| = \binom{N_{\text{nodes}}}{2} (2 G g L_{\text{grp}})^2$:
  $$\lambda_g(s) = \mathbb{E}[W_g(s) \mid s] \ge \lambda_g := \frac{N_g^2}{r} (1 - \eta_{\text{guard}})\left(1 - \frac{1}{N_{\text{nodes}}}\right), \qquad \lambda_{\max} = \lambda_{R_{\text{grp}}} \approx 9.500000.$$
- **Bounding $b_1(s)$ and $b_2(s)$**: Each $e \in \mathcal{I}_g$ has at most $2 N_g^2 / N_{\text{nodes}}$ neighbors in $B_e$, giving $b_1(s) \le 4 \lambda_g(s)^2 / N_{\text{nodes}}$. For any $e' \in B_e \setminus \{e\}$: (a) if $e'$ shares one node with $e$, conditioning on that node makes $J_e(s)$ and $J_{e'}(s)$ independent with joint probability $\le (2/(r-1))^2$; (b) if $e'$ shares both nodes with $e$ and uses a distinct $X$-lane, independence of $X$-points gives $\le (2/(r-1))^2$; (c) if $e'$ shares both nodes and both $X$-lanes with $(u_1', \sigma_1', u_2', \sigma_2') \ne (u_1, \sigma_1, u_2, \sigma_2)$, eliminating $X_{n_1, a_1}, X_{n_2, a_2}$ yields a non-trivial linear equation in the independent uniform $(c_{n_1,0}, s_{n_1}, c_{n_2,0}, s_{n_2})$, holding with conditional probability $\le 2/(r-1)$, hence joint probability $\le 4/(r-1)^2$. Thus:
  $$\epsilon_{\text{CS}} := \frac{8 \lambda_{\max}^2}{N_{\text{nodes}}} \cdot \frac{r}{r - 1} \approx 3.82 \times 10^{-20}, \qquad \Pr[W_g(s) = 0 \mid s] \le e^{-\lambda_g} + \epsilon_{\text{CS}} \quad (\forall s \in \mathbb{F}_p).$$
  The identical fixed-$s$-free argument for exact collisions $W_g^{\text{exact}} = \sum_{e \in \mathcal{I}_g} \mathbf{1}[P_{\alpha_1} = \pm P_{\alpha_2}]$ (and its 2-lane-removed version $W_g^{\text{exact}, -(A,B)}$) gives $\Pr[E_g^{\text{exact}}] \le e^{-\lambda_g^{\text{exact}}} + \epsilon_{\text{CS}}$ and $\Pr[E_g^{\text{exact}, -(A,B)}] \le e^{-\lambda_g^{\text{exact},(-2)}} + \epsilon_{\text{CS}}$.

### 3.2 Arbitrary-Pair Union Bound for Caps (Zero First-Collision Conditioning, Zero Weil)

To avoid any conditioning on being the *first* collision, define for every fixed $e = \{\alpha_1, \alpha_2\} \in \mathcal{I}_{R_{\text{grp}}}$ (with $\alpha_1$ arriving in round $g_1$ via relay $r_1$, $\alpha_2$ in round $g_2 \ge g_1$ via relay $r_2$, landing at home $h_e$ in bucket $b_e$) the failure indicator:
$$F_e(s) := \mathbf{1}\big[\,J_e(s) = 1 \;\text{ and }\; e \text{ fails to recover } x\,\big], \qquad B_{R_{\text{grp}}}(s) := \mathbf{1}\big[\exists\, e \in \mathcal{I}_{R_{\text{grp}}} : F_e(s) = 1\big].$$
**Deterministic inclusion**: If the algorithm has not recovered $x$ after round $g - 1$ (event $E_g$), then either $W_g(s) = 0$, or $W_g(s) \ge 1$ and every safe-interior collision in $\mathcal{I}_g$ failed, which implies $B_{R_{\text{grp}}}(s) = 1$:
$$\mathbf{1}_{E_g}(\omega, s) \le \mathbf{1}[W_g(s) = 0] + \mathbf{1}[B_{R_{\text{grp}}}(s) = 1], \qquad \Pr[B_{R_{\text{grp}}}(s) = 1 \mid s] \le \sum_{e \in \mathcal{I}_{R_{\text{grp}}}} \Pr[J_e(s) = 1 \mid s] \cdot \Pr[\text{fail}(e) \mid J_e(s) = 1, s].$$
Critically, conditioning **solely** on the single-pair event $\{J_e(s) = 1, s\}$ places **zero** restriction on earlier collisions anywhere in the mesh: all $N_{\text{nodes}} - 2$ nodes $n \notin \{n_1, n_2\}$ remain **strictly independent** of $\{J_e(s) = 1, s\}$ with their exact unconditioned product distribution, and the $2(G - 1)$ other lanes $a \ne a_i$ on $n_1, n_2$ remain conditionally independent given $(Y_{n_1}, Y_{n_2})$ with uniform $X_{n_i, a}$.

**Key pairwise-independence bijection on any unconditioned node $n \notin \{n_1, n_2\}$**:
- For any $u \ne u'$ in $[0, L_{\text{total}})$ ($L_{\text{total}} \ll r$), $\det \begin{pmatrix} 1 & u \\ 1 & u' \end{pmatrix} = u' - u \not\equiv 0 \pmod r$, so $(c_{n,0}, s_n) \mapsto (c_{n,0} + u s_n,\; c_{n,0} + u' s_n) \pmod r$ is a bijection on $\mathbb{Z}_r^2$.
- For $u = u'$ and $\sigma' = -\sigma$, because $r$ is **odd**, $(X_{n,a}, Y_{n,u}) \mapsto (X_{n,a} + Y_{n,u},\; X_{n,a} - Y_{n,u})$ is a bijection on $E(\mathbb{F}_p)^2$.
- Hence for **every** subset $T \subset E(\mathbb{F}_p) \setminus \{\mathcal{O}\}$ of probability $p_T$ and **every** distinct pair $(u, \sigma) \ne (u', \sigma')$ on any free lane $(n, a)$ ($n \notin \{n_1, n_2\}$), $\Pr[X_{n,a} + \sigma Y_{n,u} \in T \text{ and } X_{n,a} + \sigma' Y_{n,u'} \in T] \le \left(\frac{r}{r-1}\right)^2 p_T^2$, giving $\operatorname{Var}(Z_{n,a}(T)) \le 2 \mathbb{E}[Z_{n,a}(T)] + \frac{3}{r}(2 L p_T)^2$. Distinct lanes $a \ne a'$ on the same node have independent $X_{n,a}, X_{n,a'}$ and constant conditional expectation given $Y_n$, hence negligible covariance.

Applying the trivial deterministic pointwise bound `#y <= 2` per `x` (zero Weil bound needed for ANY cap!) to every single fixed pair $e$ conditioned ONLY on $\{J_e(s) = 1, s\}$:
1. **Relay overflow ($\delta_{\text{relay}}$)**: Every column has $q_{\text{col}}(s) \le 2 / 2^{37}$, so free-node mean is $\mu_{\text{relay}} \le 4 G L_{\text{grp}}$. The $2^{37} - 2$ free nodes contribute variance $\le 2 \mu_{\text{relay}} + 1$; the $2(G-1)$ free lanes on $n_1, n_2$ (bounded deterministically by $Z_{n,a} \le 2 L_{\text{grp}}$) contribute at most $\frac{16 G L_{\text{grp}}^2}{2^{37}}$; the 2 witness lanes contribute deterministically $\le 4 L_{\text{grp}}$. By Chebyshev across both relays $r_1, r_2$:
   $$\delta_{\text{relay}} \le \frac{2\big(2 \mu_{\text{relay}} + 16 G L_{\text{grp}}^2 / 2^{37} + 1\big)}{(\text{RELAY\_MAX} - \mu_{\text{relay}} - 4 L_{\text{grp}})^2} \approx \mathbf{6.71 \times 10^{-15}}.$$
2. **Home overflow ($\delta_{\text{home}}$, `REC_MAX = 2^57`)**: Every home node has $q_{h_e}(s) \le 2 / 2^{74}$, so $\mu_{\text{home}} \le 4 G L_{\text{total}}$. Summing free-node variance ($\le 2\mu_{\text{home}} + 1$) and the $2(G-1)$ lanes on $n_1, n_2$ ($\le 16 G L_{\text{total}}^2 / 2^{74}$), with deterministic witness-lane margin $4 L_{\text{total}}$:
   $$\delta_{\text{home}} \le \frac{2 \mu_{\text{home}} + 16 G L_{\text{total}}^2 / 2^{74} + 1}{(\text{REC\_MAX} - \mu_{\text{home}} - 4 L_{\text{total}})^2} \approx \mathbf{2.03 \times 10^{-16}}.$$
3. **Bucket chain overflow ($\delta_{\text{chain}}$, `CHAIN_CAP = 64`)**: Every 130-bit bucket $b_e$ has $q_{b_e}(s) \le 2 / 2^{130}$.
   - On the two witness nodes $n_1, n_2$: at $(u_1, u_2)$ there are at most 4 leaves; for all other steps on $(n_1, a_1), (n_2, a_2)$ ($S_{n_i}$ remains uniform independent of $Y_{n_i, u_i}$) and all $2(G-1)$ other lanes on $n_1, n_2$, Markov's inequality gives $\Pr[\text{any extra hit on } n_1, n_2] \le 2 G \cdot 4 L_{\text{total}} / 2^{130} \approx 1.63 \times 10^{-22}$.
   - On all free nodes $n \notin \{n_1, n_2\}$: by the exact pairwise-independence bijections above, each free lane satisfies $\Pr[Z_{n,a,b_e} \ge 2] \le \mathbb{E}[\binom{Z_{n,a,b_e}}{2}] \le \binom{2 L_{\text{total}}}{2} \cdot \frac{5}{2^{260}}$, so by union bound over all $N_{\text{nodes}} G$ lanes, $\Pr[\exists (n,a) \text{ free} : Z_{n,a,b_e} \ge 2] < 2^{-86}$.
   - On the truncated independent Bernoulli variables $\tilde{Z}_{n,a} = \min(Z_{n,a,b_e}, 1) \in \{0, 1\}$ (mutually independent given all $Y_n$, with sum mean $\mu_{\text{bkt}} \le 2 N_{\max} / 2^{130} \approx 1.54$), the multiplicative Chernoff bound at $60 = \text{CHAIN\_CAP} - 4$ gives $\Pr[\sum \tilde{Z}_{n,a} \ge 60] \le (e \cdot \mu_{\text{bkt}} / 60)^{60} \approx 4.35 \times 10^{-70}$.
   - Combining all three gives $\delta_{\text{chain}} \le \mathbf{1.63 \times 10^{-22}}$.
4. **Candidate list overflow ($\delta_{\text{cand}}$, `CAND_CAP = 2^26`)**: Inside home $h_e$, every 167-bit sub-interval has $q_k(s) \le 2 / 2^{167}$ and $\sum_{k \in h_e} q_k(s) = q_{h_e}(s) \le 2 / 2^{74}$, so $\sum_{k \in h_e} q_k(s)^2 \le 4 / 2^{241}$. Including free-vs-witness ($\le 0.005$) and witness-vs-witness ($\le 4 + 10^{-28}$) pairs, expected candidates in round $g_2$ at $h_e$ is $\le \frac{4 (2 G L_{\text{total}})(2 G L_{\text{grp}})}{2^{93}} + 5 \approx 81.1$; Markov gives $\delta_{\text{cand}} \le 81.1 / 2^{26} \approx \mathbf{1.21 \times 10^{-6}}$.
5. **Pair misc ($\delta_{\text{pair,misc}} \le 6 / r$)**: Witness `dx == 0` or zero recovery denominator ($v_1 = \pm v_2$).

Summing $\delta_{\text{pair}} = \delta_{\text{relay}} + \delta_{\text{home}} + \delta_{\text{chain}} + \delta_{\text{cand}} + 6/r$ and multiplying by $\lambda_{\max}$ (plus $\epsilon_{\text{CS}}$ and $\delta_{\text{global}}$) yields:
$$\delta_{\text{bad}} = \epsilon_{\text{CS}} + \lambda_{\max} \delta_{\text{pair}} + \delta_{\text{global}} \le 1.147 \times 10^{-5}, \qquad p_{\text{run}} \ge 1 - e^{-\lambda_{\max}} - \delta_{\text{bad}} \ge \mathbf{0.999913}.$$
With minimal 64-bit gate $K_{\text{gate}} = 7{,}194{,}869{,}684{,}287{,}485{,}123$ ($p_{\text{gate}} \approx 0.390034667$), overall success probability is unconditionally:
$$p_{\text{overall}} = p_{\text{gate}} \cdot p_{\text{run}} \ge \mathbf{0.390001} > 0.39.$$

---

## 4. Verified Baseline ARMv8-A Assembly and Unconditional Expected-Work Theorems

### 4.1 Verified Kernel Instruction Counts (`grid_kernels_p256.s`)

`grid_kernels_p256.s` (SHA-256 `bd032f4878eccfca6ae67b3ed137d4bbf1a44520516b19a5c53b7f8c3c2bbd35`, 2,064 static instructions, pure baseline ARMv8-A scalar opcodes, zero `x18`/SIMD/LSE/LS64/`DC ZVA`) exports four kernels verified by `ScalarAArch64Sim` in `experiment.py`:
1. **`grid_pair_step_p256`**: 7-inst shifted-register Montgomery reduction (28 insts), 63-inst `_mul_4x4`, 44-inst `_sqr_4x4`, 5/9-inst `b.cc` reduction (`adds #1 == subs -1`) and `b.cs` subtraction (`subs #1 == adds -1`), giving deterministic worst-case `fp_mul_256` = 100 insts and `fp_sqr_256` = 81 insts; pins `x_Y[0..3]` in forward sweep, fuses `Lab_fused` (77 insts), `z = y_X * w`, `Lab_single` (53 insts), and `bfi` in-place emit (7/8 insts). Exact deterministic worst-case count:
   $$Ir_{\text{wc}}(4) = 24{,}938, \quad Ir_{\text{wc}}(8) = 27{,}662, \quad Ir_{\text{wc}}(12) = 30{,}386 \implies Ir_{\text{wc}}(G) = 22{,}214 + 681 \cdot G.$$
   (Dynamic simulated traces are strictly lower: $24{,}170,\; 26{,}798,\; 29{,}498$.)
2. **`grid_relay_step`** ($16\times$ unrolled): $98 / 16 = \mathbf{6.125}$ insts/leaf (`+ 8` const).
3. **`grid_home_step`** ($16\times$ unrolled, `HB = 56`, `REC_MAX` clamp at entry, `CHAIN_CAP = 64`): $162 / 16 = \mathbf{10.125}$ insts/leaf empty (`+ 38` const), `5` walk setup, `8` walk step, $\le +12$ on `K_rem` match.
4. **`grid_zero_heads`** ($16\times$ unrolled `stp xzr, xzr`): $18 / 32 = \mathbf{0.5625}$ insts/head.
5. **Per-$Y$-step overhead (`inst_y_overhead = 4,500`)**: 256-lane Montgomery batch affine addition ($\approx 720$ insts/lane) + $y_Y^2, 2y_Y, s - x_Y$ ($103$ insts) + 9 exact 512-bit Barrett quotients via $M_p = \lfloor 2^{512}/p \rfloor$ ($\approx 1{,}845$ insts, verified exact on 200 residues in `experiment.py`); total $\approx 2{,}668$ insts, conservatively charged at `4,500` insts.

### 4.2 Residual-Event Decomposition and Two Unconditional Expected-Work Theorems

Define $G_{\text{miss}}(\omega, s) := \mathbf{1}[\exists e \in \mathcal{I}_{R_{\text{grp}}} : P_{\alpha_1} = \pm P_{\alpha_2} \text{ and } P_{\alpha_1} \notin S_{\text{good}}(s)]$. By linearity of expectation and Lemma 2 (zero first-collision conditioning!), $\Pr[G_{\text{miss}} \mid s] \le \lambda_{\max}^{\text{exact}} \cdot \eta_{\text{guard}}$ for every $s \in \mathbb{F}_p$. Setting $B_{\text{all}} := G_{\text{miss}} \cup B_{R_{\text{grp}}} \cup A_{\text{global}}$, we have the **deterministic pointwise inclusion** for every $(\omega, s)$ and every round $g$:
$$\mathbf{1}_{E_g}(\omega, s) \le \mathbf{1}_{E_g^{\text{exact}}}(\omega) + \mathbf{1}_{B_{\text{all}}}(\omega, s), \qquad \Pr[B_{\text{all}} \mid s] \le \delta_{\text{bad,all}} := \epsilon_{\text{CS}} + \lambda_{\max}^{\text{exact}}(\eta_{\text{guard}} + \delta_{\text{pair}}) + \delta_{\text{global}} \le 2.874 \times 10^{-5}.$$

**Theorem 1 (Exact `z = y_X * w` Sign-Pairing Bound).** *For every canonical $y_m \in [1, p-1]$ and every $w \in [1, 2^{256}-1]$, the pre-reduction Montgomery sums $S(y_m, w) = (y_m w + m_+ p)/2^{256}$ and $S(p - y_m, w) = ((p - y_m)w + m_- p)/2^{256}$ satisfy $m_+ + m_- \equiv -w \pmod{2^{256}}$, hence $m_+ + m_- \in \{2^{256}-w, 2\cdot 2^{256}-w\}$ and $S(y_m, w) + S(p - y_m, w) \in \{p, 2p\} < 2 \cdot 2^{256}$, so $\mathbf{1}[S(y_m, w) \ge 2^{256}] + \mathbf{1}[S(p - y_m, w) \ge 2^{256}] \le 1$ deterministically.*

Because the measure-preserving involution $\phi_{n,a}: X_{n,a} \mapsto -X_{n,a}$ fixes $x_{X_{n,a}}$ (hence $w$), negates $y_{X_{n,a},\text{mont}} \mapsto p - y_{X_{n,a},\text{mont}}$, and merely swaps $\{x(X_{n,a} + Y_{n,u}), x(X_{n,a} - Y_{n,u})\}$, it **identically preserves $E_g^{\text{exact}}(\omega)$** (which does not depend on $s$). Averaging over $\{\omega, \phi_{n,a}(\omega)\}$ yields $\mathbb{E}[\mathbf{1}_{E_g} \cdot 4 I_z] \le 2 \Pr[E_g^{\text{exact}}] + 4 \delta_{\text{bad,all}}$. Every other conditional branch in `grid_pair_step_p256` (`fp_sub_bcs`, `fp_sqr_256`, and all 3 batch-inversion `fp_mul_256` calls) is charged at its 100% deterministic worst-case (`9` insts).

**Theorem 2 (Exact Plancherel + Weil–Bombieri $L^2$ Bucket Occupancy over Random Shift $s$).** *Let $K = 2^{130}$ and let $q_b(s)$ be the probability that a uniform $P \in E(\mathbb{F}_p) \setminus \{\mathcal{O}\}$ maps into bucket $b$ under $\mathrm{Lab}_{167}((x(P) + s) \bmod p)$. Averaged over uniform $s \in \mathbb{F}_p$, $\mathbb{E}_s[\sum_{b=0}^{K-1} q_b(s)^2] \le (1 + 2^{-100})/2^{130} < (1 + 2^{-16})/2^{130}$.*

*Proof.* Writing $f(x) = \left(\frac{x^3 - 3x + b}{p}\right)$ and $N(I_b - s) = L_b + g_{L_b}(a_b - s)$ ($L_b \le \lceil p / K \rceil + 2$), averaging $N(I_b - s)^2$ over $s \in \mathbb{F}_p$ yields $L_b^2 + \frac{2 L_b^2 (r - 1 - p)}{p} + \frac{1}{p^2}\sum_{\xi=0}^{p-1} |\hat{f}(\xi)|^2 |\widehat{\mathbf{1}_{L_b}}(\xi)|^2$. By Hasse ($|r - 1 - p| \le 2\sqrt{p}$), Weil–Bombieri ($|\hat{f}(\xi)| \le 3\sqrt{p}$), and exact Plancherel ($\sum_\xi |\widehat{\mathbf{1}_{L_b}}(\xi)|^2 = p L_b$), this is $\le L_b^2(1 + 4/\sqrt{p}) + 9 L_b$. Summing over $b$ and dividing by $(r-1)^2$ gives $\le \frac{1}{K}(1 + 2^{-100})$. $\square$

For any leaf pair $(A, B)$ with $A$ arriving in round $g$ and $B$ stored in rounds $\le g$, removing the $\le 2$ lanes of $(A, B)$ yields $E_g^{\text{exact}, -(A,B)}(\omega)$ independent of $(A, B)$ and $s$ with $\mathbf{1}_{E_g^{\text{exact}}} \le \mathbf{1}_{E_g^{\text{exact}, -(A,B)}}$ (charged explicitly via $\lambda_g^{\text{exact},(-2)}$ in `experiment.py`). Taking $\mathbb{E}_\omega[\cdot \mid s]$ and then $\mathbb{E}_s[\cdot]$ bounds the expected round-$g$ walk on $E_g^{\text{exact}}$ via Theorem 2. On the residual event $B_{\text{all}}$, **zero conditioning is assumed**: `experiment.py` charges the **100% deterministic worst-case** `CHAIN_CAP * (8 + 12)` walk AND `CAND_CAP * 40,000,000` candidate resolution across all $R_{\text{grp}}$ rounds (`E_inst_walk_bad` + `E_inst_cand_bad`).

---

## 5. Exact Rational Cost Ledger and Verified Upper/Lower Bounds

Using strict upward-rounded $2^{-64}$ rational Riemann sums over all $R_{\text{grp}} = 16{,}384$ rounds ($\mathbb{E}[R_{\text{run}}] \le 4{,}711.7956$ rounds; effective opened-run cost `361.146` instructions/leaf), `experiment.py` computes $\lceil \mathbb{E}[I_{\text{total}}] \rceil = 42{,}486{,}756{,}064{,}352{,}986{,}099{,}169{,}624{,}837{,}125{,}107{,}872{,}300$:

| Component | Accounting | Opened Run (insts/leaf) | Share |
| --- | --- | ---: | ---: |
| Compute base (`grid_pair_step_p256` WC excl. `z`-carry + Fermat + `4,500` Y-step) | $22{,}214 + 16{,}384 \cdot 677 + 4{,}500$ per $2G$ leaves | `339.315` | `93.96%` |
| `z = y_X * w` carry (Theorem 1 exact sign-pairing) | $2 E_{\text{exact}} + 4 R_{\text{grp}} \delta_{\text{bad,all}}$ per incidence | `1.000` | `0.28%` |
| Hop 1 relay (`grid_relay_step`, $16\times$ unrolled + dispatch) | $98 / 16 = 6.125$ insts/leaf | `6.125` | `1.70%` |
| Hop 2 home base insert (`grid_home_step`, $16\times$ unrolled + dispatch) | $162 / 16 = 10.125$ insts/leaf | `10.125` | `2.80%` |
| Hop 2 chain walk setup + steps (Theorem 2 Plancherel + Weil, $\lambda^{(-2)}$) | `5` setup at $\Pr[\text{non-empty}]$, `8` + $24 \cdot 2^{-37}$ per prior | `1.570` | `0.43%` |
| Residual event $B_{\text{all}}$ worst-case walk (`CHAIN_CAP=64`) + cands (`CAND_CAP=2^26`) | 100% deterministic caps across all $R_{\text{grp}}$ rounds | `0.207` | `0.06%` |
| Preprocessing (`grid_zero_heads` $0.5625$/head + $5\times 10^{11}$ setup/node incl. $T_{\text{rej}}=16$) | $\le 2^{119.204159}$ units total (included in total work) | `2.803` | `0.78%` |
| Barrier + false 167-bit candidate resolution ($4\times 10^7$ insts/cand) | $2368 \cdot N_{\text{nodes}} + 2 N_{\max} \Delta N \cdot 2^{-167} \cdot 4\times 10^7$ | `< 0.001` | `< 0.01%` |
| **Opened-run total** | $\mathbb{E}[W_{\text{open}}] \le 2^{126.356679}$ units ($C = 1{,}000$) | **`361.146`** | **`100.00%`** |
| **Gated overall total** (incl. $64 \cdot N_{\text{nodes}}$ gate on every run) | $W_{\text{total}} = \lceil \mathbb{E}[I_{\text{total}}] \rceil / 1000 = 4.248676 \times 10^{37}$ | — | $\mathbf{2^{124.998353}}$ |

Every bound below is strictly upward-rounded (`ceil` at $10^{-6}$) for upper bounds and strictly downward-rounded (`floor` at $10^{-6}$) for lower bounds, verified by explicit assertions in `experiment.py`:
- **Claimed `time_log2`**: $\mathbf{124998353 / 1000000 = 124.998353}$ (strictly above exact $\log_2(W_{\text{total}}) = 124.998352706\dots$).
- **Opened-run expected computation**: $\le 2^{126.356679}$ units.
- **Deterministic per-run worst-case computation across all execution paths** ($T_{\text{rej}} = 16$, zero-retry Shamir, all $R_{\text{grp}}$ rounds, 100% worst-case branches, full `CHAIN_CAP = 64` and `CAND_CAP = 2^26`): $\le 2^{130.908119}$ units.
- **Preprocessing**: $\le 2^{119.204159}$ units (included in total work).
- **Peak per-node memory**: `5,190,961,521,605,214,208` bytes ($\le 2^{62.170708} < 2^{63}$ B, natively 64-bit addressable: `ht_heads` $2^{59}$ B + `records` $2^{62}$ B + `relay_buf` $5 \cdot 2^{49}$ B + `cand_buf` $1\text{ GiB}$ + $32\text{ MiB}$ scratch/tables/code).
- **Peak cluster memory**: $2^{74} \times 5{,}190{,}961{,}521{,}605{,}214{,}208$ bytes, strictly $\le 2^{136.170708}$ bytes (exact $\log_2 = 136.17070750\dots < 136.170708$).
- **Nonuniform advice**: $0$ bytes ($\le 2^0$ bytes).
- **Overall success probability**: $p_{\text{overall}} = p_{\text{gate}} \cdot p_{\text{run}} \ge 0.390001 > 0.39$.
