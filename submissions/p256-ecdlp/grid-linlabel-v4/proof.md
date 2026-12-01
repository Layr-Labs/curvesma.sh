# P-256 ECDLP: Unconditional 2D-Grid Paired Linearized-Label Search on Baseline Scalar AArch64 (`time_log2 <= 124.999566`)

## 1. Target, Cost Model, and Scope of Claim

- **Target group**: NIST P-256 (`secp256r1`), prime-order subgroup $E(\mathbb{F}_p)$ of order $r$ with cofactor $1$ and $a = -3 \pmod p$, using the exact constants in `tracks/p256-ecdlp/target-profile.json`:
  - $p = \texttt{0xFFFFFFFF00000001000000000000000000000000FFFFFFFFFFFFFFFFFFFFFFFF}$
  - $r = \texttt{0xFFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551}$
  - $b = \texttt{0x5AC635D8AA3A93E7B3EBBD55769886BC651D06B0CC53B0F63BCE3C3E27D2604B}$
  - $P = (G_x, G_y)$ with $G_x = \texttt{0x6B17D1F2E12C4247F8BCE6E563A440F277037D812DEB33A0F4A13945D898C296}$, $G_y = \texttt{0x4FE342E2FE1A7F9B8EE7EB4A7C0F9E162BCE33576B315ECECBB6406837BF51F5}$.
- **Problem**: Given a single cold challenge $Q = [x]P$ with $x \in [0, r)$ uniform (including $Q = \mathcal{O} \implies x = 0$), recover $x$ with probability at least $0.39$ over uniform challenges and fresh algorithm coins, with zero amortization across targets and zero uncharged advice.
- **Cost basis (`classical-group-work-v2`)**: $W = R / C$ where $C = 1{,}000$ baseline 64-bit scalar ARMv8-A instruction equivalents per unit (not a measured P-256 point-addition cost). All arithmetic, memory loads/stores, addressing, routing/relay/home insertion, hash-chain traversal, preprocessing, candidate resolution, verification, barrier, and run-gate instructions are charged explicitly. Only pure baseline 64-bit integer scalar ARMv8-A instructions (`-fno-tree-vectorize -mgeneral-regs-only`, registers `x0`–`x17`, `x19`–`x30`, `sp`) are used; no SIMD/NEON, SVE, LSE, LS64, `DC ZVA`, or giant lookup tables are used.
- **Disclosed model premises and zero random-walk heuristics**:
  1. **Zero cryptanalytic/random-walk heuristics**: Unlike Pollard's rho, this algorithm does **not** use a pseudorandom walk or Teske/$H_T$ heuristic. All collision-rate, stopping-time, cap-overflow, and expected-work bounds are proved **unconditionally** via Arratia–Goldstein–Gordon Chen–Stein Poisson approximation, Chebyshev/Markov inequalities, exact sign-negation pairing, and Plancherel + Weil–Bombieri $L^2$ bounds over an explicit runtime random shift $s \in \mathbb{F}_p$.
  2. **Machine model**: A $2^{37} \times 2^{37}$ 2D mesh of $N_{\text{nodes}} = 2^{74}$ homogeneous 64-bit ARMv8-A scalar nodes, each with strictly $< 2^{63}$ bytes of natively 64-bit-addressable local RAM (`8,649,726,034,888,884,224` bytes $\approx 2^{62.907360}$ B) and blocking row/column message ports where every packet write, 2-hop relay forward, and home-node read/insert is executed and charged in verified ARMv8-A instructions.
  3. **Expected work with 64-bit run gate**: The primary claimed score $\log_2(\mathbb{E}[W_{\text{total}}]) \le \frac{62499783}{500000} = 124.999566$ is an **expected** total computation bound using a 64-bit coin-flip gate ($K_{\text{gate}} = 7{,}194{,}876{,}669{,}320{,}096{,}808$, $p_{\text{gate}} = K_{\text{gate}} / 2^{64} \approx 0.390035046$). The gate cost ($64 \cdot N_{\text{nodes}}$ instructions) is charged on **every** run; closed gates return $\bot$ and count as failures in the overall success probability $p_{\text{overall}} = p_{\text{gate}} \cdot p_{\text{run}} \ge 0.390001 > 0.39$. Alongside the expected score, we disclose the opened-run expected cost ($\le 2^{126.357890}$ units), the strict deterministic per-run worst-case cap ($\le 2^{133.083311}$ units), preprocessing ($\le 2^{119.204159}$ units, included in total work), peak per-node memory ($< 2^{63}$ B), and total cluster memory ($\le 2^{136.907360}$ B). Ideal uniform random draws in $[0, 2^{64})$, $[0, r)$, and $[0, p)$ are assumed (exact rejection sampling from uniform 256-bit words costs $< 200$ instructions per draw and is covered inside setup budgets).
- **Evidence scope**: `experiment.py` deterministically constructs and simulates exact byte-for-byte `grid_kernels_p256.s` (verified by SHA-256 `8017758cade5053aaf89b3e64b5a95d28d698d3cf7abfa90f41b44d0d7199565`), verifies bit-exact shifted P-256 paired labels, edge cases (`dx == 0`, `REC_MAX` clamp, `CHAIN_CAP = 512` truncation, zero-retry `SampleFinitePoint()`, dual-sign mod-$r$ recovery, 512-bit Barrett quotient, and exact Montgomery sign-pairing), executes 40 end-to-end 4×4 mesh trials on $E/\mathbb{F}_{10007}$ ($r = 10193$), and evaluates the exact rational cost ledger. It does not run a full-scale P-256 attack, and this submission makes no claim of a practical break of P-256.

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
| $\text{REC\_MAX}$ | $7 \cdot 2^{55}$ | Max 32-byte home records per node ($7\text{ EiB}$) |
| $\text{RELAY\_MAX}$ | $2^{46}$ | Max 40-byte relay entries per node per round ($2.5\text{ PiB}$) |
| $\text{CHAIN\_CAP}$ | $512$ | Deterministic max hash-chain probes per arriving leaf |
| $\text{CAND\_CAP}$ | $2^{25} = 33{,}554{,}432$ | Deterministic max cross-node candidate pairs per node per round ($512\text{ MiB}$) |
| $K_{\text{gate}}$ | $7{,}194{,}876{,}669{,}320{,}096{,}808$ | Minimal 64-bit run gate ($p_{\text{gate}} = K_{\text{gate}} / 2^{64} \approx 0.390035046$) |

