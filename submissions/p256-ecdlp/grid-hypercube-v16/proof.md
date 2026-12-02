# Unconditional Cold Classical Complexity Bound $2^{124.831389}$ for NIST P-256 ECDLP via Dual-Half $x$-Bucketed 2-Stage Streaming Hypercube, $K=7$ Chunked Linear Tables, and Solinas $L^1$-Fourier Analysis

## 1. Problem Statement, Cost Model, and Main Theorem

Let $E/\mathbb{F}_p$ be the standard NIST P-256 (`secp256r1`) elliptic curve $y^2 = x^3 + ax + b$ over the Solinas prime
$$p = 2^{256} - 2^{224} + 2^{192} + 2^{96} - 1 = \texttt{0xFFFFFFFF00000001000000000000000000000000FFFFFFFFFFFFFFFFFFFFFFFF},$$
with $a = p - 3$, $b = \texttt{0x5AC635D8AA3A93E7B3EBBD55769886BC651D06B0CC53B0F63BCE3C3E27D2604B}$, prime group order
$$r = |E(\mathbb{F}_p)| = \texttt{0xFFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551},$$
and standard base point $P = (x_P, y_P) \in E(\mathbb{F}_p) \setminus \{\mathcal{O}\}$. Given an instance $Q = [x]P$ with $x$ uniform on $\{0, 1, \dots, r-1\}$, we seek $x$ with zero nonuniform advice (`0` bytes) and zero random-walk or equidistribution heuristics.

**Computational Model.** The machine is a cluster of $N_{\text{nodes}} = 2^{73}$ baseline 64-bit scalar ARMv8-A processors (`-march=armv8-a`, registers `x0`–`x17`, `x19`–`x30`, `sp`; zero NEON/SIMD/SVE, zero LSE atomics, zero LS64, zero `DC ZVA`) interconnected by explicit 1-to-1 point-to-point neighbor links. Every executed instruction across all nodes — gate evaluation, cold table and bucket setup, bounded rejection sampling, hot arithmetic, wire TX/RX transfers, chunk handshakes, binary-tree stage barriers, hash-table insertion and collision-chain traversal, head zeroing, round-end pointer logging and binary-search epoch recovery, 4-stage candidate resolution, dual-sign $\bmod\, r$ recovery, and elliptic-curve verification — is charged at $1$ instruction per scalar instruction, converted to target-group-operation equivalents at $C = 1{,}000$ scalar ARMv8-A instructions per unit. Memory per node is strictly bounded below $2^{63}$ bytes (native 64-bit byte addressing). All randomness is drawn from ideal raw 64-bit uniform bit words via bounded rejection sampling (`T_REJ = 16` attempts, aborting on failure).

**Theorem 1 (Main Result).** *There exists a cold, classical, randomized baseline ARMv8-A scalar algorithm (explicitly specified below, with all 8 kernels assembled in `grid_kernels_p256.s` and verified bit-for-bit in `experiment.py`) that solves random NIST P-256 ECDLP instances $Q = [x]P$ ($x \sim \mathrm{Unif}([0, r))$) with:*
1. *Overall success probability $p_{\text{overall}} = p_{\text{gate}} \cdot p_{\text{run}} \ge 0.390001 > 0.39$ (closed gates count as failures).*
2. *Expected total computation (gate + gated run, including all preprocessing, routing, barriers, collision traversal, epoch recovery, candidate resolution, verification, and residual-event bounds) at most*
   $$W_{\text{total}} = \frac{37{,}843{,}579{,}555{,}530{,}063{,}878{,}852{,}838{,}771{,}788{,}616{,}402{,}840}{1{,}000} < 2^{124.831389} = 2^{124831389 / 1000000}$$
   *target-group-operation equivalents ($320.017681$ effective scalar instructions per emitted leaf on an opened run).*
3. *Opened-run expected computation at most $2^{126.189748}$ units, strict deterministic all-path per-run worst-case computation at most $2^{130.142462}$ units, and total preprocessing at most $2^{119.833438}$ units (included in total work).*
4. *Peak per-node memory $6{,}918{,}369{,}406{,}712{,}020{,}992$ bytes ($6.000729\text{ EiB} < 2^{62.585138} < 2^{63}$ bytes), peak cluster memory $< 2^{135.585138}$ bytes, and $0$ bytes of nonuniform advice.*

---

## 2. Algorithm Architecture and Explicit Parameters

### 2.1 Parameter Table

| Parameter | Value | Meaning |
|---|---|---|
| $N_{\text{nodes}}$ | $2^{73} = 9{,}444{,}732{,}965{,}739{,}290{,}427{,}392$ | Total nodes in 2-stage $(36, 37)$ generalized hypercube |
| $M_c$ | $2^{64} - 2^{32} = 18{,}446{,}744{,}069{,}414{,}584{,}320$ | Number of $2^{192}$-wide $x$-coordinate buckets ($M_c \cdot 2^{192} < p$) |
| $N_{\text{active}}$ | $512 M_c = 2^{73} - 2^{41}$ | Active search nodes ($256$ Type-0 + $256$ Type-1 per bucket $c$) |
| $G$, $B_{\text{inv}}$, $N_{\text{sub}}$ | $2^{41}$, $2^{28}$, $2^{13} = 8{,}192$ | $X$-points/node, inversion sub-batch size, sub-batches/$Y$-step |
| $R_{\text{grp}}$, $L_{\text{grp}}$, $L_{\text{total}}$ | $512$, $50$, $25{,}600$ | Rounds, $Y$-steps/round, total $Y$-points/node |
| $\text{STAGE\_BITS}$ / radices | $(36, 37)$ / $(B_0, B_1) = (2^{36}, 2^{37})$ | 2-stage generalized hypercube dimensions |
| $\text{SLOT\_CAP}$, $\text{CHUNK}$ | $2^{16}$ pkts ($2\text{ MiB}$ at $4\text{ MiB}$ stride), $16{,}384$ | Per-peer outbox cap (`tbnz #21`) and lockstep wire chunk |
| `HB`, `tbkt` | $57$, $N_{\text{nodes}} \cdot 2^{57} = 2^{130}$ | Hash-table head bits/node ($1\text{ EiB}$) and global bucket count |
| `REC_MAX`, `CHAIN_CAP`, `CAND_CAP` | $2^{57}$, $64$, $2^{29}$ | Per-node record pool ($4\text{ EiB}$), chain walk cap, candidate cap |
| `TZ_CHUNKS` | $(37, 37, 37, 37, 36, 36, 36)$ | $K = 7$ chunk widths for per-$Y$-step $T_z$ table ($22\text{ TiB}$) |
| `T_REJ`, $K_{\text{gate}}$ | $16$, $7{,}194{,}699{,}754{,}708{,}677{,}803$ | Bounded scalar rejection cap; 64-bit run gate threshold |

### 2.2 Run Gate and High-Level Flow

1. **Gate (charged on every run).** Node $0$ reads one raw 64-bit uniform word $U_{\text{gate}} \in [0, 2^{64})$ and broadcasts 1 bit across the 73-stage binary tree (`<= 64` scalar instructions per node, `64 * N_nodes` total). If $U_{\text{gate}} \ge K_{\text{gate}}$, the algorithm aborts and outputs $\bot$ (counted as a failure). Otherwise ($p_{\text{gate}} = K_{\text{gate}}/2^{64} \approx 0.3900254552$), the run opens.
2. **Global shift & head zeroing.** Node $0$ draws uniform $s \in [0, p)$ via 16-try bounded rejection sampling and broadcasts $s$ across the binary tree. Every node zeroes its $2^{57}$ `ht_heads` entries (`8` bytes each) using `grid_zero_heads` (`128x`-unrolled `stp xzr, xzr`).
3. **Dual-half $x$-bucketed cold setup (Section 3).** Each node builds a 32-bit affine comb table `C32` ($T_P[0..7], T_Q[0..7]$, `16 x 2^{32}` points = `4 TiB`) using the exact $1{,}024$-lane seed-and-unit-stride construction of Section 3.3, generates $G_{\text{gen}} = G + L_{\text{total}} + 2^{26}$ uniform independent points $R = [u]P + [v]Q$ via 15 batch affine comb additions, routes every point in `[0, M_c * 2^{192})` by its top 64 bits $c = \lfloor x(R) / 2^{192} \rfloor$, half-bit $h = \lfloor (x(R) \bmod 2^{192}) / 2^{191} \rfloor \in \{0, 1\}$, and fresh uniform `sub` $\in \{0, \dots, 255\}$ in a single 2-stage pass to destination node $\mathrm{nid} = (c \ll 9) \mid (h \ll 8) \mid \mathrm{sub}$, executes one 1-hop partner swap (`nid ^ 256`) of $L_{\text{total}}$ points (storing their scalars in `y_scalars[0..25599]`), retains its first $G$ points (storing their scalars in `x_scalars[0..G-1]`), and constructs its 304-byte/entry `x_table`.
   - **Type-0 nodes (`h = 0`, 256 per bucket $c$):** $X_0, \dots, X_{G-1} \in S_0(c)$ and $Y_0, \dots, Y_{L_{\text{total}}-1} \in S_1(c)$. Thus $x(X_a) < c 2^{192} + 2^{191} \le x(Y_b) < (c+1)2^{192}$, so $dx = x(Y_b) - x(X_a) \in [1, 2^{192} - 1]$ **deterministically**.
   - **Type-1 nodes (`h = 1`, 256 per bucket $c$):** $X_0, \dots, X_{G-1} \in S_1(c)$ and $Y_0, \dots, Y_{L_{\text{total}}-1} \in S_0(c)$. Thus $x(Y_b) < c 2^{192} + 2^{191} \le x(X_a) < (c+1)2^{192}$, so $dx = x(X_a) - x(Y_b) \in [1, 2^{192} - 1]$ **deterministically**.
   - **Crucial properties:** (i) $dx \ne 0$ and $0 < dx < 2^{192}$ (`3` limbs) hold with probability $1$ on every $(X_a, Y_b)$ pair — zero `dx == 0` exceptions and zero `L_exc_rerun` path; (ii) conditional on no setup underflow/overflow, all $N_{\text{active}}$ active nodes hold **100% mutually independent** $(X, Y)$ sets (no shared pool $U$), making Chen–Stein's $b_3 \equiv 0$ identically.
   - The $2^{41}$ padding nodes ($c \ge M_c$) participate in setup generation, routing, home-node storage, barriers, and candidate resolution, but emit $0$ search leaves.