### 2.2 Run Gate, Special-Target Check, and Zero-Retry Setup

1. **Run gate (charged on every run)**: The coordinator draws $U_{\text{gate}} \in \{0, \dots, 2^{64}-1\}$ uniformly. If $U_{\text{gate}} \ge K_{\text{gate}}$, it halts and outputs $\bot$ (counted as failure; total work $64 \cdot N_{\text{nodes}}$ instructions charged even across idle nodes).
2. **Input validation and special cases**: Validate $Q \in E(\mathbb{F}_p)$. If $Q = \mathcal{O}$ output $0$; if $Q = P$ output $1$; if $Q = -P$ output $r - 1$. Otherwise $P + Q \ne \mathcal{O}$ is finite, and $PQ = P + Q$ is computed once.
3. **Random shift broadcast**: The coordinator draws one uniform shift $s \in \mathbb{F}_p$ and broadcasts $(Q, PQ, s)$ down the 74-stage binary tree on the mesh.
4. **Zero-retry `SampleFinitePoint()` (all-path bounded)**: To sample one point $R = [u]P + [v]Q$:
   - Draw $(u, v) \in [0, r)^2$ **once** (no retry loop).
   - Compute $R = [u]P + [v]Q$ via 256-step Shamir's trick using precomputed $P, Q, PQ$.
   - If $R = \mathcal{O}$ and $v \ne 0$: compute $x = (-u) v^{-1} \bmod r$, verify $[x]P = Q$, broadcast halt, and output $x$.
   - If $R = \mathcal{O}$ and $v = 0$: broadcast abort and halt with $\bot$ (occurs with probability $1 / r^2$ per call).
5. **Per-node initialization**: Each node $n \in \{0, \dots, N_{\text{nodes}} - 1\}$:
   - Zeroes its local `ht_heads[2^56]` array via `grid_zero_heads` ($16\times$-unrolled `stp xzr, xzr`, $18/32 = 0.5625$ instructions/head).
   - Calls `SampleFinitePoint()` $G = 16{,}384$ times independently to obtain finite points $X_{n,a} = [u_{n,a}]P + [v_{n,a}]Q$ ($a = 0, \dots, G-1$), storing `(u_{n,a}, v_{n,a})` locally and populating `x_table[a]` (224 bytes: `x_X_mont[4]`, `y_X_mont[4]`, `T192(-x_X)[3]`, pad, `g_{y_X^2}[4][4]`).
   - Samples $c_{n,0} \in [1, r-1]$ and $s_n \in [1, r-1]$ uniformly, computes $Y_{n,0} = [c_{n,0}]P$, $S_n = [s_n]P$, $S_{n,256} = [256]S_n$, and 256 consecutive starting points $Y_{n,m} = Y_{n,0} + [m]S_n$ ($m = 0, \dots, 255$). During execution, all 256 lanes are stepped in parallel by adding $S_{n,256}$ via a single 256-lane Montgomery batch affine addition (producing the exact arithmetic progression $Y_{n,u} = Y_{n,0} + [u]S_n$ for $u = 0, \dots, L_{\text{total}} - 1$).
   - Zeroes `exc_flags[G]` once at startup ($G \cdot 8 = 128\text{ KiB}$).

### 2.3 Paired Linearized 167-Bit Shifted Fractional Labels

For any finite $X = (x_X, y_X)$ and $Y = (x_Y, y_Y)$ with $dx = x_Y - x_X \ne 0 \pmod p$, let $i = dx^{-1} \bmod p$ and $w = i^2 \bmod p$. Then the affine $x$-coordinates of **both** $X + Y$ and $X - Y$ share the single inversion $i$ and satisfy:
$$x(X \pm Y) + s \equiv \underbrace{(s - x_Y) - x_X + (y_Y^2 + y_X^2) w}_{M(X, Y)} \;\mp\; \underbrace{(2 y_Y)(y_X w)}_{D(X, Y)} \pmod p.$$
Notice that $x(X + Y) = x(X - Y)$ is shifted by the common constant $s \in \mathbb{F}_p$, preserving all $x$-coordinate collisions identically ($x(P_1) = x(P_2) \iff (x(P_1) + s) \bmod p = (x(P_2) + s) \bmod p$).

For any residue $c \in [0, p-1]$, define its four 256-bit fractional-radix constants:
$$g_k(c) = \left\lfloor \frac{(c \cdot 2^{64k} \bmod p) \cdot 2^{256}}{p} \right\rfloor \in [0, 2^{256}-1], \qquad k \in \{0, 1, 2, 3\},$$
and for any 4-limb integer $u = \sum_{k=0}^3 u_k 2^{64k} \in [0, 2^{256}-1]$ (which may be semi-reduced in $[p, 2^{256}-1]$), define the 192-bit fractional product modulo $2^{192}$:
$$\mathrm{Lab}_{192}(u; g) = \sum_{k=0}^3 \left\lfloor \frac{u_k \cdot g_k}{2^{64}} \right\rfloor \pmod{2^{192}}.$$
In Montgomery form ($R = 2^{256} \bmod p$), the kernel `grid_pair_step_p256` computes $w_m = dx^{-2} R \bmod p \in [0, 2^{256}-1]$ and $z_m = y_X dx^{-2} R \bmod p \in [0, 2^{256}-1]$, and uses precomputed tables $g(y_X^2 R^{-1})$, $g(y_Y^2 R^{-1})$, and $g(2 y_Y R^{-1})$ together with $T_{192}(-x_X) = \lfloor ((-x_X) \bmod p) 2^{192} / p \rfloor$ and $T_{192}(s - x_Y) = \lfloor ((s - x_Y) \bmod p) 2^{192} / p \rfloor$. Crucially, because fractional parts add modulo $1$, the two $w_m$-products are **fused** by adding $g_S[k] = (g_k(y_Y^2 R^{-1}) + g_k(y_X^2 R^{-1})) \bmod 2^{256}$ on the fly inside a single 77-instruction loop:
$$M_{192} = \Big(\mathrm{Lab}_{192}(w_m; g_S) + T_{192}(-x_X) + T_{192}(s - x_Y)\Big) \bmod 2^{192}, \qquad D_{192} = \mathrm{Lab}_{192}(z_m; g(2 y_Y R^{-1})),$$
$$L_+ = (M_{192} - D_{192}) \bmod 2^{192}, \qquad L_- = (M_{192} + D_{192}) \bmod 2^{192}.$$

**Lemma 1 (Exact `[-21, +8]` ULP Worst-Case Error Bound).** *For all finite $X, Y \in E(\mathbb{F}_p)$ with $x_X \ne x_Y$, all shifts $s \in \mathbb{F}_p$, and all semi-reduced inputs $w_m, z_m \in [0, 2^{256}-1]$ congruent to $dx^{-2} R$ and $y_X dx^{-2} R \pmod p$, let $E_\pm = \lfloor ((x(X \pm Y) + s) \bmod p) 2^{192} / p \rfloor$. Then the signed modular errors $\Delta_\pm = (L_\pm - E_\pm) \bmod 2^{192}$ satisfy:*
$$\Delta_+ \in [-13, +8], \qquad \Delta_- \in [-21, 0], \qquad \text{hence } \Delta_\pm \in [-21, +8].$$

*Proof.* Write $\mathrm{frac}(v) = (v \bmod p)/p \in [0, 1)$. For each $k$, $g_k(y_Y^2 R^{-1})/2^{256} = \mathrm{frac}(y_Y^2 R^{-1} 2^{64k}) - \delta_{A,k}$ and $g_k(y_X^2 R^{-1})/2^{256} = \mathrm{frac}(y_X^2 R^{-1} 2^{64k}) - \delta_{B,k}$ with $\delta_{A,k}, \delta_{B,k} \in [0, 2^{-256})$. Since adding a multiple of $p$ changes $u / p \bmod 1$ by $0$, summing $g_S[k] \bmod 2^{256}$ and multiplying by $w_{m,k} \in [0, 2^{64}-1]$ incurs rounding error $-w_{m,k}(\delta_{A,k} + \delta_{B,k}) \in (-2 \cdot 2^{-192}, 0]$ plus right-shift truncation $\in (-2^{-192}, 0]$ per limb $k$, so $\mathrm{Lab}_{192}(w_m; g_S)$ has error strictly in $(-12, 0]$ ULPs (units of $2^{-192}$). Adding $T_{192}(-x_X)$ and $T_{192}(s - x_Y)$ (each in $(-1, 0]$ ULPs) yields $e_M \in (-14, 0]$ ULPs. Similarly, $D_{192}$ has per-limb error in $(-2, 0]$ ULPs, hence $e_D \in (-8, 0]$ ULPs. Comparing against $E_\pm = \mathrm{frac}(x(X \pm Y) + s) \cdot 2^{192} - \epsilon_{\text{exp}}$ ($\epsilon_{\text{exp}} \in [0, 1)$) gives $\Delta_+ = e_M - e_D + \epsilon_{\text{exp}} \in (-14, +9) \cap \mathbb{Z} = [-13, +8]$ and $\Delta_- = e_M + e_D + \epsilon_{\text{exp}} \in (-22, +1) \cap \mathbb{Z} = [-21, 0]$. $\square$

Taking the top **167 bits** $\mathrm{Lab}_{167} = L_\pm \gg 25$ leaves a **25-bit guard band** (`L0[0..24]`): whenever $E_\pm \bmod 2^{25} \in [21, 2^{25} - 9]$, $\mathrm{Lab}_{167}$ equals $E_\pm \gg 25$ **identically**. Since $s \in \mathbb{F}_p$ is uniform, for every fixed curve point $P$, $(x(P) + s) \bmod p$ is uniform on $\mathbb{F}_p$, so the probability that $P$ falls in the 30 bad guard-band residues is at most:
$$\eta_{\text{guard}} \le \frac{30 \lceil p / 2^{25} \rceil}{p} \le \frac{30}{2^{25}} + \frac{30}{p} < \frac{31}{2^{25}} \approx 9.24 \times 10^{-7}.$$

### 2.4 Exact 32-Byte Packet, 2-Hop Routing, and Home-Record Bit Layout

The 167-bit label `(L2[63..0], L1[63..0], L0[63..25])` splits cleanly across the 2D mesh and home hash table:
- `dst_row` (37 bits): `L2[27..63]`
- `dst_col` (37 bits): `(L2[0..26] << 10) | L1[54..63]`
- `h_idx` (56 bits): `(L1[0..53] << 2) | L0[62..63]`
- `K_rem` (37 bits): `L0[25..61]`
- Guard band (25 bits): `L0[0..24]`

Each emitted leaf writes a 32-byte network packet `(w0, w1, w2, w3)` plus 8-byte port tag `dst_col`:
- `w0`: `dst_row` (bits `27..63`, 37b) `|` `X_idx` (bits `13..26`, 14b, $G=2^{14}$) `|` `sign` (bit `12`, 1b) `|` `src_nid_hi` (bits `2..11`, 10b) `|` `u_hi2` (bits `0..1`, 2b)
- `w1`: `L1` untouched (bits `0..53` carry `h_idx[2..55]`)
- `w2`: `src_nid_lo` (bits `0..63`, 64b)
- `w3`: `h_idx[0..1]` (bits `62..63`, 2b) `|` `K_rem` (bits `25..61`, 37b) `|` `u_lo25` (bits `0..24`, 25b; together `u = (u_hi2 << 25) | u_lo25` covers $2^{27} > L_{\text{grp}}$)