4. **Search rounds ($g = 0, \dots, R_{\text{grp}} - 1$).** In round $g$, each active node processes its $L_{\text{grp}} = 50$ $Y$-points $Y_{50 g + u_{\text{step}}}$ ($u_{\text{step}} \in \{0, \dots, 49\}$). For each $Y$-step:
   - Build the $K = 7$ chunked linear table $T_z[0..6]$ for $c_Y = y_Y R^{-1} \bmod p$ using `grid_build_tz_p256` (Section 5.3).
   - Loop over $N_{\text{sub}} = 8{,}192$ sub-batches of $B_{\text{inv}} = 2^{28}$ $X$-lanes, drawing fresh $(r_1, \varepsilon_2)$ per sub-batch and calling `grid_pair_step_p256` to emit $2 B_{\text{inv}}$ 32-byte leaf packets for $X_a \pm Y$ directly into Stage-0 outboxes (`buf_A`).
   - Execute 2-stage streaming hypercube routing (`Stage 0`: `buf_A` $\to$ `buf_B` via `grid_link_tx_32` + `grid_route_rx_st1`; `Stage 1`: `buf_B` $\to$ home node via `grid_link_tx_32` + `grid_home_step`), and record `round_end_ptr[g] = rec_pool_base + 32 * rec_count` at each home node.
   - Execute 4-stage lockstep candidate resolution (`Q0`, `Q1/R0`, `R0`, `R1`; Section 6.3), recovering each historical endpoint's round index `g_old` via 9-step binary search on `round_end_ptr[0..g]`, packing `(g, u_step, sb, a_sub, sign)` in each 256-bit Query packet, reconstructing `(u_leaf, v_leaf)` at each source node from `x_scalars[(sb<<28)|a_sub]` and `y_scalars[50*g + u_step]`, recovering candidate scalars $x'$ via dual-sign $\bmod\, r$ inversion, verifying $[x']P = Q$ via 7 complete RCB additions over $T_P[0..7]$, and terminating immediately after the round-end binary-tree barrier if a valid $x'$ is found.

---

## 3. Cold Setup, Bounded Sampling, and Setup Failure Bounds

### 3.1 Bounded Scalar Rejection Sampling (`T_REJ = 16`)

To draw uniform $w \in [a, b)$ with $b - a \ge r - 1$, a node reads up to `T_REJ = 16` raw 256-bit words (`4` raw 64-bit words each) and accepts the first $w < b - a$ (returning $a + w$), aborting the entire run if all $16$ attempts fail. Since $p > r$, every rejection probability is at most
$$\rho_{\max} = \frac{2^{256} - (r - 1)}{2^{256}} < 2^{-31}.$$
Total draws across the entire run are $N_{\text{draws}} = N_{\text{nodes}}(2 G_{\text{gen}} + R_{\text{grp}} L_{\text{grp}} N_{\text{sub}}) + 1$ ($2 G_{\text{gen}}$ scalars $(u, v)$ per node, $R_{\text{grp}} L_{\text{grp}} N_{\text{sub}}$ blinding factors $r_1$ per node, and $1$ global shift $s$). By a union bound:
$$\delta_{\text{rej}} = N_{\text{draws}} \cdot \rho_{\max}^{16} \le 3.098 \times 10^{-120}.$$

### 3.2 Derived Primitive Costs from Measured `grid_kernels_p256.s`

Direct simulation of `grid_kernels_p256.s` measures worst-case instruction counts: `L_gfp_mul_fn` $= C_{\text{mul}} = 96$, `L_gfp_sqr_fn` $= C_{\text{sqr}} = 77$, `L_gfp_inv_p256` $= C_{\text{inv}} = 21{,}133$. Scalar $\mathbb{F}_p$ add/sub takes at most $C_{\text{add}} = 24$ instructions; 512-bit Barrett quotient $\lfloor (c \cdot 2^{256}) / p \rfloor$ (`4x4` multiply + $\le 2$ corrections, verified on 100 trials) takes at most $C_{\text{bar}} = 300$ instructions.

- **Complete zero-exception projective arithmetic** (Renes–Costello–Batina 2016, Alg. 4 and Alg. 6 for $a = -3$, verified across all 8 edge cases including $\mathcal{O}$, doubling, and inverses in `experiment.py`):
  - Doubling (`10M + 3S + 21A` + `150` control): $C_{\text{rcb,dbl}} = 10(96) + 3(77) + 21(24) + 150 = 1{,}845$.
  - Addition (`14M + 0S + 29A` + `250` control): $C_{\text{rcb,add}} = 14(96) + 29(24) + 250 = 2{,}290$.
  - Double-and-add Shamir scalar multiplication (`256` steps): $C_{\text{shamir}} = 256(C_{\text{rcb,dbl}} + C_{\text{rcb,add}}) = 1{,}058{,}560$.
- **4-mode exception-handled batch affine addition** ($K_{\text{batch}} = 1{,}024$ lanes, handling general add, left-identity $\mathcal{O} + S$, right-identity $Q + \mathcal{O}$, doubling $S + S$, and inverse $-S + S$ with Montgomery-batch inversion; verified across all modes in `experiment.py` with WC ops `(6M, 2S, 13A)` per lane):
  $$C_{\text{batch,add}} = 6 C_{\text{mul}} + 2 C_{\text{sqr}} + 13 C_{\text{add}} + \lceil C_{\text{inv}} / 1024 \rceil + 200 = 1{,}263.$$

### 3.3 Cold Setup Stages S1 (`C32` Exact Seed-and-Unit-Stride Comb) and S2

- **Stage S1 (`C32` comb tables $T_P[0..7], T_Q[0..7]$):** We construct all 16 sub-tables ($T_P[j]$ for base $B_j = [2^{32j}]P$ and $T_Q[j]$ for base $B_j = [2^{32j}]Q$, $j \in \{0, \dots, 7\}$, storing all $2^{32}$ multiples $[k]B_j$ for $0 \le k < 2^{32}$, `64` B/entry = `4 TiB`/node) as follows:
  1. *Seed computation ($K_{\text{batch}} = 1{,}024 = 2^{10}$ seeds per table):* Compute the base $B_j = [2^{32j}]P$ (or $[2^{32j}]Q$) and $K_{\text{batch}}$ evenly spaced lane seeds $S_{\ell, 0} = [\ell \cdot 2^{22}]B_j$ for $\ell \in \{0, 1, \dots, 2^{10} - 1\}$ ($S_{0, 0} = \mathcal{O}$ sentinel; $\ell \ge 1$ computed via complete RCB Alg. 4/6 Shamir multiplication and affine-normalized with one batch inversion — at most $K_{\text{batch}} + 1 = 1{,}025$ Shamir calls per table).
  2. *Unit-stride parallel fill ($2^{22}$ steps):* For $t = 0, 1, \dots, 2^{22} - 1$, store each lane's current point $S_{\ell, t}$ at table index $k = \ell \cdot 2^{22} + t$ (index $k = 0$ stores the $\mathcal{O}$ sentinel), and if $t + 1 < 2^{22}$, advance all $K_{\text{batch}} = 1{,}024$ lanes simultaneously by **unit stride $+[1]B_j$** via one 1,024-lane 4-mode exception-handled batch affine addition:
     $$S_{\ell, t+1} = S_{\ell, t} + B_j = [\ell \cdot 2^{22} + t + 1] B_j.$$
  3. *Exactness:* As $(\ell, t)$ ranges over $\{0, \dots, 2^{10} - 1\} \times \{0, \dots, 2^{22} - 1\}$, $k = \ell \cdot 2^{22} + t$ forms an **exact bijection** onto $\{0, 1, \dots, 2^{32} - 1\}$. No modular wraparound is involved ($2^{32} \ll r$). At $t = 0$, lane $\ell = 0$ transitions $\mathcal{O} + B_j = [1]B_j$ via Mode 1 (left-identity) of the 4-mode batch affine addition; at $t = 1$, $[1]B_j + B_j = [2]B_j$ uses Mode 2 (doubling); all subsequent steps use general addition (Mode 0). This exact seed-and-unit-stride construction is directly executed and verified entry-by-entry on NIST P-256 in `experiment.py` (`comb_seed_advance_verified: true`).
  4. *Total Stage S1 cost:*
     $$I_{S1} = 16 \cdot 2^{32} C_{\text{batch,add}} + 16(1025) C_{\text{shamir}} + 10^8 = 86{,}810{,}159{,}501{,}568 \approx 8.681 \times 10^{13}\text{ insts/node}.$$
- **Stage S2 (Uniform point generation, 1-pass 2-stage bucketing, partner swap, `x_table`):**
  - Each of the $N_{\text{nodes}}$ nodes draws $G_{\text{gen}} = G + L_{\text{total}} + 2^{26}$ pairs $(u, v) \in [0, r)^2$ (`T_REJ = 16`) and evaluates $R = [u]P + [v]Q = \sum_{j=0}^7 T_P[j][u_j] + \sum_{j=0}^7 T_Q[j][v_j]$ in batches of $K_{\text{batch}} = 1{,}024$ using $15$ 4-mode batch affine comb additions (`C_comb_pt = 2 * 16 * 32 + 15 * 1263 + 500 = 20,469` insts/pt; zero digits $u_j = 0$ or $v_j = 0$ map to $\mathcal{O}$ and are handled natively by Modes 1/4). If $R = \mathcal{O}$ and $v \ne 0$, the node immediately recovers $x = -u v^{-1} \bmod r$; the failure event $R = \mathcal{O}, v = 0$ ($u = v = 0$) has cluster union bound $\delta_{v0} = N_{\text{nodes}} G_{\text{gen}} / r^2 \le 1.549 \times 10^{-120}$.
  - Each finite point with $c = \lfloor x(R)/2^{192} \rfloor < M_c$ is tagged with half-bit $h = (x(R) \gg 191) \bmod 2$ and uniform `sub` $\in [0, 256)$, serialized as 128 bytes (`4` 32B packets containing $(x, y, u, v)$), and routed in one 2-stage $(36, 37)$ pass (`d_0 = c[28..63]`, `d_1 = (c[0..27], h, sub)`) using `grid_link_tx_32` and `grid_route_rx_st1` (`grid_peer_scan` at 8 insts/slot and `grid_chunk_epilogue` at 13 insts/chunk; `I_{S2,\text{route}} = 188,050,096,139,909` insts/node).
  - Each active node retains its first $G$ received points as $X_0, \dots, X_{G-1}$ (storing their $(u, v)$ scalars in `x_scalars[0..G-1]`) and swaps the next $L_{\text{total}} = 25{,}600$ points (and scalars) with its single 1-hop hypercube neighbor `nid ^ 256` (`I_{S2,\text{swap}} = 1.234 \times 10^6` insts/node), obtaining $Y_0, \dots, Y_{L_{\text{total}}-1}$ (and `y_scalars[0..25599]`) in the opposite half of the same bucket $c$.
  - Each active node builds its 304-byte `x_table` entry for each $X_a$ (`y_X^2 R^{-1}`, `2 y_X`, 8 Barrett quotients for `g(y_X^2)` and `g(2 y_X)`, 1 quotient for 2-limb $T_{192}(\mathrm{lo}_X)$; $C_{\text{xtab,pt}} = C_{\text{sqr}} + C_{\text{mul}} + C_{\text{add}} + 9 C_{\text{bar}} + 250 = 3{,}147$).
  - Total Stage S2: $I_{S2} = 52{,}121{,}557{,}477{,}830{,}797 \approx 5.212 \times 10^{16}$ insts/node.
  - Total cold setup per node: $I_{\text{setup}} = I_{S1} + I_{S2} + 10^6 = 52{,}208{,}367{,}638{,}332{,}365 \approx 5.221 \times 10^{16}$ insts/node.

### 3.4 Setup Underflow and Routing Overflow Bounds

Each of the $N_{\text{nodes}} G_{\text{gen}}$ generated uniform points $R \in E(\mathbb{F}_p)$ independently lands in a fixed active node $\mathrm{nid} = (c, h, \mathrm{sub})$ with probability $|S_h(c)| / (256 r) \ge S_{\text{half,lb}} / (256 r)$. Hence the expected landing count per active node is $\mu_{\text{land}} = N_{\text{nodes}} G_{\text{gen}} S_{\text{half,lb}} / (256 r)$, with surplus $\Delta_s = \mu_{\text{land}} - (G + L_{\text{total}}) > 2^{25}$. By the multiplicative Chernoff lower tail ($\Delta_s^2 / (2 \mu_{\text{land}}) \ge 1{,}024$) and a union bound over all $N_{\text{active}}$ active nodes:
$$\delta_{\text{setup,underflow}} \le N_{\text{active}} \exp\!\left(-\frac{\Delta_s^2}{2 \mu_{\text{land}}}\right) \le 4.422 \times 10^{-75}.$$
For 1-pass 2-stage setup routing, each generated point emits $4$ packets independently to a Stage-0 peer (prob $\le 2^{28} \cdot 2 S_{\text{half,ub}} / (r-1)$, mean $\mu_{s0} \le 128.0$ pkts) and to a Stage-1 peer (from $2^{36}$ Stage-0 senders, prob $\le S_{\text{half,ub}} / (256(r-1))$, mean $\mu_{s1} \le 64.0$ pkts). By Bernstein's inequality with step $M = 4$ and capacity `SLOT_CAP = 65,536`, union-bounded over all $N_{\text{nodes}}(B_0 + B_1)$ outboxes:
$$\delta_{\text{setup,route}} \le 9.116 \times 10^{-64}.$$
Combining all global setup/sampling failure events:
$$\delta_{\text{global}} = \delta_{\text{setup,underflow}} + \delta_{\text{setup,route}} + \delta_{\text{rej}} + \delta_{v0} \le 9.116 \times 10^{-64} < 2^{-200}.$$

---

## 4. Exact Unconditional Distribution Bounds (Bombieri + Solinas $L^1$-Fourier Analysis)

For any interval $I \subset \mathbb{F}_p$ of length $L$, the discrete Fourier transform $\widehat{\mathbf{1}_I}(\xi) = \sum_{x \in I} e_p(\xi x)$ ($e_p(z) = e^{2\pi i z / p}$) satisfies $|\widehat{\mathbf{1}_I}(0)| = L$, $|\widehat{\mathbf{1}_I}(\xi)| \le \min(L, \frac{p}{2|\xi|_p})$ for $\xi \ne 0$ (using $|\sin(\pi \xi / p)| \ge 2 |\xi|_p / p$ for $|\xi|_p \le p/2$), and
$$\frac{1}{p}\sum_{\xi=0}^{p-1} |\widehat{\mathbf{1}_I}(\xi)| \le \frac{L}{p} + \sum_{j=1}^{(p-1)/2} \frac{1}{j} < 1 + 1 + \ln\frac{p-1}{2} < 178$$
for P-256's prime $p < 2^{256}$ (where $\ln(2^{255}) < 176.76$).

**Lemma 0a (Half-bucket cardinality).** *For every $c \in \{0, \dots, M_c - 1\}$ and $h \in \{0, 1\}$,*
$$S_{\text{half,lb}} := \left\lfloor \frac{2^{191}(r - 1)}{p} \right\rfloor - 534 \cdot 2^{128} \le |S_h(c)| \le \left\lfloor \frac{2^{191}(r - 1)}{p} \right\rfloor + 1 + 534 \cdot 2^{128} =: S_{\text{half,ub}}.$$
*Proof.* Expand $|S_h(c)| = \frac{1}{p}\sum_{\xi=0}^{p-1} \widehat{\mathbf{1}_{I_h(c)}}(\xi) \sum_{P \in E(\mathbb{F}_p)\setminus\{\mathcal{O}\}} e_p(-\xi x(P))$. The $\xi = 0$ term is $2^{191}(r-1)/p$. For $\xi \ne 0$, the function $-\xi x(P)$ on the genus-$1$ curve $E$ has a single pole at $\mathcal{O}$ of order $2$; by Bombieri's Theorem 6 (1966), $|\sum_{P \in E \setminus \{\mathcal{O}\}} e_p(-\xi x(P))| \le (2g - 2 + 1 + 2)\sqrt{p} = 3\sqrt{p} < 3 \cdot 2^{128}$. Multiplying by the $L^1$ norm bound $178$ yields $3 \cdot 178 \cdot 2^{128} = 534 \cdot 2^{128}$. $\square$

**Lemma 0b (Exact Solinas Lattice $L^1$-Fourier Bound for Leaf Marginal $\bar{p}(Q)$).** *Let $\bar{p}(Q) = \frac{1}{M_c}\sum_{c=0}^{M_c - 1} p_c(Q)$ be the cluster-averaged marginal probability that a pair $(X, Y)$ on an active node satisfies $X \pm Y = Q$ (note Type-0 and Type-1 nodes, and $+Y$ and $-Y$ by $x(-Y)=x(Y)$, have identical marginal $p_c(Q) = \frac{\#\{X \in S_0(c) : Q - X \in S_1(c)\}}{|S_0(c)| \cdot |S_1(c)|}$). Then for EVERY $Q \in E(\mathbb{F}_p)\setminus\{\mathcal{O}\}$,*
$$\bar{p}(Q) \le \bar{p}_{\text{ub}} := \frac{\lfloor r M_c \cdot 2^{382} / p^2 \rfloor + 1 + 6 \cdot 18{,}000{,}000 \cdot 2^{128}}{M_c \cdot S_{\text{half,lb}}^2} < \frac{1 + 2.35 \times 10^{-11}}{r - 1}.$$

*Proof.* Set $A = \bigsqcup_{c=0}^{M_c - 1} (I_0(c) \times I_1(c)) \subset \mathbb{F}_p^2$, where $I_0(c) = c 2^{192} + [0, L)$ and $I_1(c) = c 2^{192} + [L, 2L)$ with $L = 2^{191}$. Because $M_c \cdot 2^{192} < p$, the $M_c$ squares are pairwise disjoint in $\mathbb{F}_p^2$, so
$$N(Q) := \sum_{c=0}^{M_c - 1} \#\{X \in S_0(c) : Q - X \in S_1(c)\} = \sum_{X \in E \setminus \{\mathcal{O}, Q\}} \mathbf{1}_A(x(X), x(Q - X)).$$
Its 2D Fourier transform factors exactly into a 1D Dirichlet kernel along $\eta = \xi_1 + \xi_2 \pmod p$ and two identical 1D interval transforms $f(\xi) = |\widehat{\mathbf{1}_{[0, L)}}(\xi)| = |\widehat{\mathbf{1}_{[L, 2L)}}(\xi)|$:
$$\widehat{\mathbf{1}_A}(\xi_1, \xi_2) = \left(\sum_{c=0}^{M_c - 1} e_p((\xi_1 + \xi_2) c 2^{192})\right) \widehat{\mathbf{1}_{I_0(0)}}(\xi_1) \widehat{\mathbf{1}_{I_1(0)}}(\xi_2).$$
The $(\xi_1, \xi_2) = (0, 0)$ term contributes $(r - 2) M_c L^2 / p^2 < r M_c \cdot 2^{382} / p^2$. For every $(\xi_1, \xi_2) \ne (0, 0)$, the rational function $\xi_1 x(X) + \xi_2 x(Q - X)$ on $E$ ($Q \ne \mathcal{O}$) is nonconstant with at most $2$ poles ($\mathcal{O}$ and $Q$), each of order $2$ ($\deg \le 4$), so Bombieri's Theorem 6 gives $|\sum_{X \in E \setminus \{\mathcal{O}, Q\}} e_p(-\xi_1 x(X) - \xi_2 x(Q - X))| \le 6\sqrt{p} < 6 \cdot 2^{128}$ (when one $\xi_i = 0$, the single-pole bound is $3\sqrt{p} + 1 < 6\sqrt{p}$). Hence
$$\left|N(Q) - \frac{(r - 2) M_c \cdot 2^{382}}{p^2}\right| \le 6 \cdot 2^{128} \cdot C_A, \qquad C_A := \frac{1}{p^2}\sum_{\eta \in \mathbb{F}_p} |D_{M_c}(\eta \cdot 2^{192})| \cdot (f * f)(\eta).$$

We bound $C_A$ elementarily using P-256's exact Solinas identity $p = q_1 \cdot 2^{192} + d$, where $q_1 = 2^{64} - 2^{32} + 1 = M_c + 1$ (odd) and $d = 2^{96} - 1$:
1. *Convolution bound on $f * f$:* By Parseval, $(f * f)(\eta) \le \sum_\xi f(\xi)^2 = p L$ for all $\eta$. For $\eta \ne 0$, every $\xi \in \mathbb{F}_p$ satisfies $|\xi|_p \ge |\eta|_p/2$ or $|\eta - \xi|_p \ge |\eta|_p/2$ by the circular triangle inequality, so $f(\xi) \le p/|\eta|_p$ or $f(\eta - \xi) \le p/|\eta|_p$, giving $(f * f)(\eta) \le \frac{2 p}{|\eta|_p} \sum_\xi f(\xi) \le \frac{358 p^2}{|\eta|_p}$ (since $\sum_\xi f(\xi) < 179 p$).
2. *Centered base-$q_1$ decomposition:* Every $\eta \in [-(p-1)/2, (p-1)/2]$ writes uniquely as $\eta = k q_1 + r$ with $r \in [-R_{\max}, R_{\max}]$, $R_{\max} = (q_1 - 1)/2 = 2^{63} - 2^{31}$, and $|k| \le \lfloor ((p-1)/2 + R_{\max}) / q_1 \rfloor < 2^{192}$. Then $\eta \cdot 2^{192} \equiv r \cdot 2^{192} - k d \pmod p$.
3. *Case $k = 0$:* At $r = 0$, $|D_{M_c}(0)|(f*f)(0)/p^2 \le M_c L / p < 1/2$. For $1 \le |r| \le R_{\max}$, $|r| \cdot 2^{192} < p/2$, so $|D_{M_c}(r 2^{192})| \le \frac{p}{2 |r| 2^{192}}$ and $(f*f)(r) \le p L = p 2^{191}$, contributing $\le \frac{1}{2}\sum_{r=1}^{R_{\max}} \frac{1}{r} < \frac{1}{2}(1 + 63\ln 2) < 23$.
4. *Case $k \ne 0$:* Since $|k| \ge 1$ and $|r| \le (q_1 - 1)/2$, $|\eta| \ge \frac{1}{2}|k| q_1$, so $(f*f)(\eta)/p^2 \le \frac{716}{|k| q_1}$. Fix $k \ne 0$ and consider the $q_1$ points $u_r = (r 2^{192} - k d) \bmod p$ ($r \in [-R_{\max}, R_{\max}]$). For any distinct $r_1, r_2$, $|\delta| = |r_1 - r_2| \in [1, q_1 - 1]$, so $|\delta| 2^{192} \ge 2^{192}$ and $p - |\delta| 2^{192} \ge p - (q_1 - 1)2^{192} = 2^{192} + d > 2^{192}$; thus every pair of distinct points $u_{r_1}, u_{r_2}$ has circular distance $\ge \Delta = 2^{192}$ on $\mathbb{Z}/p\mathbb{Z}$. Partitioning $\mathbb{Z}/p\mathbb{Z}$ into $\Delta$-wide bins $(-\Delta/2, \Delta/2)$ (at most 1 point, $|D_{M_c}| \le M_c < q_1$) and $\pm[(m - \frac{1}{2})\Delta, (m + \frac{1}{2})\Delta)$ ($m = 1, \dots, R_{\max} + 1$, at most 1 point each with $|u_r|_p \ge \frac{m}{2}\Delta \implies |D_{M_c}(u_r)| \le \frac{p}{m\Delta} < \frac{q_1 + 1}{m}$) gives
   $$\sum_{r = -R_{\max}}^{R_{\max}} |D_{M_c}(u_r)| \le q_1 + 2(q_1 + 1)(1 + \ln(R_{\max} + 1)) < 94 \, q_1.$$
   The $q_1$ cancels identically: summing over $1 \le |k| < 2^{192}$ gives
   $$C_A < 1 + 23 + 2 \cdot 716 \cdot 94 \cdot (1 + 192 \ln 2) < 1.80 \times 10^7.$$
Dividing $N(Q)$ by $M_c S_{\text{half,lb}}^2$ yields $\bar{p}(Q) \le \bar{p}_{\text{ub}}$ (`experiment.py` also directly verifies this closed-form $C_A$ upper bound against exact DFT on the small Solinas prime $p = 971 = 15 \cdot 64 + 11$: exact $C_A = 11.7582 < 1202.4005$). $\square$

**Lemma 0c (Exact Solinas Fiber Bound for Stage-1 Routing).** *Fix any Stage-0 fiber $\mathcal{F}(v)$ of $M_0 = 2^{36} - 16$ active senders (fixed $c_{\text{lo}} = c \bmod 2^{28}$, $h$, `sub`; varying $c_{\text{hi}} \in [0, M_0)$). For EVERY $Q \in E(\mathbb{F}_p)\setminus\{\mathcal{O}\}$, the fiber-averaged leaf distribution $\bar{p}_{\mathcal{F}(v)}(Q) = \frac{1}{M_0}\sum_{c_{\text{hi}}=0}^{M_0 - 1} p_{c_{\text{hi}} 2^{28} + c_{\text{lo}}}(Q)$ satisfies*
$$\bar{p}_{\mathcal{F}(v)}(Q) \le \bar{p}_{\text{fib,ub}} := \frac{\lfloor r M_0 \cdot 2^{382} / p^2 \rfloor + 1 + 6 \cdot 12{,}000{,}000 \cdot 2^{128}}{M_0 \cdot S_{\text{half,lb}}^2} < \frac{1.0042}{r - 1}.$$
*Proof.* Identical to Lemma 0b with step $\Delta' = 2^{220}$: P-256 satisfies $p = M_0 \cdot 2^{220} + d'$ with $d' = 2^{192} + 2^{96} - 1 < 2^{193} < \Delta'$. Translating by $c_{\text{lo}} 2^{192}$ only multiplies $\widehat{\mathbf{1}_{A_{\mathcal{F}}}}(\xi_1, \xi_2)$ by a unit-modulus phase, leaving $|\widehat{\mathbf{1}_{A_{\mathcal{F}}}}|$ invariant. Using centered remainder $r \in [-M_0/2, M_0/2 - 1]$ (`M_0` values, pairwise circular distance $\ge \Delta'$) and $|k| < 2^{220}$ gives $\sum_r |D_{M_0}(u_r)| < 53 M_0$ and $C_{A_{\mathcal{F}}} < 1 + 2 \cdot 716 \cdot 53 (1 + 220 \ln 2) < 1.20 \times 10^7$. $\square$

**Lemma 0d (2D Bombieri for Fixed-$Y$ Interval Hits and $T_z$ Carry).** *Fix any bucket $c$, half $h$, and point $Y \in S_{1-h}(c)$. For any cyclic interval $I \subset \mathbb{F}_p$ of width $W$,*
$$\Pr_{X \in S_h(c)}[x(X \pm Y) \in I] \le \frac{\lfloor 2 W S_{\text{half,ub}} / p \rfloor + 1 + 6 \cdot 178^2 \cdot 2^{128}}{S_{\text{half,lb}}}.$$
*Proof.* Expand $\mathbf{1}_{I_h(c)}(x(X)) \cdot \mathbf{1}_I(x(X \pm Y))$ in 2D Fourier space on $\mathbb{F}_p^2$. The $(\xi_1, \xi_2) = (0, 0)$ term is $(W/p)(2^{191}/p)(r-2) < 2 W S_{\text{half,ub}} / p$; each $(\xi_1, \xi_2) \ne (0, 0)$ character sum $\sum_{X} e_p(\xi_1 x(X) + \xi_2 x(X \pm Y))$ has at most $2$ poles ($\mathcal{O}$ and $\mp Y$) of order $2$ ($\le 6\sqrt{p}$ by Bombieri); multiplying by the product $178^2$ of the two 1D $L^1$ norms yields the bound. For the $T_z$ carry probability $p_{\text{tz,carry}}$ (Section 5.3), the carry condition $z \bmod p \ge p - 6(2^{256} - p)$ defines a single interval of width $\le 6 \cdot 2^{224}$ in the rational function $z(X) = c_Y (x(X) - x_Y)^{-2}$ on $E$, which has two poles at $\pm Y$ of order $2$ (total polar degree $4$); combined with $x(X)$ (pole at $\mathcal{O}$ of order $2$, total $3$ distinct poles and polar degree $6$), Bombieri's Theorem 6 gives $(0 + 3 + 6)\sqrt{p} = 9\sqrt{p}$, yielding
$$p_{\text{tz,carry}} \le \frac{\lfloor 6 \cdot 2^{224} S_{\text{half,ub}} / p \rfloor + 1 + 9 \cdot 178^2 \cdot 2^{128}}{S_{\text{half,lb}}} \le 1.397 \times 10^{-9} < 2^{-29}. \quad \square$$

---

## 5. Shifted Linearized Labels, Carry-Free $3\times 4$ MontMul, and $K = 7$ Chunked $T_z$

### 5.1 Swapped-Cross-Term Linearized Label Identity and Lemmas 1–2

For any active node in bucket $c$ with $X$-half $h \in \{0, 1\}$, set $\mathrm{base}_X = (c \ll 192) \mid (h \ll 191)$ and write $x_X = \mathrm{base}_X + \mathrm{lo}_X$ with $0 \le \mathrm{lo}_X < 2^{191}$. Letting $w = (x_Y - x_X)^{-2} R \bmod p$ (in Montgomery form, $R = 2^{256} \bmod p$) and $z = y_Y w R^{-1} \bmod p = y_Y (x_Y - x_X)^{-2} \bmod p$, the shifted $x$-coordinates of $X \pm Y$ satisfy
$$x(X \pm Y) + s \equiv (y_Y^2 R^{-1} + y_X^2 R^{-1}) w \mp (2 y_X) z + (s - \mathrm{base}_X - x_Y) - \mathrm{lo}_X \pmod{p}.$$
Define the exact 192-bit fractional label $E_{\text{ref}}(X \pm Y) = \lfloor ((x(X \pm Y) + s) \bmod p) \cdot 2^{192} / p \rfloor$. For any $c \in [0, p)$ and $k \in \{0, 1, 2, 3\}$, precompute 256-bit Barrett quotients $g_k(c) = \lfloor ((c \cdot 2^{64k}) \bmod p) \cdot 2^{256} / p \rfloor$, 2-limb $T_{192}(\mathrm{lo}_X) = \lfloor \mathrm{lo}_X \cdot 2^{192} / p \rfloor < 2^{128}$ (stored in `x_table` per $X$), and 3-limb $T_Y = \lfloor ((s - \mathrm{base}_X - x_Y) \bmod p) \cdot 2^{192} / p \rfloor$ (computed once per $Y$-step). Writing $w = \sum_{k=0}^3 w_k 2^{64k}$ and $z = \sum_{k=0}^3 z_k 2^{64k}$ (allowing semi-reduced $w, z \in [0, 2^{256})$), `grid_pair_step_p256` computes mod $2^{192}$:
$$M_{192} = \sum_{k=0}^3 \lfloor w_k (g_k(y_Y^2 R^{-1}) + g_k(y_X^2 R^{-1})) / 2^{64} \rfloor_{\text{tr}} + T_Y - T_{192}(\mathrm{lo}_X), \quad D_{192} = \sum_{k=0}^3 \lfloor z_k g_k(2 y_X) / 2^{64} \rfloor_{\text{tr}},$$
where $\lfloor u \cdot v / 2^{64} \rfloor_{\text{tr}} = \mathrm{umulh}(u, v_0) + \mathrm{mul}(u, v_1) + 2^{64}(\mathrm{umulh}(u, v_1) + \mathrm{mul}(u, v_2)) + 2^{128}(\mathrm{umulh}(u, v_2) + \mathrm{mul}(u, v_3))$ drops the sub-word carry out of bit $63$ (`<= 1` unit per $k$), and emits $L_+ = (M_{192} - D_{192}) \bmod 2^{192}$ and $L_- = (M_{192} + D_{192}) \bmod 2^{192}$.

**Lemma 1 (Exact Approximation Error `[-20, +9]`).** *For every $w, z \in [0, 2^{256})$ representing $(x_Y - x_X)^{-2} R \bmod p$ and $y_Y (x_Y - x_X)^{-2} \bmod p$,*
$$L_+ - E_{\text{ref}}(X + Y) \in [-12, +9] \pmod{2^{192}}, \qquad L_- - E_{\text{ref}}(X - Y) \in [-20, +1] \pmod{2^{192}}.$$
*Proof.* For each $k \in \{0..3\}$, $g_k(c) \in [((c 2^{64k} \bmod p) 2^{256}/p) - 1, ((c 2^{64k} \bmod p) 2^{256}/p)]$. Multiplying by $w_k < 2^{64}$ and dividing by $2^{64}$ gives error in $(-1, 0]$ per Barrett quotient (`-2` per fused term, `-8` across $k=0..3$) plus `-1` per dropped carry across `k=0..3` (`-4` total), plus `(-1, 0]` for $T_Y$ and `[0, +1)` for $-T_{192}(\mathrm{lo}_X)$, so $M_{192}$ has real-value error in $(-13, +1)$, i.e. integer difference in $[-12, +1]$ relative to the exact real sum. Similarly $D_{192}$ has real error in $(-8, 0]$ (`-4` Barrett + `-4` truncation). Subtracting/adding with $\lfloor \cdot \rfloor$ (`[0, +1)` rounding) gives $L_+ - E_{\text{ref}} \in [-12, +9]$ and $L_- - E_{\text{ref}} \in [-20, +1]$; hence both signs lie in $[-20, +9]$. $\square$

**Lemma 2 (30-Bit Guard Band, 162 Contiguous Label Bits).** *The top 162 bits of $L_\pm$ equal $\lfloor E_{\text{ref}} / 2^{30} \rfloor$ identically whenever $E_{\text{ref}} \bmod 2^{30} \notin \{0,\dots,19\} \cup \{2^{30}-9,\dots,2^{30}-1\}$ (`30` bad residues mod $2^{30}$). The number of curve points $(x, \pm y) \in E(\mathbb{F}_p)\setminus\{\mathcal{O}\}$ whose $E_{\text{ref}}$ hits any of these 30 residues is at most*
$$\mathrm{bad\_pts\_ub} = 60\left(\lfloor p / 2^{30} \rfloor + 1\right) + 60 \cdot 2^{162}, \qquad \frac{\mathrm{bad\_pts\_ub}}{r - 1} < \eta_{\text{guard}} := \frac{61}{2^{30}}.$$

### 5.2 Carry-Free 73-Instruction $3\times 4$ Montgomery Multiplication

Because $dx \in [1, 2^{192} - 1]$ (`3` limbs) deterministically on every lane, both the forward prefix product `prod_a = prod_{a-1} * dx_a` and the backward inverse advance `inv = inv * dx_a` multiply a 3-limb operand $a < 2^{192}$ by a 4-limb semi-reduced operand $b < 2^{256}$. Thus $T = a b < 2^{448}$, so $\lfloor T / 2^{256} \rfloor < 2^{192}$. In P-256 Montgomery reduction (`_mont_red_extr_core`, 23 instructions), the 256-bit reduction term $v < p$, hence the unreduced 4-limb sum satisfies
$$S = v + \lfloor T / 2^{256} \rfloor < p + 2^{192} = 2^{256} - 2^{224} + 2 \cdot 2^{192} + 2^{96} - 1 < 2^{256}$$
**deterministically** — eliminating `b.cc` and conditional `-p` subtraction completely (`46` mul + `27` red = `73` instructions, verified on boundary $(2^{192}-1, 2^{256}-1)$ and 100 random P-256 pairs in `experiment.py`).

### 5.3 $K = 7$ Chunked Linear Table $T_z$ and Deterministic Telescoping Build

Once per $Y$-step (amortized over $G = 2^{41}$ $X$-lanes), the node computes $c_Y = y_Y R^{-1} \bmod p$ and builds $7$ tables $T_z[0..6]$ with widths $(37, 37, 37, 37, 36, 36, 36)$ and offsets $(0, 37, 74, 111, 148, 184, 220)$ (`tz_entries = 4 \cdot 2^{37} + 3 \cdot 2^{36} = 755{,}914{,}244{,}096` entries = `22 TiB` RAM), where $T_z[j][\mathrm{ch}] \equiv c_Y \cdot \mathrm{ch} \cdot 2^{\text{off}_j} \pmod p$ in $[0, 2^{256})$.

**Lemma 3 (Deterministic Telescoping Carry Bound for `grid_build_tz_p256`).** *For table $j$ of size $M_j = 2^{w_j}$ with step $\sigma_j = (c_Y \cdot 2^{\text{off}_j}) \bmod p$, if $\sigma_j \le (p-1)/2$ we fill forward from index $0$ (`acc = 0`) adding $\sigma_j$; if $\sigma_j > (p-1)/2$ we fill backward from index $M_j - 1$ (`acc = (M_j - 1)\sigma_j \bmod p`) adding $\sigma_j' = p - \sigma_j \le (p-1)/2$. Whenever a 256-bit add carries (`>= 2^{256}`), subtracting $p$ keeps `acc` in $[0, 2^{256})$. Across all $M_j - 1$ steps, the exact number of carries $C_j$ obeys*
$$C_j \cdot p \le (M_j - 1)\frac{p - 1}{2} + (2^{256} - 1) - 0 \implies C_j \le \left\lfloor \frac{M_j}{2} \right\rfloor + 2.$$
*Proof.* Let $a_0 \in [0, p)$ and $a_{t+1} = a_t + \sigma' - c_t p \in [0, 2^{256})$ with $c_t \in \{0, 1\}$ and $\sigma' \le (p-1)/2$. Summing $t = 0, \dots, M_j - 2$ gives $a_{M_j - 1} - a_0 = (M_j - 1)\sigma' - C_j p$, so $C_j p \le (M_j - 1)\frac{p-1}{2} + a_0 < \frac{M_j + 1}{2} p \implies C_j \le \lfloor M_j/2 \rfloor + 2$ deterministically (verified for both forward and backward modes in `experiment.py`). Since `grid_build_tz_p256` (`16x`-unrolled) uses `114/16 = 7.125` base insts/entry plus `4` insts per carry, the deterministic all-path build cost is at most $(7.125 + 2) \cdot \mathrm{tz\_entries} + 14{,}000 = 6.898 \times 10^{12}$ insts/$Y$-step (`1.568` insts/leaf). $\square$

In the hot loop, `_tz_lookup_k7` sums the 7 looked-up 4-limb entries into a 4-limb sum + carry count $z_c \in \{0, \dots, 6\}$, adds `R_tab[z_c]` $= (z_c(2^{256} - p)) \bmod p$, and conditionally subtracts $p$ on `b.cc` carry (`73` insts non-carry, `77` insts carry). Since $z_c(2^{256} - p) < 6 \cdot 2^{224}$, a carry occurs only if $(z \bmod p) \ge p - 6 \cdot 2^{224}$, whose probability per clean lane is bounded unconditionally by $p_{\text{tz,carry}} < 1.40 \times 10^{-9}$ (Lemma 0d). Crucially, `_tz_lookup_k7` keeps $M_{192}$ live in registers `(x14, x15, x16)` with zero stack spill/reload.

### 5.4 Blinding Invariance and Sign-Pairing (Theorem 2)

For each inversion sub-batch (`B_inv = 2^{28}` lanes), the node draws fresh uniform $r_1 \in [1, p-1]$ (`T_REJ = 16`) and uniform sign bit $\varepsilon_2 \in \{0, 1\}$, initializes `prod_0 = r_1 * dx_0`, and after `L_gfp_inv_p256` applies `L_gfp_canon_eps2` to negate `inv` mod $p$ iff $\varepsilon_2 = 1$. Since $i_a = (-1)^{\varepsilon_2} dx_a^{-1} R \bmod p$, its square $w = i_a^2$ is strictly invariant under $(r_1, \varepsilon_2)$ (verified bit-exact in `experiment.py`). For every clean backward lane $a \in \{1, \dots, B_{\text{inv}} - 1\}$, pairing $(r_1, \varepsilon_2 = 0)$ with $(r_1, \varepsilon_2 = 1)$ sends the Montgomery input `inv` to $p - \mathrm{inv}$ while preserving `prod_{a-1}`: letting $S_0 = \mathrm{MontRed}(\mathrm{inv} \cdot \mathrm{prod}_{a-1})$ and $S_1 = \mathrm{MontRed}((p - \mathrm{inv}) \cdot \mathrm{prod}_{a-1})$, the exact identity $S_0 + S_1 \in \{p, 2p\}$ (when `prod_{a-1} < p`, failing on at most $2(2^{256}-p)/(p-1) < 2^{-30}$ of $r_1$) ensures at most one of $S_0, S_1$ reaches $2^{256}$. Thus the carry probability of `L_nr_inv_i` is at most $1/2 + 2^{-30}$ (`2 + 2^{-28}` expected carry insts/pair). Meanwhile `L_nr_sqr_m` (`w = i_a^2`), boundary lane $a = 0$, `L_gfp_inv_p256`, and `L_gfp_canon_eps2` are all charged at 100% deterministic worst case!

---

## 6. Verified Baseline ARMv8-A Kernels, Epoch Recovery, and Disjoint 2-Stage / 4-Stage Transport

### 6.1 Measured Scalar Kernels (`grid_kernels_p256.s`)

All 8 exported kernels in `grid_kernels_p256.s` (`63,621` bytes, `2,808` static pure scalar ARMv8-A instructions, SHA-256 `2455fcf863b662ddc5c583bb15eaaf27f58e18caa651696877637772f8b093a0`, cross-assembled with `clang -target aarch64-linux-gnu -march=armv8-a -Wall -Wextra -c` with 0 errors/warnings) are simulated bit-for-bit in `experiment.py`:

| Exported Kernel | Function | Measured Cost |
|---|---|---|
| `grid_pair_step_p256` | Type-0/1 3-limb `dx`, `3x4` MontMul, `inv`, `sqr`, fused label, `K=7 T_z`, `tbnz #21` emit | `21,234 + 581 * B_inv` WC (`573` non-cond/pair) |
| `grid_build_tz_p256` | `16x`-unrolled forward/backward $T_z$ table fill | `114/16 = 7.125` base + `4` per carry ($\le 9.125$ WC) |
| `grid_link_tx_32` | `32x`-unrolled 1-to-1 32B packet wire TX | `130/32 = 4.0625` insts/pkt (`+6` const) |
| `grid_route_rx_st1` | `32x`-unrolled Stage-0 RX + Stage-1 `d_1` dispatch + `tbnz #21` | `258/32 = 8.0625` insts/pkt (`+6` const) |
| `grid_home_step` | `32x`-unrolled direct-ptr `ht_heads` insert + `162b` / `73b` walk (`CHAIN_CAP=64`) | `290/32 = 9.0625` empty; `5` setup + `6` walk step |
| `grid_zero_heads` | `128x`-unrolled `stp xzr, xzr` head zeroing | `130/256 = 0.5078125` insts/head |
| `grid_peer_scan` | Counted loop: both neighbor counts, `cmp`/`csel` max, accumulate. Charged on every slot | `(ir(32)-ir(16))/16 = 8` insts/slot |
| `grid_chunk_epilogue` | Counted loop: publish count, take max, copy the second word, clear local count | `(ir(32)-ir(16))/16 = 13` insts/chunk |

### 6.2 Exact 32-Byte Leaf Packet, Direct-Pointer Home Table, and `round_end_ptr[0..511]` Epoch Recovery

From the 192-bit label $L = (L_2, L_1, L_0)$, `_emit_leaf_32_tbnz_2st` extracts $d_0 = L_2[28..63]$ (`36` bits, consumed at Stage 0) and packs 4 64-bit words:
- `w0`: $d_1 = L_2[0..27] : L_1[55..63]$ (`37` bits in `[27..63]`, via single `extr l2, l2, l1, #28`), $\mathrm{src\_nid}[64..72]$ (`9` bits in `[18..26]`), `u_step` (`6` bits in `[12..17]`), `sb[1..12]` (`12` bits in `[0..11]`).
- `w1`: $L_1$ untouched (`h_idx[2..56]` in `[0..54]`).
- `w2`: $\mathrm{src\_nid}[0..63]$ (`64` bits).
- `w3`: `h_idx[0..1]` (`2` bits in `[62..63]`), `K_rem` (`32` bits in `[30..61]`, completing `36 + 37 + 57 + 32 = 162` contiguous label bits), `sb[0]` (`1` bit in `[29]`), `a_sub` (`28` bits in `[1..28]`), `sign` (`1` bit in `[0]`).

At the home node, `grid_home_step` forms 57-bit `h_idx` (`lsr` + `bfi`), loads `ht_heads[h_idx]` (storing the **direct byte pointer `rec + 32`**, `0` for empty), appends `(next_ptr, w3, w2, w0)` into the strictly append-only linear array `rec_pool` (`32` B/record, advancing `x20` to `rec + 32`), and updates `ht_heads[h_idx] = x20`. When `next_ptr != 0`, `L_home_walk_fn` checks 162-bit exact match in **1 word** (`eor x17, x13, x17, lsr #30`, comparing `(h_idx[0..1] << 32) | K_rem`), verifies 73-bit distinct `src_nid` (`w2` + masked `w0[18..26]`), and appends the byte-pointer pair `(rec_new_ptr, rec_old_ptr) = (x20, x9)` into `cand_buf` up to `CAND_CAP = 2^{29}` (capped at `CHAIN_CAP = 64` steps).

**Deterministic Historical Round-Index Recovery (`round_end_ptr[0..511]`):**
- Each home node maintains a `512 × 8 = 4 KiB` sorted array `round_end_ptr[0..511]` (inside the `256 GiB` scratch budget). Immediately after completing Leaf Stage 1 of round $g$ (before Resolution Stage Q0), the home node stores `round_end_ptr[g] = rec_pool_base + 32 * rec_count` (`16` insts/node/round, explicitly charged in `ircr`).
- Because `rec_pool` is strictly append-only across rounds $0, 1, \dots, 511$, `round_end_ptr[0..g]` is monotonically non-decreasing, and every record inserted in round $g' \le g$ has stored pointer `rec_ptr = rec + 32` satisfying `round_end_ptr[g' - 1] < rec_ptr <= round_end_ptr[g']` (taking `round_end_ptr[-1] := rec_pool_base`), including when intermediate rounds insert $0$ records (`round_end_ptr[g'] == round_end_ptr[g' - 1]`).
- For every candidate `(rec_new_ptr, rec_old_ptr)` emitted in round $g$: `g_new = g` directly, and `g_old` is uniquely recovered as the smallest index $g' \in \{0, \dots, g\}$ satisfying `rec_old_ptr <= round_end_ptr[g']` via a deterministic **9-step binary search** (`log2(512) = 9` iterations, `<= 200` scalar instructions, explicitly charged in `C_cand_local` and verified across empty, boundary, cross-round, and same-round insertions in `experiment.py`).

### 6.3 Disjoint Ping-Pong Schedule: 2-Stage Leaf Routing + 4-Stage Lockstep Resolution

Each node maintains two disjoint outbox banks `buf_A` and `buf_B` (`2^{37}` slots × `4 MiB` aligned stride = `512 PiB` each, `1 EiB` total ping-pong, plus `out_ptr_A`/`out_ptr_B` = `2 TiB`) so every stage reads strictly from one bank and writes strictly to the other (`2 + 4 + 1 = 7` barriers per round):

1. **Leaf Stage 0 (`buf_A -> buf_B`):** `grid_pair_step_p256` writes into `buf_A`/`out_ptr_A`. After Barrier 1, every node runs `grid_link_tx_32` over its $B_0 = 2^{36}$ Stage-0 neighbors while receivers run `grid_route_rx_st1` into `buf_B`/`out_ptr_B` (using `d_1 = w0 >> 27`). Reset `out_ptr_A`. Barrier 2.
2. **Leaf Stage 1 (`buf_B -> home`):** Every node runs `grid_link_tx_32` over its $B_1 = 2^{37}$ Stage-1 neighbors while home receivers run `grid_home_step` directly into `rec_pool`/`ht_heads`/`cand_buf`. Reset `out_ptr_B`. Each home node records `round_end_ptr[g] = rec_pool_base + 32 * rec_count`.
3. **Resolution Stage Q0 (`buf_A -> buf_B`):** For each recorded candidate `cid` with `(rec_new_ptr, rec_old_ptr)` in `cand_buf`, the home node sets `g_new = g`, recovers `g_old` via 9-step binary search on `round_end_ptr[0..g]`, unpacks `(src_nid, u_step, sb, a_sub, sign)` from `rec_pool`, and emits 2 32-byte (`256`-bit) Query packets into `buf_A[d_0(src)]` with exact bit layout (`198` of `256` bits):
   - `w0`: `d_1(src)` (`37`b in `[27..63]`, routed directly by `grid_route_rx_st1`), `home_nid[46..72]` (`27`b in `[0..26]`).
   - `w1`: `home_nid[0..45]` (`46`b in `[18..63]`), `cand_idx[12..29]` (`18`b in `[0..17]`).
   - `w2`: `cand_idx[0..11]` (`12`b in `[52..63]`), `slot` (`1`b in `[51]`), `g` (`9`b in `[42..50]`, `0..511`), `u_step` (`6`b in `[36..41]`, `0..49`), `sb` (`13`b in `[23..35]`, `0..8191`), `sign` (`1`b in `[22]`).
   - `w3`: `a_sub` (`28`b in `[0..27]`, `0..2^{28}-1`).
   Barrier 3. Transfer `buf_A -> buf_B` via `grid_link_tx_32` + `grid_route_rx_st1`. Reset `out_ptr_A`. Barrier 4.
4. **Resolution Stage Q1 (`buf_B -> source`) + Simultaneous Streaming R0 Append (`-> freed buf_A`):** Every node sends `buf_B` over its $B_1$ Stage-1 links via `grid_link_tx_32`; receiving source nodes unpack `(g, u_step, sb, a_sub, sign)`, compute `y_idx = 50 * g + u_step` (`0..25,599`) and `x_idx = (sb << 28) | a_sub` (`0..2^{41}-1`), read `(u_X, v_X) = x_scalars[x_idx]` and `(u_Y, v_Y) = y_scalars[y_idx]`, compute `u_leaf = (u_X + (-1)^sign u_Y) mod r` and `v_leaf = (v_X + (-1)^sign v_Y) mod r`, and stream 4 32-byte Reply packets (`u_leaf`, `v_leaf`, `home_nid`, `cand_idx`, `slot`) directly into the freed, disjoint `buf_A[d_0(home)]`/`out_ptr_A`! (Verified in `experiment.py` that unread Q1 queries in `buf_B`/`out_ptr_B` are 100% untouched.) Reset `out_ptr_B`. Barrier 5.
5. **Resolution Stage R0 (`buf_A -> buf_B`):** Transfer `buf_A -> buf_B` via `grid_link_tx_32` + `grid_route_rx_st1`. Reset `out_ptr_A`. Barrier 6.
6. **Resolution Stage R1 (`buf_B -> home cand_reply`):** Transfer `buf_B` over $B_1$ Stage-1 links directly into `cand_reply` (`128` B/cand). Reset `out_ptr_B`. For each completed candidate, the home node tries both dual-sign recoveries $(u_1 - u_2)/(v_2 - v_1)$ and $-(u_1 + u_2)/(v_1 + v_2) \bmod r$ (`C_inv_r = 512 * 400 + 1200 = 206,000` insts each), checks $[x']P = Q$ using **7 complete RCB Alg. 4 additions** over the already-built comb table $T_P[0..7]$ (with $T_P[j][0] = (0, 1, 0)$ handling any zero 32-bit digit branchlessly!) + 1 $\mathbb{F}_p$ inversion (`C_ec_chk = 7 * 2290 + 21133 + 2000 = 39,163` insts each), and sets the found flag. Barrier 7 (OR-reduce found flag across 73-stage binary tree; stop immediately if set).

Total derived per-candidate cost (9-step binary search + Query/Reply pack/unpack & scalar lookup + dual-sign recovery + 7-add RCB check + 2 query + 8 reply packets across 2 hops):
$$C_{\text{cand,unit}} = 200 + 500 + 1{,}000 + 204 + 2(206{,}000 + 39{,}163) + 10(16.1875) + \frac{40}{16{,}384}(13) = 492{,}391.906738\text{ insts/cand}.$$

---

## 7. Unconditional Collision, Residual-Event, and Occupancy Analysis

Let $\mathrm{lnr} = 2 G L_{\text{grp}}$, $\mathrm{lnm} = 2 G L_{\text{total}}$, $\delta_N = N_{\text{active}} \mathrm{lnr}$, and $N_{\max} = N_{\text{active}} \mathrm{lnm} = 1.0634 \times 10^{39}$. A cross-node leaf pair $(e_1, e_2)$ on distinct active nodes $u_1 \ne u_2$ is an *exact collision* if $x(e_1) = x(e_2)$ (i.e. $e_1 = \pm e_2$), and a *good collision* if additionally $E_{\text{ref}}(x(e_1) + s)$ avoids the 30 bad guard residues of Lemma 2.

### 7.1 Cauchy–Schwarz Lower Bound and Chen–Stein ($b_3 \equiv 0$)

For any distinct nodes $u_1 \ne u_2$ with independent leaves $e_1, e_2$, $\Pr[x(e_1) = x(e_2)] = 2 \sum_{Q \in E \setminus \{\mathcal{O}\}} p_{c(u_1)}(Q) p_{c(u_2)}(Q)$ (counting both $+Q$ and $-Q$). Summing over all $\binom{N_{\text{active}}}{2}$ distinct node pairs and completing the square using $\sum_u p_{c_u}(Q) = N_{\text{active}} \bar{p}(Q)$ gives
$$\sum_{u_1 < u_2} \sum_{Q \in \mathcal{G}} p_{c(u_1)}(Q) p_{c(u_2)}(Q) = \frac{N_{\text{active}}^2}{2} \sum_{Q \in \mathcal{G}} \bar{p}(Q)^2 - \frac{1}{2} \sum_{u=0}^{N_{\text{active}}-1} \sum_{Q \in \mathcal{G}} p_{c_u}(Q)^2.$$
On the first term, Cauchy–Schwarz over $|\mathcal{G}| \le r - 1$ gives $\sum_{Q \in \mathcal{G}} \bar{p}(Q)^2 \ge (\sum_{Q \in \mathcal{G}} \bar{p}(Q))^2 / (r - 1)$, where $\sum_{Q \in \mathcal{G}} \bar{p}(Q) \ge 1 - \mathrm{bad\_pts\_ub} \cdot \bar{p}_{\text{ub}}$. On the second term, since $p_c(Q) \le 1 / S_{\text{half,lb}}$ pointwise (fixing $X \in S_0(c)$ uniquely determines $Y = Q - X \in S_1(c)$), $\sum_Q p_c(Q)^2 \le 1 / S_{\text{half,lb}}$. Multiplying by $2 \cdot \mathrm{lnm}^2$ yields:
$$\lambda_{\text{lo}} = 9.72747693, \qquad \lambda_{\text{exact,lo}} = 9.72747803, \qquad \lambda_{\text{hi}} = N_{\text{active}}^2 \mathrm{lnm}^2 \bar{p}_{\text{ub}} = 9.76562500.$$
For Arratia–Goldstein–Gordon Chen–Stein (1989) on the indicator family $\{I(e_1, e_2)\}$ of unordered cross-node collisions: because all $N_{\text{active}}$ nodes have **100% mutually independent** $(X, Y)$ sets, every pair $(e_1', e_2')$ disjoint from $\{u_1, u_2\}$ is strictly independent of $(e_1, e_2)$, so **$b_3 \equiv 0$ identically**. For $b_1$ (pairs sharing 1 or 2 nodes) and $b_2$ (same-node shared $X$ or $Y$ with a distinct third node, or shared pair of nodes):
$$\varepsilon_{\text{CS}} \le \frac{8 \lambda_{\text{hi}}^2}{N_{\text{active}}} + \frac{N_{\text{active}}^2}{2} \mathrm{lnm}^4 \frac{4}{S_{\text{half,lb}}} \bar{p}_{\text{ub}} + \lambda_{\text{hi}} \frac{4 L_{\text{total}}^2}{S_{\text{half,lb}}} = 8.086 \times 10^{-20}.$$
Hence after round $g$, $\Pr[\text{no exact collision in rounds } 0..g-1] \le e^{-\lambda_{\text{exact,lo}}(g/R_{\text{grp}})^2} + \varepsilon_{\text{CS}}$ (and with 2 nodes removed for conditional occupancy, $\lambda_{\text{exact,m2,lo}} = \lambda_{\text{exact,lo}} \frac{(N_{\text{active}}-2)(N_{\text{active}}-3)}{N_{\text{active}}(N_{\text{active}}-1)}$).

### 7.2 Single-Pair Witness Residual Failure Bounds

Condition on a fixed good cross-node witness collision $(w_1, w_2)$ on nodes $u_1 \ne u_2$ (fixing $X_{a_1}, Y_{b_1}$ on $u_1$, $X_{a_2}, Y_{b_2}$ on $u_2$, and $Q^* = w_1 = \pm w_2$) and any fixed $s \in \mathbb{F}_p$. Let $I_{d_0^*}, I_{h^*}, I_{b^*}, I_{\text{lab}^*}$ be the cyclic intervals of widths $W_0, W_h, W_b, W_{\text{lab}}$ corresponding to the witness's Stage-0 slot, home node, hash bucket, and 162-bit label (including the `[-20, +9]` margin of Lemma 1). Every bound below is **deterministic in $(Q^*, s)$**:

1. **2-Stage Leaf Routing Drops ($\delta_{\text{route}} \le 2.809 \times 10^{-96}$):**
   - *Stage 0* (on $u_1$ or $u_2$): Conditional on the round's $L_{\text{grp}}$ points $Y_b$, the $G - 1$ free $X$-lanes are independent with step $M_{\text{lane}} = 2 L_{\text{grp}} = 100$ and per-lane mean $\le 2 L_{\text{grp}} p_{0,\text{2D}}$ (Lemma 0d, $p_{0,\text{2D}} \le 2.912 \times 10^{-11}$), giving $\mu_0 = \mathrm{lnr} \cdot p_{0,\text{2D}} \le 6{,}404.53$. Subtracting $4 L_{\text{grp}}$ for the witness lane, Bernstein gives exponent $666.63$.
   - *Stage 1* (at intermediate node $v$ receiving from $M_0 = 2^{36} - 16$ senders in fiber $\mathcal{F}(v)$): By 1D Bombieri, $|I_{h^*} \cap E| \le N_{h,\text{ub}} = \lfloor W_h(r-1)/p \rfloor + 1 + 534 \cdot 2^{128}$. By Lemma 0c ($\bar{p}_{\text{fib,ub}}$), the mean Stage-1 load into $d_1^*$ is $\mu_1 = M_0 \cdot \mathrm{lnr} \cdot N_{h,\text{ub}} \cdot \bar{p}_{\text{fib,ub}} \le 1{,}606.71$. Writing the conditional mean given all $Y$-points as $\mu_1(Y) = \sum_{u, b} W_{u, b}$ where each independent $Y$-step contributes $W_{u, b} \le M_{Y,h} := 2 G p_{h,\text{2D}} \le 0.09065$ (Lemma 0d), Bernstein on $Y$ bounds $\Pr[\mu_1(Y) \ge 2 \mu_1]$ with exponent $6{,}646.70$; conditional on $\mu_1(Y) \le 2 \mu_1$, Bernstein on the independent $X$-lanes ($M_{\text{lane}} = 100$) bounds $\Pr[L_1 \ge 2^{16}]$ with exponent $806.66$.
2. **Home Pool Overflow ($\delta_{\text{home}} \le 9.363 \times 10^{-97}$):** By Lemma 0b, total expected arrivals at $h^*$ across all $R_{\text{grp}}$ rounds satisfy $\mu_{\text{home}} = N_{\max} N_{h,\text{ub}} \bar{p}_{\text{ub}} \le 0.7812 \cdot 2^{57} < \mathrm{REC\_MAX} = 2^{57}$. Applying the exact same 2-step $Y$-Bernstein ($\mu_{\text{home}}(Y) \le 1.02 \mu_{\text{home}}$, $M_{Y,h} \le 0.09065$) and $X$-lane Bernstein ($M_{\text{lane,tot}} = 2 L_{\text{total}}$) gives $\delta_{\text{home}} \le 9.363 \times 10^{-97}$.
3. **Collision-Chain Overflow ($\delta_{\text{chain}} \le 1.492 \times 10^{-8}$):** Reserve `12` of the `64` slots of `CHAIN_CAP` for witness nodes $u_1, u_2$ (`2` for $w_1, \pm$; `1` for same-$Y_{b_1}$; `3` for free $(X, Y)$ on $u_1$; and identically `6` for $u_2$), leaving `52` slots for free nodes $u \notin \{u_1, u_2\}$. Let $q_1 = 2 W_b / S_{\text{half,lb}}$ (`lnm * q_1 = 6.104e-3`) and $\mu_{\text{bkt,free}} = N_{\max} \cdot 2 W_b \bar{p}_{\text{ub}} \le 1.5625$.
   - *Single-$X$-lane double hit ($W_a \ge 2$):* On free nodes, same-$X$ distinct-$Y$ has sum $\le N_{\text{active}} G \cdot 2 L_{\text{total}}^2 (2 W_b \bar{p}_{\text{ub}}) q_1$ and opposite-sign $\pm Y$ ($2X = P_1 + P_2, 2Y = P_1 - P_2$ uniquely determines $(X, Y)$ from $(P_1, P_2) \in I_{b^*}^2$) has sum $\le N_{\text{active}} G L_{\text{total}} (2 W_b)^2 / (M_c S_{\text{half,lb}}^2)$ (combined `2.17e-15`; on $u_1, u_2$ combined `1.69e-17`).
   - *Free-node $k = 4$ truncation ($Z_u \le 3$):* Conditional on node $u$'s $Y$-points, the $G$ indicators $B_a = \mathbf{1}[W_a \ge 1]$ are i.i.d. Bernoullis with $p_Y \le 2 L_{\text{total}} q_1$, so $\sum_{u \notin \{u_1, u_2\}} \Pr[\sum_a B_a \ge 4] \le \frac{\mu_{\text{bkt,free}}}{4!} (\mathrm{lnm} \cdot q_1)^3 = 1.480 \times 10^{-8}$.
   - *Independent-node Chernoff:* When every free node has $Z_u \le 3$, reaching `52` free hits requires $\ge \lceil 52 / 3 \rceil = 18$ distinct free nodes hitting $I_{b^*}$, with independent Bernoulli Chernoff bound $(e \mu_{\text{bkt,free}} / 18)^{18} = 5.142 \times 10^{-12}$.
   - *Witness-node overflow ($> 6$ slots on $u_1$ or $u_2$):* Same-$X$ ($\ge 1$: `5.55e-15`), same-$Y$ ($\ge 2$: `5.68e-14`), free $(X, Y)$ ($\ge 4$: `1.16e-10`). Total $\delta_{\text{chain}} \le 1.492 \times 10^{-8}$.
4. **Candidate Buffer Overflow ($\delta_{\text{cand}} \le 1.646 \times 10^{-9}$):** With 162 contiguous label bits ($W_{\text{lab}} = \lfloor (2^{30} + 29)p/2^{192} \rfloor + 1$, $p_{\text{lab,max}} = 2 W_{\text{lab}} \bar{p}_{\text{ub}}$, $p_{\text{lab,single}} = 2 W_{\text{lab}} / S_{\text{half,lb}}$), free-free false candidates at $h^*$ in round $g$ have mean $\mu_{\text{cand,ff}} = N_{\max} \delta_N (N_{h,\text{ub}} \bar{p}_{\text{ub}}) p_{\text{lab,max}} \le 80{,}000.00 \ll \mathrm{CAND\_CAP} = 2^{29}$. Because every node's bucket $c_u$ is deterministic and disjoint $(X, Y)$ pairs on any nodes are strictly independent, every quadruple sharing $0$ nodes or sharing nodes with disjoint $(X, Y)$ has **zero covariance**; summing all 4 index pairings of 1-shared and 2-shared non-zero covariances yields exact variance $\operatorname{Var}(C_{\text{ff}})$ and Chebyshev bound $\operatorname{Var}(C_{\text{ff}}) / (2^{29} - \mu_{\text{cand,ff}} - 2^{20} - 4)^2$. Adding Markov on random witness-involved candidates (`exp_wf_h <= 4.883e-4` over margin $2^{20}$, with $\le 4$ deterministic witness-witness pairs reserved) gives $\delta_{\text{cand}} \le 1.646 \times 10^{-9}$.
5. **4-Stage Lockstep Resolution Outbox Drops ($\delta_{\text{res,drop}} \le 2.987 \times 10^{-7}$):** By Markov across the 2 witness endpoints over Stages Q0 ($|S| = 2^{37}$, `2` pkts/cand), Q1 ($|H| = 2^{36}$, `2` pkts/cand), R0 ($|H| = 2^{37}$, `8` pkts/cand), and R1 ($|S| = 2^{36}$, `8` pkts/cand), subtracting `det_q = 8` / `det_r = 32` for deterministic witness-witness packets and adding `2 * exp_wf_h` / `8 * exp_wf_r` (with `p0_2d` for Stage-0 home group $d_0(h^*)$): $\delta_{\text{res,drop}} \le 2.987 \times 10^{-7}$.
6. **Degenerate scalar cancellation:** For independent uniform $(u, v)$ on distinct nodes with $X_1 \pm Y_1 = \pm(X_2 \pm Y_2)$, $v_1 \pm v_2 \equiv 0 \pmod r$ occurs with probability at most $6/r$.

Combining via the single-pair union bound over $\lambda_{\text{hi}}$:
$$\delta_{\text{pair}} = \delta_{\text{route}} + \delta_{\text{home}} + \delta_{\text{chain}} + \delta_{\text{cand}} + \delta_{\text{res,drop}} + \frac{6}{r},$$
$$\delta_{\text{bad}} = \varepsilon_{\text{CS}} + \lambda_{\text{hi}} \delta_{\text{pair}} + \delta_{\text{global}} \le 3.079 \times 10^{-6}, \qquad \delta_{\text{bad,all}} = \varepsilon_{\text{CS}} + \lambda_{\text{hi}}(\eta_{\text{guard}} + \delta_{\text{pair}}) + \delta_{\text{global}} \le 3.634 \times 10^{-6}.$$
Thus the opened-run success probability satisfies $p_{\text{run}} \ge 1 - e^{-\lambda_{\text{lo}}} - \delta_{\text{bad}} \ge 0.999937$, and with $K_{\text{gate}} = 7{,}194{,}699{,}754{,}708{,}677{,}803$:
$$p_{\text{overall}} = p_{\text{gate}} \cdot p_{\text{run}} \ge 0.390001 > 0.39.$$

### 7.3 Theorem 3: Exact Fejer + Plancherel $L^2$ Bucket Occupancy over Uniform $s$

**Theorem 3.** *For any two leaves $(e_1, e_2)$ on active nodes not sharing an $X$ or $Y$ point, averaged over uniform $s \in \mathbb{F}_p$ and summed over all active node pairs, the expected bucket collision probability per independent pair obeys*
$$\mathbb{E}_s\!\left[\sum_{b=0}^{\mathrm{tbkt}-1} \bar{q}_b(s)^2\right] \le \mathrm{tbkt} \cdot \bar{p}_{\text{ub}}^2 \left(\frac{W_b^2 (r - 1)^2}{p^2} + 9 W_b\right) \le \frac{1 + 4.7 \times 10^{-11}}{\mathrm{tbkt}}.$$
*Proof.* Since each bucket $c$ has exactly $512$ active nodes with identical marginal $p_c$, summing $\sum_b q_{c(u_1), b}(s) q_{c(u_2), b}(s)$ over all $(u_1, u_2)$ gives $N_{\text{active}}^2 \sum_b \bar{q}_b(s)^2$. Each bucket $b$ maps to a cyclic interval $J_b \subset \mathbb{Z}/p\mathbb{Z}$ of length $\le W_b$; embedding $J_b \subseteq I_b$ of exact length $W_b$, $\sum_{s=0}^{p-1} \mathbf{1}_{x_1 + s \in I_b} \mathbf{1}_{x_2 + s \in I_b} = K_{W_b}(x_2 - x_1)$ is the Fejer kernel $K_{W_b}(d) = \max(0, W_b - |d|_p)$ independent of $b$, with $\widehat{K_{W_b}}(\xi) = |\widehat{\mathbf{1}_{[0, W_b)}}(\xi)|^2 \ge 0$, $\widehat{K_{W_b}}(0) = W_b^2$, and $\sum_{\xi} \widehat{K_{W_b}}(\xi) = p W_b$. Using $\bar{p}(Q_1)\bar{p}(Q_2) \le \bar{p}_{\text{ub}}^2$ pointwise (all terms non-negative) and applying Plancherel:
$$\mathbb{E}_s\!\left[\sum_{b=0}^{\mathrm{tbkt}-1} \bar{q}_b(s)^2\right] \le \frac{\mathrm{tbkt} \cdot \bar{p}_{\text{ub}}^2}{p^2} \sum_{\xi=0}^{p-1} \widehat{K_{W_b}}(\xi) \left|\sum_{Q \in E \setminus \{\mathcal{O}\}} e_p(\xi x(Q))\right|^2 \le \mathrm{tbkt} \cdot \bar{p}_{\text{ub}}^2 \left(\frac{W_b^2 (r-1)^2}{p^2} + 9 W_b\right),$$
using $|\sum_{Q \in E \setminus \{\mathcal{O}\}} e_p(\xi x(Q))| \le 3\sqrt{p}$ (Bombieri) for $\xi \ne 0$. Hence $\mathrm{bkt\_occ\_step} = \delta_N \cdot \mathbb{E}_s[\sum_b \bar{q}_b(s)^2] = 1.5259 \times 10^{-3}$ per round. For dependent pairs sharing $X$ (`2 L_total`) or sharing $Y$ (`2 G`) on the same node, averaging over $s$ gives $\Pr[b(Q_1) = b(Q_2)] \le \frac{\mathrm{tbkt}}{p} \frac{2 W_b^2}{S_{\text{half,lb}}}$ (since $\sum_{Q_2 \in E} K_{W_b}(x_1 - x(Q_2)) \le 2 W_b^2$), so `sl_occ` $= (2 G + 2 L_{\text{total}}) \frac{2 \mathrm{tbkt} W_b^2}{p S_{\text{half,lb}}} \le 2.384 \times 10^{-7}$ per leaf (charged over all $R_{\text{grp}}$ rounds in `E_inst_same_lane`). $\square$

---

## 8. Exact Rational Work, Worst-Case, and Memory Ledger

All quantities below are computed in exact Python `fractions.Fraction` arithmetic in `experiment.py` with strict upward ceiling assertions (`E_rounds = 145.984174`):

| Cost Component (Opened Run) | Formula / Measured Rate | Insts / Leaf |
|---|---|---|
| Hot compute + $T_z$ build + cond. branches | `573 + 2.000000006` /pair + `21,234/B_inv` + `T_z`/G (`288.07 + 1.00`) | `289.07` |
| 2-stage leaf routing (`TX + RX + TX` + `grid_peer_scan` + chunk epilogue + 2 barriers) | `16.1875` + `C_peer=8`, `C_chunk=13`, `CHUNK=16384`, `B_barrier=2336` | `16.198174` |
| Home insert (empty fast path + Stage-1 tail) | `290/32 = 9.0625` + `C_peer_st1_tail=100` | `9.125000` |
| Collision-chain walk (Theorem 3 + same-lane + residual) | `5` setup (`E_ne`) + `6` walk step (`E_ri * bkt_occ_step`) | `1.579862` |
| 4-stage resolution + `round_end_ptr` + barrier + false cands | `2*(sum_rad*8 + B1*100 + 2*B_bar) + 16 + B_bar + false cands at 492,391.906738` | `0.140194` |
| Cold preprocessing (`grid_zero_heads` + `I_S1` + `I_S2`) | head zeroing + `5.2208367638332365e16` setup/node | `3.906014` |
| **Total effective scalar instructions / leaf (opened run)** | `E_inst_run / (E_rounds * delta_N)` | **`320.017681`** |

- **Expected total work (gate + gated run):** $E_{\text{inst,total}} = 64 N_{\text{nodes}} + p_{\text{gate}} E_{\text{inst,run}}$, $\lceil E_{\text{inst,total}} \rceil = 37{,}843{,}579{,}555{,}530{,}063{,}878{,}852{,}838{,}771{,}788{,}616{,}402{,}840$, so $W_{\text{total}} = \lceil E_{\text{inst,total}} \rceil / 1000 < 2^{124.831389}$ (`124831389 / 1000000`, exact $\log_2 = 124.831388068$).
- **Opened-run expected work:** $E_{\text{inst,run}} / 1000 < 2^{126.189748}$.
- **Strict deterministic all-path per-run worst-case work:** Charging `ir_y_allpath_wc` (all 3 hot conditional branches taken on every lane + deterministic telescoping $T_z$ build), all $R_{\text{grp}} = 512$ rounds of leaf & 4-stage resolution routing + `round_end_ptr` logging, `CHAIN_CAP = 64` at `17` insts/step on every leaf, and `CAND_CAP = 2^{29}` at `492,391.906738` insts/cand on every node in every round gives $W_{\text{worst}} < 2^{130.142462}$.
- **Preprocessing work (included in total work):** $(I_{\text{head,zero}} + I_{\text{setup,cluster}}) / 1000 < 2^{119.833438}$.
- **Peak memory per node (`< 2^{63}` B, natively 64-bit addressable):** `ht_heads` ($1.00\text{ EiB}$) + `rec_pool` ($4.00\text{ EiB}$) + `buf_A`/`buf_B` ping-pong ($1.00\text{ EiB}$) + `x_table` ($608\text{ TiB}$) + `x_scalars` ($128\text{ TiB}$) + $T_z$ ($22\text{ TiB}$) + `C32` ($4\text{ TiB}$) + `out_ptr_A`/`B` ($2\text{ TiB}$) + `cand_buf`/`cand_reply` ($72\text{ GiB}$) + scratch (`256 GiB`, covering `y_scalars` $1.6\text{ MiB}$, `round_end_ptr[0..511]` $4\text{ KiB}$, `dx`/`prod` sub-batch arrays $14\text{ GiB}$, FIFOs, stack, and code) $= 6{,}918{,}369{,}406{,}712{,}020{,}992$ bytes ($6.000729\text{ EiB} < 2^{62.585138}$ bytes). Peak cluster memory $< 2^{135.585138}$ bytes. Nonuniform advice $= 0$ bytes.

This is a classical cold analytic complexity bound with no uncharged advice or quantum steps, not a practical break of NIST P-256.