Each synchronized round $g \in \{0, \dots, R_{\text{grp}} - 1\}$ executes 4 stages:
1. **Compute (`grid_pair_step_p256`)**: Each node runs $L_{\text{grp}}$ $Y$-steps, generating up to $2 G L_{\text{grp}}$ paired leaves (skipping any `dx == 0` incidence via `exc_flags`, which is cleared on return) and sending each 32-byte packet over its row port to relay node `(row, dst_col)`.
2. **Hop 1 Relay (`grid_relay_step`)**: Each relay node reads up to `RELAY_MAX` incoming row-port packets, extracts `dst_row = w0 >> 27`, and forwards each 32-byte packet over its column port to home node `(dst_row, col)`.
3. **Hop 2 Home Insert & Cross-Node Filter (`grid_home_step`)**: Each home node clamps `in_count = min(in_count, REC_MAX - rec_cur)`, extracts `h_idx = (w1[0..53] << 2) | (w3 >> 62)`, inserts a 32-byte record `[next_idx, w3, src_nid_lo, w0]` into `records[rec_cur]` (updating `ht_heads[h_idx]`), and walks at most `CHAIN_CAP = 512` prior entries in that bucket. Because every entry in bucket `h_idx` shares identical top bits `w3[62..63]`, testing `(old_w3 >> 25) == (new_w3 >> 25)` checks all 37 bits of `K_rem` in one `eor` without masking. On a `K_rem` match with different 74-bit `src_nid` (`old_src_lo != new_src_lo` or `old_src_hi != new_src_hi`), it appends `(new_rec_idx, old_rec_idx)` to `cand_buf[CAND_CAP]`. At round end, each home records `round_end_idx[g] = rec_cur` ($128\text{ KiB}$ array; zero round bits needed inside the 32-byte record).
4. **Candidate Resolution & Global OR-Barrier**: For each logged candidate `(idx1, idx2)`, the home recovers both rounds $g_1, g_2$ via 14-step binary search in `round_end_idx[R_grp]`, reconstructs $(g_i, u_i, a_i, \text{sign}_i)$ from the two records, queries the two source nodes `src_nid_1, src_nid_2` over 2 mesh hops for $(u_{X_i}, v_{X_i}, c_{n_i,0}, s_{n_i})$, computes $u_i^{\text{leaf}} = (u_{X_i} \pm (c_{n_i,0} + (g_i L_{\text{grp}} + u_i) s_{n_i})) \bmod r$, and checks both dual-sign candidates $x = (u_2 - u_1)(v_1 - v_2)^{-1} \bmod r$ (when $v_1 \ne v_2$) and $x = -(u_1 + u_2)(v_1 + v_2)^{-1} \bmod r$ (when $v_1 + v_2 \not\equiv 0 \pmod r$) against $[x]P = Q$. A 74-stage binary-tree OR-barrier checks if any node found a valid $x$; if so, all nodes halt immediately and output $x$.

---

## 3. Unconditional Success Probability Proof (Zero Heuristics)

### 3.1 Chen–Stein Poisson Bound for Cross-Node Safe-Interior Collisions

At the end of round $g - 1$ ($1 \le g \le R_{\text{grp}}$), the cluster has produced $N_g = g \cdot \Delta N$ leaf incidences indexed by $\alpha = (n, a, u, \sigma)$ with $n \in [0, N_{\text{nodes}})$, $a \in [0, G)$, $u \in [0, g L_{\text{grp}})$, $\sigma \in \{+1, -1\}$. Let $\mathcal{I}_g$ be the set of unordered cross-node pairs $\{\alpha_1, \alpha_2\}$ with $n_1 < n_2$, and define the indicator $J_{\{\alpha_1, \alpha_2\}} = 1$ iff $P_{\alpha_1} \ne \mathcal{O}$, $P_{\alpha_2} \ne \mathcal{O}$, $x(P_{\alpha_1}) = x(P_{\alpha_2})$ (i.e., $P_{\alpha_1} = \pm P_{\alpha_2}$), and $x(P_{\alpha_1}) + s \bmod p$ lies in the safe interior (avoiding the 30 guard-band residues mod $2^{25}$). Let $W_g = \sum_{\{\alpha_1, \alpha_2\} \in \mathcal{I}_g} J_{\{\alpha_1, \alpha_2\}}$.

**Exact pairwise independence across nodes**: For any fixed $n_1 < n_2$, $X_{n_1, a_1}$ and $X_{n_2, a_2}$ are independent uniform points on $E(\mathbb{F}_p) \setminus \{\mathcal{O}\}$ independent of $(Y_{n_1}, Y_{n_2}, s)$. Hence $P_{\alpha_1}$ and $P_{\alpha_2}$ are independent and uniform on $E(\mathbb{F}_p)$ (minus negligible $1/r$ identity omission, handled in $\delta_{\text{misc}}$). Since $E(\mathbb{F}_p) \setminus \{\mathcal{O}\}$ has $(r-1)/2$ non-identity $x$-classes of size 2, $\Pr[x(P_{\alpha_1}) = x(P_{\alpha_2})] = 2/r$ (up to $O(1/r^2)$). Conditioned on $x(P_{\alpha_1}) = x(P_{\alpha_2})$, $s$ is uniform on $\mathbb{F}_p$, so $\Pr[\text{safe interior}] \ge 1 - \eta_{\text{guard}}$ (conservatively squared as $(1 - \eta_{\text{guard}})^2$ in `experiment.py`!). Thus:
$$\lambda_g = \mathbb{E}[W_g] \ge \frac{N_g^2}{r} (1 - \eta_{\text{guard}})^2 \left(1 - \frac{1}{N_{\text{nodes}}}\right), \qquad \lambda_{\max} = \lambda_{R_{\text{grp}}} \approx 9.500000.$$

**Arratia–Goldstein–Gordon (1989) Chen–Stein neighborhood**: For any pair $e = \{\alpha_1, \alpha_2\} \in \mathcal{I}_g$ involving nodes $n_1, n_2$, let $B_e \subset \mathcal{I}_g$ be all cross-node pairs sharing at least one node with $\{n_1, n_2\}$. Then $J_e$ is **completely independent** of $\{J_{e'} : e' \notin B_e\}$ ($b_3 = 0$ identically!).
- **Bounding $b_1 = \sum_{e} \sum_{e' \in B_e} \mathbb{E}[J_e] \mathbb{E}[J_{e'}]$**: Each $e$ shares a node with at most $2 (N_g / N_{\text{nodes}}) N_g$ pairs $e' \in B_e$, so:
  $$b_1 \le \frac{4 \lambda_g^2}{N_{\text{nodes}}}.$$
- **Bounding $b_2 = \sum_{e} \sum_{e' \in B_e \setminus \{e\}} \mathbb{E}[J_e J_{e'}]$**: For $e' = \{\alpha_1', \alpha_2'\} \in B_e \setminus \{e\}$:
  1. If $e'$ shares **one** node with $e$ (say $n_1' = n_1$, $n_2' \notin \{n_1, n_2\}$): since $X_{n_2, a_2}$ and $X_{n_2', a_2'}$ are independent of each other and of node $n_1$, conditioned on ALL randomness of node $n_1$, $J_e$ and $J_{e'}$ are **independent** with $\Pr[J_e J_{e'} = 1] \le (2 / (r - 1))^2$.
  2. If $e'$ shares **both** nodes $\{n_1, n_2\}$ with $e$:
     - If $a_1' \ne a_1$ or $a_2' \ne a_2$, the distinct $X$-points are independent, giving $\Pr[J_e J_{e'} = 1] \le (2 / (r - 1))^2$.
     - If $(a_1', a_2') = (a_1, a_2)$ and $(u_1', \sigma_1', u_2', \sigma_2') \ne (u_1, \sigma_1, u_2, \sigma_2)$: $J_e = J_{e'} = 1$ requires $\pm (X_{n_1,a_1} + \sigma_1 Y_{n_1, u_1}) = X_{n_2, a_2} + \sigma_2 Y_{n_2, u_2}$ AND $\pm (X_{n_1,a_1} + \sigma_1' Y_{n_1, u_1'}) = X_{n_2, a_2} + \sigma_2' Y_{n_2, u_2'}$, which eliminates $X_{n_1,a_1}, X_{n_2,a_2}$ into a non-trivial linear relation $\delta_1 S_{n_1} + \delta_2 S_{n_2} + \delta_0 = \mathcal{O}$ in the **independent uniform** strides $(s_{n_1}, s_{n_2}) \in [1, r-1]^2$ (or $2 c_{n_1,0} \pm \dots = 0$ in the independent uniform starts $(c_{n_1,0}, c_{n_2,0})$), which holds with probability $\le 2 / (r - 1)$ given $J_e = 1$! Hence again $\Pr[J_e J_{e'} = 1] \le 4 / (r - 1)^2$.
  Summing over all $|B_e| \le 2 N_g^2 / N_{\text{nodes}}$ neighbors yields:
  $$b_2 \le \frac{4 \lambda_g^2}{N_{\text{nodes}}} \cdot \frac{r}{r - 1}, \qquad \epsilon_{\text{CS}} := b_1 + b_2 \le \frac{8 \lambda_{\max}^2}{N_{\text{nodes}}} \cdot \frac{r}{r - 1} \approx 3.82 \times 10^{-20}.$$
By Arratia–Goldstein–Gordon, for every $g \in \{1, \dots, R_{\text{grp}}\}$:
$$\Pr[W_g = 0] \le e^{-\lambda_g} + \epsilon_{\text{CS}}.$$

### 3.2 Unconditional Witness-Conditioned Cap and Exception Bounds

Condition on the first cross-node safe-interior colliding pair $(\alpha_1^*, \alpha_2^*)$ on distinct nodes $(n_1^*, n_2^*)$ landing at home node $h^* = (\text{row}^*, \text{col}^*)$ in witness round $g^*$ (via relay nodes $r_1^*, r_2^*$). Conditioning on $(\alpha_1^*, \alpha_2^*)$ fixes ONLY the two lanes $(n_1^*, a_1^*)$ and $(n_2^*, a_2^*)$ (contributing at most $4 L_{\text{grp}}$ leaves in round $g^*$ and $4 L_{\text{total}}$ leaves across all rounds); all other $G - 1$ lanes on $n_1^*, n_2^*$ and all $G$ lanes on all other nodes remain completely independent!

1. **Law of total variance across lanes on a node**: On any free node $n$, given its $Y$-trajectory $Y_n$, the $G$ lanes $Z_{n,a}$ are conditionally independent, and $\mathbb{E}[Z_{n,a} \mid Y_n]$ is constant up to $O(L/r)$ (variance $O(G^2 L^2 / r^2) \approx 0$). Since $Z_{n,a} \in [0, 2 L]$ deterministically, $\operatorname{Var}(Z_{n,a}) \le 2 L \cdot \mathbb{E}[Z_{n,a}]$.
2. **Hop 1 relay overflow ($\delta_{\text{relay}}$)**: Summing over $2^{37}$ independent nodes in the row of $r_i^*$ (each lane has $\mathbb{E}[Z_{n,a}] = 2 L_{\text{grp}} / 2^{37}$, cancelling $2^{37}$!):
   $$\mu_{\text{relay}} = 2 G L_{\text{grp}}, \qquad \operatorname{Var}(Z_{\text{relay}}) \le 2^{37} \cdot G \cdot (2 L_{\text{grp}}) \cdot \frac{2 L_{\text{grp}}}{2^{37}} = 4 G L_{\text{grp}}^2,$$
   $$\delta_{\text{relay}} = \frac{2 \cdot 4 G L_{\text{grp}}^2}{(\text{RELAY\_MAX} - \mu_{\text{relay}} - 4 L_{\text{grp}})^2} \approx 3.13 \times 10^{-7}.$$
3. **Hop 2 home overflow ($\delta_{\text{home}}$)**: Summing over $2^{74}$ independent nodes (cancelling $2^{74}$!), with $\text{REC\_MAX} = 7 \cdot 2^{55}$:
   $$\mu_{\text{home}} = 2 G L_{\text{total}}, \qquad \operatorname{Var}(Z_{\text{home}}) \le 4 G L_{\text{total}}^2, \qquad \delta_{\text{home}} = \frac{4 G L_{\text{total}}^2}{(\text{REC\_MAX} - \mu_{\text{home}} - 4 L_{\text{total}})^2} \approx 4.86 \times 10^{-6}.$$
4. **Witness bucket chain length $> \text{CHAIN\_CAP} = 512$ ($\delta_{\text{chain}}$)**: Because every $x \in \mathbb{F}_p$ has at most **2** curve points $(x, \pm y)$, EVERY single 130-bit bucket $b$ satisfies the trivial deterministic pointwise bound $q_b(s) \le 2 / 2^{130}$ (no Weil bound needed for single-bucket caps!). Hence $\mu_{\text{bkt}} \le 2 N_{\max} / 2^{130} + 4$, $\operatorname{Var}_{\text{bkt}} \le 2 N_{\max} / 2^{130} + 8 G L_{\text{total}}^2 / 2^{130}$, and by Chebyshev:
   $$\delta_{\text{chain}} \le \frac{\operatorname{Var}_{\text{bkt}}}{(512 - \mu_{\text{bkt}})^2} \approx 6.01 \times 10^{-6}.$$
5. **Witness candidate list overflow $> \text{CAND\_CAP} = 2^{25}$ ($\delta_{\text{cand}}$)**: By the same trivial pointwise $\le 2 / 2^{93}$ local-match bound ($56 + 37 = 93$ home bits) and Markov's inequality:
   $$\delta_{\text{cand}} \le \frac{2 \mu_{\text{home}} \mu_{\text{relay}} / 2^{93} + 4}{2^{25}} \approx 1.25 \times 10^{-6}.$$
6. **Miscellaneous ($\delta_{\text{misc}}$)**: Witness `dx == 0`, zero recovery denominator ($v_1 = \pm v_2$), or `SampleFinitePoint()` $v = 0$ abort on the 2 witness nodes: $\delta_{\text{misc}} \le \frac{6}{r} + \frac{2(G+2)}{r^2} + 10^{-12}$.

Summing all failure terms gives $\delta_{\text{bad}} \le 1.24372 \times 10^{-5}$ and:
$$p_{\text{run}} \ge 1 - e^{-\lambda_{\max}} - \delta_{\text{bad}} \ge \mathbf{0.999912711}.$$
Choosing the minimal 64-bit run gate $K_{\text{gate}} = 7{,}194{,}876{,}669{,}320{,}096{,}808$ ($p_{\text{gate}} = K_{\text{gate}} / 2^{64} \approx 0.390035046$) yields overall algorithmic success probability:
$$p_{\text{overall}} = p_{\text{gate}} \cdot p_{\text{run}} \ge \mathbf{0.390001} > 0.39.$$

---

## 4. Verified Baseline ARMv8-A Assembly and Unconditional Cost Theorems

### 4.1 Verified Kernel Instruction Counts (`grid_kernels_p256.s`)

`grid_kernels_p256.s` (SHA-256 `8017758cade5053aaf89b3e64b5a95d28d698d3cf7abfa90f41b44d0d7199565`, 2,064 static instructions, pure baseline ARMv8-A scalar opcodes, zero `x18`/SIMD/LSE/LS64/`DC ZVA`) exports four kernels verified by `ScalarAArch64Sim` in `experiment.py`:

1. **`grid_pair_step_p256`**:
   - Uses 7-instruction shifted-register Montgomery reduction (`28` insts), 63-instruction schoolbook `_mul_4x4`, 44-instruction `_sqr_4x4`, and 5/9-instruction `b.cc` reduction (`adds #1` identity for `-(-1)`), giving **deterministic worst-case** `fp_mul_256` = **100** insts and `fp_sqr_256` = **81** insts, plus 5/9-instruction `b.cs` canonical subtraction (`subs #1` identity for `+(-1)`).
   - Pins all 4 limbs of `x_Y` in `(x21, x24, x27, x29)` during the forward sweep, runs a single Fermat inversion `L_gfp_inv_p256` (255 squarings + 12 muls), and executes the zero-overhead backward loop with fused `Lab_fused` (77 insts), `z = y_X * w`, `Lab_single` (53 insts), and `bfi` in-place leaf emission (7/8 insts).
   - Exact deterministic worst-case instruction count across `G = 4, 8, 12`:
     $$Ir_{\text{wc}}(4) = 24{,}938, \quad Ir_{\text{wc}}(8) = 27{,}662, \quad Ir_{\text{wc}}(12) = 30{,}386 \implies Ir_{\text{wc}}(G) = 22{,}214 + 681 \cdot G.$$
     (Actual dynamic simulated counts are strictly lower: $24{,}170,\; 26{,}798,\; 29{,}498$.)
2. **`grid_relay_step`** ($16\times$ unrolled): $98 / 16 = \mathbf{6.125}$ insts/leaf (`+ 8` const).
3. **`grid_home_step`** ($16\times$ unrolled, `HB = 56`, `REC_MAX` clamp at entry, `CHAIN_CAP = 512`): $162 / 16 = \mathbf{10.125}$ insts/leaf on empty bucket (`+ 38` const), **`5`** insts walk setup (`bl` + 3 + `ret`), **`8`** insts per mismatch chain step, and at most `+12` insts on a 37-bit `K_rem` match.
4. **`grid_zero_heads`** ($16\times$ unrolled `stp xzr, xzr`): $18 / 32 = \mathbf{0.5625}$ insts/head.
5. **Per-$Y$-step overhead (`inst_y_overhead = 4,500`)**: Each node steps 256 $Y$-lanes in parallel via one Montgomery batch affine addition ($\approx 720$ insts/lane), computes $y_Y^2, 2 y_Y, s - x_Y$ ($\approx 103$ insts), and computes 9 exact 256-bit quotients (`T192(s - x_Y)`, 4×`g(y_Y^2)`, 4×`g(2y_Y)`) via 512-bit Barrett multiplication by $M_p = \lfloor 2^{512} / p \rfloor$ (`experiment.py` verifies 0 errors on 200 random residues, $\approx 205$ insts each $\implies 1{,}845$ insts; total $\approx 2{,}668$ insts, conservatively charged at **`4,500` insts**).

### 4.2 Two Unconditional Expected-Work Theorems

Let $E_g^{\text{exact}}(\omega)$ denote the event that **no** cross-node exact $x$-coordinate collision occurred in rounds $0, \dots, g - 1$. Notice that $E_g^{\text{exact}}(\omega)$ is completely independent of the random shift $s \in \mathbb{F}_p$. Whenever the algorithm is still running in round $g$ (event $E_g(\omega, s)$), either $E_g^{\text{exact}}(\omega)$ holds or the first exact cross-node collision was lost to the guard band (prob $\le 2 \eta_{\text{guard}}$) or a cap/exception (prob $\le \delta_{\text{bad}}$). Letting $B_{\text{all}}$ denote that combined loss event ($\Pr[B_{\text{all}}] \le \delta_{\text{bad,all}} = \delta_{\text{bad}} + 2\eta_{\text{guard}} \approx 1.43 \times 10^{-5}$):
$$\mathbf{1}_{E_g}(\omega, s) \le \mathbf{1}_{E_g^{\text{exact}}}(\omega) + \mathbf{1}_{B_{\text{all}}}(\omega, s).$$

**Theorem 1 (Exact `z = y_X * w` Sign-Pairing Bound).** *For every canonical $y_m \in [1, p-1]$ and every $w \in [1, 2^{256}-1]$, the pre-reduction Montgomery sums $S(y_m, w) = (y_m w + m_+ p)/2^{256}$ and $S(p - y_m, w) = ((p - y_m)w + m_- p)/2^{256}$ satisfy $S(y_m, w) + S(p - y_m, w) \in \{p, 2p\} < 2 \cdot 2^{256}$, so $\mathbf{1}[S(y_m, w) \ge 2^{256}] + \mathbf{1}[S(p - y_m, w) \ge 2^{256}] \le 1$ deterministically.*

*Proof.* Since $m_+ \equiv -y_m w p^{-1} \pmod{2^{256}}$ and $m_- \equiv -(p - y_m) w p^{-1} \equiv y_m w p^{-1} - w \pmod{2^{256}}$, we have $m_+ + m_- \equiv -w \pmod{2^{256}}$ with $m_+, m_- \in [0, 2^{256}-1]$. Since $w \in [1, 2^{256}-1]$, $m_+ + m_- \in \{2^{256} - w,\; 2 \cdot 2^{256} - w\}$, whence $S(y_m, w) + S(p - y_m, w) = (p w + (m_+ + m_-) p)/2^{256} \in \{p, 2p\} < 2 \cdot 2^{256}$. $\square$

For any fixed lane $(n, a)$, the measure-preserving involution $\phi_{n,a}: X_{n,a} \mapsto -X_{n,a}$ leaves $x_{X_{n,a}}$ (hence $dx, P, \text{inv}, w$) unchanged, replaces $y_{X_{n,a},\text{mont}} \mapsto p - y_{X_{n,a},\text{mont}}$, and merely swaps the two unordered $x$-coordinates $\{x(X_{n,a} + Y_{n,u}), x(X_{n,a} - Y_{n,u})\}$ for every $u$. Thus $\phi_{n,a}$ **identically preserves $E_g^{\text{exact}}$** ($E_g^{\text{exact}}(\phi_{n,a}(\omega)) \equiv E_g^{\text{exact}}(\omega)$). Averaging over $\{\omega, \phi_{n,a}(\omega)\}$ yields:
$$\mathbb{E}\big[\mathbf{1}_{E_g} \cdot 4 I_{z, g, u, a}\big] \le 2 \Pr[E_g^{\text{exact}}] + 4 \delta_{\text{bad,all}}.$$
Every other conditional branch in `grid_pair_step_p256` (`fp_sub_bcs`, `fp_sqr_256`, and the 3 Montgomery batch-inversion `fp_mul_256` calls) is charged at its **100% deterministic worst-case** (`9` insts).

**Theorem 2 (Exact Plancherel + Weil–Bombieri $L^2$ Bucket Occupancy over Random Shift $s$).** *Let $K = 2^{130}$ and let $q_b(s)$ be the probability that a uniform point $P \in E(\mathbb{F}_p) \setminus \{\mathcal{O}\}$ maps into bucket $b \in \{0, \dots, K-1\}$ under $\mathrm{Lab}_{167}((x(P) + s) \bmod p)$. Averaged over uniform $s \in \mathbb{F}_p$:*
$$\mathbb{E}_s\!\left[\sum_{b=0}^{K-1} q_b(s)^2\right] \le \frac{1 + 2^{-100}}{2^{130}} < \frac{1 + 2^{-16}}{2^{130}}.$$

*Proof.* Write $f(x) = \left(\frac{x^3 - 3x + b}{p}\right) \in \{-1, 0, 1\}$, so $\#\{P \in E(\mathbb{F}_p) : x(P) = x\} = 1 + f(x)$. Each bucket $b$ corresponds to an interval $I_b = [a_b, a_b + L_b) \subset \mathbb{F}_p$ of length $L_b \le \lceil p / K \rceil + 2$ (allowing $\pm 1$ guard-band endpoint overlap), with $N(I_b - s) = L_b + g_{L_b}(a_b - s)$ where $g_L(t) = \sum_{j=0}^{L-1} f((t+j) \bmod p)$. Averaging $N(I_b - s)^2$ over uniform $s \in \mathbb{F}_p$ gives:
$$\frac{1}{p} \sum_{s=0}^{p-1} N(I_b - s)^2 = L_b^2 + \frac{2 L_b^2 (r - 1 - p)}{p} + \frac{1}{p^2} \sum_{\xi=0}^{p-1} |\hat{f}(\xi)|^2 \left|\widehat{\mathbf{1}_{L_b}}(\xi)\right|^2.$$
By Hasse's theorem $|r - 1 - p| \le 2\sqrt{p}$, and by the unconditional Weil–Bombieri bound for multiplicative-additive character sums on elliptic curves, $|\hat{f}(\xi)| \le 3\sqrt{p}$ for all $\xi \in \mathbb{F}_p$. Applying exact Plancherel $\sum_{\xi=0}^{p-1} |\widehat{\mathbf{1}_{L_b}}(\xi)|^2 = p L_b$ yields $\frac{1}{p} \sum_{s=0}^{p-1} |g_{L_b}(a_b - s)|^2 \le 9 L_b$. Summing over $b = 0, \dots, K - 1$ ($\sum_b L_b \le p + 3 K$, $L_b \approx 2^{126}$) and dividing by $(r - 1)^2$ gives $\mathbb{E}_s[\sum_b q_b(s)^2] \le \frac{1}{K}(1 + 4/\sqrt{p} + 9 K / p + 6 K / p) < (1 + 2^{-100})/2^{130}$. $\square$

For any leaf pair $(A, B)$ with $A$ arriving in round $g$ and $B$ stored in rounds $\le g$, removing the $\le 2$ lanes of $(A, B)$ from $E_g^{\text{exact}}$ yields $E_g^{\text{exact}, -(A,B)}$ with $\mathbf{1}_{E_g^{\text{exact}}} \le \mathbf{1}_{E_g^{\text{exact}, -(A,B)}}$ (changing $\lambda_g$ by $\le 2^{-84}$) such that $(A, B)$ is independent of $E_g^{\text{exact}, -(A,B)}$ given $s$. Taking $\mathbb{E}_\omega[\cdot \mid s]$ and then $\mathbb{E}_s[\cdot]$ bounds the expected round-$g$ walk on $E_g^{\text{exact}}$ by $\Pr[E_g^{\text{exact}}] \cdot (g+1) \cdot \text{bkt\_occ\_step}$ (same-lane collisions contribute $< 10^{-26}$). On the residual event $B_{\text{all}}$, **zero conditioning is assumed**: `experiment.py` charges the **100% deterministic worst-case** `CHAIN_CAP * (8 + 12)` walk AND `CAND_CAP * 40,000,000` candidate resolution across all $R_{\text{grp}}$ rounds (`E_inst_walk_bad` + `E_inst_cand_bad`).

---

## 5. Exact Rational Cost Ledger and Resource Summary

Using strict upward-rounded $2^{-64}$ rational Riemann sums over all $R_{\text{grp}} = 16{,}384$ rounds ($\mathbb{E}[R_{\text{run}}] \le 4{,}711.5635$ rounds; effective opened-run cost `361.467` instructions/leaf), `experiment.py` computes the exact integer ceiling $\lceil \mathbb{E}[I_{\text{total}}] \rceil = 42{,}522{,}490{,}623{,}544{,}600{,}744{,}392{,}045{,}178{,}870{,}774{,}097{,}675$:

| Component | Basis / Accounting | Expected Opened Run (insts/leaf) | Share |
| --- | --- | ---: | ---: |
| Compute base (`grid_pair_step_p256` WC excl. `z`-carry + Fermat inv + `inst_y_overhead = 4,500`) | $22{,}214 + 16{,}384 \cdot 677 + 4{,}500$ per $2 G$ leaves | `339.315` | `93.87%` |
| `z = y_X * w` carry (`Theorem 1` exact sign-pairing) | $2 E_{\text{exact}} + 4 R_{\text{grp}} \delta_{\text{bad,all}}$ per incidence | `1.000` | `0.28%` |
| Hop 1 relay (`grid_relay_step`, $16\times$ unrolled + dispatch) | $98 / 16 = 6.125$ insts/leaf | `6.125` | `1.69%` |
| Hop 2 home base insert (`grid_home_step`, $16\times$ unrolled + `round_end_idx` + dispatch) | $162 / 16 = 10.125$ insts/leaf | `10.125` | `2.80%` |
| Hop 2 chain walk setup + steps (`Theorem 2` Plancherel + Weil) | `5` setup at $\Pr[\text{non-empty}]$, `8` + $24 \cdot 2^{-37}$ per prior | `1.592` | `0.44%` |
| Residual event $B_{\text{all}}$ worst-case walk + candidate resolution | Full `CHAIN_CAP = 512` & `CAND_CAP = 2^25` (zero conditioning) | `0.506` | `0.14%` |
| Preprocessing (`grid_zero_heads` $0.5625$/head + $5\times 10^{11}$ setup/node) | $2^{119.204159}$ units total (included in total work) | `2.803` | `0.78%` |
| Barrier + false 167-bit candidate resolution ($4\times 10^7$ insts/cand) | $2368 \cdot N_{\text{nodes}} + 2 N_{\max}\Delta N \cdot 2^{-167} \cdot 4\times 10^7$ | `< 0.001` | `< 0.01%` |
| **Opened-run total** | $\mathbb{E}[W_{\text{open}}] \le 2^{126.357890}$ units ($C = 1{,}000$) | **`361.467`** | **`100.00%`** |
| **Gated overall total** (incl. $64 \cdot N_{\text{nodes}}$ gate on every run) | $W_{\text{total}} = \lceil \mathbb{E}[I_{\text{total}}] \rceil / 1000 = 4.252249 \times 10^{37}$ | — | $\mathbf{2^{124.999566}}$ |

- **Claimed `time_log2`**: $\mathbf{62499783 / 500000 = 124.999566}$ (strictly above exact $\log_2(W_{\text{total}}) = 124.99956561\dots$).
- **Opened-run expected computation**: $\le 2^{126.357890}$ target-group-operation equivalents.
- **Deterministic per-run worst-case computation** (all $R_{\text{grp}}$ rounds, 100% worst-case branches, full `CHAIN_CAP` and `CAND_CAP`): $\le 2^{133.083311}$ units.
- **Preprocessing**: $\le 2^{119.204159}$ units (included in total work).
- **Peak memory**: `8,649,726,034,888,884,224` bytes per node ($2^{62.907360} < 2^{63}$ B, natively 64-bit addressable: `ht_heads` $2^{59}$ B + `records` $7 \cdot 2^{60}$ B + `relay_buf` $5 \cdot 2^{49}$ B + `cand_buf` $512\text{ MiB}$ + $32\text{ MiB}$ scratch/tables/code); cluster total $\le 2^{136.907360}$ bytes.
- **Nonuniform advice**: $0$ bytes ($\le 2^0$ bytes).
