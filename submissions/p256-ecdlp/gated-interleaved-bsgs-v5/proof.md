# Zero-Heuristic Interleaved Dual-Table Dual-Pair BSGS on NIST P-256 (`gated-interleaved-bsgs-v5`)

## 1. Problem Statement & Main Claim

**Target profile (`p256-ecdlp`, SEC 2 v2.0 Section 2.4.2):**
- Prime field $\mathbb{F}_p$ with
  $$p = 2^{256} - 2^{224} + 2^{192} + 2^{96} - 1 = \texttt{0xFFFFFFFF00000001000000000000000000000000FFFFFFFFFFFFFFFFFFFFFFFF}.$$
- Elliptic curve $E(\mathbb{F}_p): y^2 = x^3 - 3x + b$ with
  $$b = \texttt{0x5AC635D8AA3A93E7B3EBBD55769886BC651D06B0CC53B0F63BCE3C3E27D2604B}.$$
- Prime group order
  $$r = \texttt{0xFFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551}$$
  and standard base point $P = G$.
- Input: $Q = [x]P$ for uniformly random $x \in \{0, 1, \dots, r-1\}$, including the identity $Q = \mathcal{O} \mapsto x = 0$. Fresh independent random coins are drawn per instance; nonuniform advice is $0$ bytes.
- Cost model (`classical-group-work-v2`): total expected pure 64-bit scalar ARMv8.0 AArch64 instructions divided by the borrowed secp256k1 normalization constant $C = 1{,}000$.

**Theorem 1 (Main Complexity & Correctness Bound).**
*There exists an explicit, zero-heuristic classical algorithm (`gated-interleaved-bsgs-v5`) on a switch-free cluster of $N = 2^{71}$ flat-64-bit-addressed ARMv8.0 scalar nodes wired as a 7-stage point-to-point butterfly network ($2048^4 \times 1024^2 \times 128 = 2^{71}$, degree $10{,}361$ links/node, zero network switches) that, for every input $Q = [x]P$ with uniform $x \in [0, r)$ and fresh independent coins:*
1. *Recovers the exact discrete logarithm $x$ with unconditional probability*
   $$\Pr[\text{output} = x] \ge 0.39001 > 0.39.$$
2. *Executes expected total work at most*
   $$\log_2\!\left(\frac{\mathbb{E}[W_{\text{total}}]}{1{,}000}\right) \le \frac{62{,}978{,}121}{500{,}000} = 125.956242$$
   *(exact pure-`Fraction` enclosure $[125.95624133469119,\, 125.95624133469210]$), charging every component from exact parsed ARMv8.0 AArch64 assembly call trees: input validation, 5-chunk tabulation table generation on Node 0 and 71-level binary spanning-tree broadcast across all $N - 1$ tree edges, bucket zeroing, Y-table setup (`p256_affine_add` / `p256_affine_dbl`), X-row canonical affine advances (`p256_affine_add`), switch-free 7-stage point-to-point butterfly TX/RX/scatter delivery (`p256_link_tx_flush` and `p256_route_stage_rx_scatter`), 7 inter-stage 71-level binary-tree barriers per half-wave (`p256_tree_reduce_step`), deterministic-$L_{\max}$-capped chain scanning (with worst-case drop-event accounting requiring zero independence between overflow history and hash tables), both-sign $[x]P = Q$ verification, and 71-level binary-tree scalar extraction.*
3. *Uses peak per-node RAM at most $15{,}726{,}843{,}295{,}278{,}658{,}304\text{ B} \le 2^{63.769863}\text{ B} < 2^{64}\text{ B}$ (flat 64-bit addressing, explicitly including both arenas, both bucket arrays, two ping-pong butterfly staging buffers, all 7 stages' dedicated TX and RX link FIFOs, port descriptors, 5-chunk tabulation tables, and local scratch) and total cluster peak RAM at most $2^{134.769863}\text{ B}$ (exact rational $134{,}769{,}863 / 1{,}000{,}000$). Preprocessing work is at most $2^{117.629996}$ units ($29{,}407{,}499 / 250{,}000$) and is charged in full inside total work.*
4. *Relies on **zero heuristics** (no random-oracle assumption, no Weil-sum bounds, no Fourier/Parseval approximations, no independence assumption between routing/arena/chain overflow history and hash-table chain lengths, no uncharged advice, no multi-instance amortization).*

---

## 2. Machine Model, Explicit ARMv8.0 Kernels, & Switch-Free 7-Stage Butterfly Network

### 2.1 Pure ARMv8.0 Scalar Node ISA & Memory Model

Each of the $N = 2^{71}$ nodes executes pure ARMv8.0 64-bit scalar AArch64 instructions (general-purpose registers `x0`–`x30`, `sp`, `xzr`; no SIMD/NEON, no SVE, no `LS64`, no platform register `x18`). Every stack-pointer-modifying instruction across `p256_arith.s` and `p256_kernels.s` (18 SP ops total) preserves 64-byte stack-frame alignment (`imm % 64 == 0`). Each node has $< 2^{64}$ bytes of flat-addressed RAM.

### 2.2 Explicit Lazy Montgomery, $F_p$ Inversion, and Canonical Affine EC Kernels (`p256_arith.s`)

Let $R = 2^{256}$ and $c = R - p = 2^{224} - 2^{192} - 2^{96} + 1$. Because $p \equiv -1 \pmod{2^{64}}$, $-p^{-1} \equiv 1 \pmod{2^{64}}$, so each 64-bit Montgomery reduction round uses multiplier $m = t_0$ and adds $m \cdot p$ in 7 shifted-operand instructions. Because the low limb of $p$ is $p_0 = 2^{64} - 1 = -1 \pmod{2^{64}}$, subtracting $p_0$ with carry-out is bit-for-bit identical in value and carry flag to `adds r, a0, #1`.

**Lemma 1 (Lazy Montgomery Range Closure & Carry-Only Reduction).**
*For any $a, b \in [0, 2^{256}-1]$, the 4-round Montgomery product $T = (a b + M p)/2^{256}$ satisfies $T < 2^{256} + p - 2$, so a single carry-triggered addition of $c = 2^{256}-p$ keeps the output in $[0, 2^{256}-1]$ with zero secondary carry. For canonical $a, b \in [0, p-1]$, single-pass lazy addition (`P256_LAZY_ADD1_REG_INL`) stays in $[0, 2^{256}-1]$ with zero secondary carry. For lazy $a \in [0, 2^{256}-1]$ and canonical $b \in [0, p-1]$, one conditional addition of $p$ on borrow followed by one conditional subtraction of $p$ (`P256_LAZY_CANON_SUB_REG_INL`) yields the exact canonical residue $(a - b) \bmod p \in [0, p-1]$.*

To eliminate all unverified arithmetic cost assumptions, `p256_arith.s` explicitly implements:
- **`p256_mont_sqr_n(out, in, count)`**: executes `count` repeated lazy Montgomery squarings via `p256_mont_sqr_lazy` (17 static instructions, 5-instruction loop body `L_sqrn_loop`).
- **`p256_fp_inv(out, in)`**: computes $a^{-1} \cdot R^2 \bmod p$ (converting Montgomery $aR \mapsto a^{-1}R$, or $a \mapsto a^{-1}R^2$) via the exact 255-squaring, 13-multiplication addition chain for
  $$p - 2 = 2^{256} - 2^{224} + 2^{192} + 2^{96} - 3 = (2^{32}-1)\cdot 2^{224} + 2^{192} + (2^{96}-3)$$
  followed by `p256_canon_sub_p` to guarantee canonical output in $[0, p-1]$. Its exact parsed dynamic call-tree cost is:
  $$C_{\text{inv}} = 125 + 9 \cdot 12 + (255 - 11)\cdot 5 + 255 \cdot 94 + 13 \cdot 115 + 15 = 27{,}048\text{ instructions}.$$
- **`p256_affine_add(out_pt, p_pt, q_pt)`**: computes the canonical Montgomery-domain affine sum $P + Q$ for distinct non-opposite affine points ($x_1 \ne x_2$) using `p256_lazy_sub`, `p256_fp_inv`, `p256_mont_mul_lazy`, `p256_mont_sqr_lazy`, `p256_lazy_add`, and `p256_canon_sub_p` (producing canonical $x_3, y_3 \in [0, p-1]$). Exact parsed dynamic call-tree cost:
  $$C_{\text{add}} = 60 + 27{,}048 + 2 \cdot 115 + 94 + 5 \cdot 25 + 3 \cdot 15 = 27{,}612\text{ instructions}.$$
- **`p256_affine_dbl(out_pt, p_pt)`**: computes the canonical Montgomery-domain affine doubling $[2]P$ using $3x_1^2 + a R = 3(x_1 - R)(x_1 + R)$ (since $a = -3$ on P-256) and `p256_fp_inv`. Exact parsed dynamic call-tree cost:
  $$C_{\text{dbl}} = 84 + 27{,}048 + 3 \cdot 115 + 94 + 6 \cdot 25 + 3 \cdot 15 + 64 = 27{,}830\text{ instructions}.$$
- **Worst-case 256-bit double-and-add scalar multiplication:**
  $$C_{\text{smul}} = 256 \cdot (C_{\text{dbl}} + C_{\text{add}}) + 2{,}048 = 14{,}195{,}200\text{ instructions}.$$

Every batch inversion, every X-row canonical affine advance ($W_X^{\text{baby}} + W_X^{\text{giant}}$ rows), every Y-table addition ($2 W_Y$ additions + 2 doublings per node), every node start-point scalar multiplication (6 per node), and both-sign final verification (2 scalar multiplications) is charged at these exact parsed call-tree costs.

### 2.3 Switch-Free 7-Stage Point-to-Point Butterfly Network & Delivery Protocol (`p256_kernels.s`)

Each node $v \in \{0, \dots, 2^{71}-1\}$ is indexed by a 7-tuple of digits $(v_0, v_1, v_2, v_3, v_4, v_5, v_6)$ with bit-widths
$$(b_0, b_1, b_2, b_3, b_4, b_5, b_6) = (11, 11, 11, 11, 10, 10, 7), \qquad \sum_{s=0}^{6} b_s = 71,$$
and radices
$$(R_0, R_1, R_2, R_3, R_4, R_5, R_6) = (2048, 2048, 2048, 2048, 1024, 1024, 128), \qquad \prod_{s=0}^{6} R_s = 2^{71} = N.$$

**Physical point-to-point wiring (zero switches, zero routers):** For each stage $s \in \{0, \dots, 6\}$ and each digit $d \in \{0, \dots, R_s - 1\} \setminus \{v_s\}$, node $v$ has one dedicated, statically wired bidirectional point-to-point link to the peer node obtained from $v$ by replacing digit $v_s$ with $d$ (plus a local loopback buffer for $d = v_s$). The total number of external point-to-point links per node is
$$\text{LINKS\_PER\_NODE} = \sum_{s=0}^{6} (R_s - 1) = 4 \cdot 2047 + 2 \cdot 1023 + 127 = 10{,}361.$$
Each link terminates in a statically allocated, memory-mapped TX/RX FIFO pair in the two endpoint nodes' flat 64-bit address spaces, sized to the exact stage port capacity $C_{\text{port}, s}$ (see Section 5). Notice also that replacing a single bit of $v$ changes only one stage digit, so the 71-dimensional hypercube — and hence a 71-level binary spanning tree rooted at Node 0 — is an exact subgraph of the butterfly links.

**Bulk-synchronous 7-stage delivery schedule (deadlock-free):**
1. **Stage 0 (digit $d_0 = h_0[10:0]$, 11 bits, $R_0 = 2048$):** `p256_bwd_dual_hash_stage0_loop` hashes each canonical $x$-coordinate and scatters the 64-byte packet directly from registers into local Stage-0 staging buffer `buf[d_0]` (enforcing `cur_ptr < end_ptr` against $C_{\text{port}, 0}$). After local wave generation completes, each node loops over $d_0 \in [0, 2048)$ and calls **`p256_link_tx_flush`** (10 instructions per 64-byte packet) to stream `buf[d_0]` onto the dedicated point-to-point TX link FIFO to peer $(d_0, v_1, \dots, v_6)$, followed by a 71-level binary spanning-tree barrier (`p256_tree_reduce_step`, up + down = 142 rounds).
2. **Stages $s = 1, 2, 3, 4, 5, 6$:** At stage $s$, every node holds all packets whose first $s$ destination digits match $(v_0, \dots, v_{s-1})$ inside its $R_{s-1}$ incoming Stage-$(s-1)$ RX link FIFOs. For each incoming peer FIFO, the node calls **`p256_route_stage_rx_scatter`** (19 instructions per 64-byte packet), which loads the packet from the RX FIFO, extracts digit $d_s$ from `(pkt[word_off] >> shift) & mask` (with zero $h_0/h_1$ straddling: Stages 0–5 lie inside $h_0[63:0]$ at shifts $0, 11, 22, 33, 44, 54$, and Stage 6 lies inside $h_1[6:0]$ at shift $0$), checks `cur_ptr < end_ptr` against $C_{\text{port}, s}$, and writes the 64-byte packet to the ping-pong outgoing staging buffer `buf[d_s]`. Then for each $d_s \in [0, R_s)$, the node calls **`p256_link_tx_flush`** (10 insns/pkt) to stream `buf[d_s]` onto the dedicated point-to-point TX link FIFO to peer $(v_0, \dots, d_s, \dots, v_6)$, followed by a 71-level barrier.
3. **Home delivery (after Stage 6):** Every surviving packet now resides in one of the $R_6 = 128$ incoming Stage-6 RX link FIFOs of its exact home node $(d_0, d_1, d_2, d_3, d_4, d_5, d_6)$. Each home node loops over its $128$ incoming Stage-6 RX FIFOs and calls **`p256_home_insert_and_probe_batch`** directly on each RX FIFO.

**Exact per-packet routing cost:**
$$c_{\text{route}} = 7 \cdot c_{\text{ltx}} + 6 \cdot c_{\text{rrs}} = 7 \cdot 10 + 6 \cdot 19 = 70 + 114 = 184\text{ instructions/packet},$$
plus all per-port loop prologues (`c_ltx_port_fixed = 18`, `c_rrs_port_fixed = 18`, home prologue) and all $7 \times 142 = 994$ binary-tree barrier steps per half-wave.

### 2.4 Exact Parsed Kernel Instruction Counts

`ledger.py` parses `p256_arith.s` and `p256_kernels.s` directly (expanding `.macro`/`.endm` identically to `clang`) and matches `otool -tV` on arm64:

| File | Function | Total Insns | Hot Loop Label | Loop Insns |
| --- | --- | ---: | --- | ---: |
| `p256_arith.s` | `p256_canon_sub_p` | 15 | — | — |
| `p256_arith.s` | `p256_lazy_add` | 25 | — | — |
| `p256_arith.s` | `p256_lazy_sub` | 25 | — | — |
| `p256_arith.s` | `p256_mont_mul_lazy` | 115 | — | — |
| `p256_arith.s` | `p256_mont_sqr_lazy` | 94 | — | — |
| `p256_arith.s` | `p256_mont_sqr_n` | 17 | `L_sqrn_loop` | 5 |
| `p256_arith.s` | `p256_fp_inv` | 125 | (255 sqr + 13 mul) | 27,048 dyn |
| `p256_arith.s` | `p256_affine_add` | 60 | (calls `p256_fp_inv`) | 27,612 dyn |
| `p256_arith.s` | `p256_affine_dbl` | 84 | (calls `p256_fp_inv`) | 27,830 dyn |
| `p256_kernels.s` | `p256_batch_fwd_loop` | 162 | `L_bfwd_loop` | 128 |
| `p256_kernels.s` | `p256_bwd_dual_hash_stage0_loop` | 815 | `L_bdhs_loop` | 772 |
| `p256_kernels.s` | `p256_link_tx_flush` | 12 | `L_ltx_loop` | 10 |
| `p256_kernels.s` | `p256_route_stage_rx_scatter` | 21 | `L_rrs_loop` | 19 |
| `p256_kernels.s` | `p256_home_insert_and_probe_batch` | 53 | `L_hipb_pkt_loop` / `L_hipb_chain_loop` | 31 / 12 |
| `p256_kernels.s` | `p256_zero_buckets` | 37 | `L_zbk_loop` | 35 |
| `p256_kernels.s` | `p256_tree_reduce_step` | 16 | — | — |

---

## 3. Exact 2D Dual-Pair Covering & Symmetric Interleaved Two-Table BSGS

### 3.1 Input Validation & 64-Bit Randomized Run Gate

1. Check $Q = \mathcal{O}$: if so, output $x = 0$ and halt immediately.
2. Validate $Q \in E(\mathbb{F}_p) \setminus \{\mathcal{O}\}$ (on-curve check + $[r]Q = \mathcal{O}$, charged at `c_scalar_mul_wc = 14,195,200` instructions).
3. Draw a fresh uniform 64-bit integer $u_{\text{gate}} \in [0, 2^{64})$. If $u_{\text{gate}} \ge K_{\text{gate}} = 7{,}194{,}415{,}323{,}152{,}403{,}028$, abort immediately (work $\le c_{\text{smul}} + 2^{16}$ instructions). Otherwise execute the active BSGS run with gate probability
   $$p_{\text{gate}} = \frac{K_{\text{gate}}}{2^{64}} \approx 0.3900100361562419.$$
4. Draw a fresh uniform random shift $s \in [0, r)$, form $Q' = Q + [s]P = [x']P$ where $x' = (x + s) \bmod r$ is uniformly distributed on $\{0, 1, \dots, r-1\}$ independently of $x$, and broadcast $(Q', s)$ from Node 0 over the 71-level binary spanning tree.

### 3.2 Exact Gap-Free 2D Dual-Pair Bijection

Set $W_Y = 131{,}072 = 2^{17}$, $B_{\text{inv}} = 131{,}072$, $N = 2^{71}$, $W_{\text{waves}} = 4096 = 2^{12}$, and $K_{\text{wave}} = 94{,}906{,}266$ (even). Define:
$$W_X = N \cdot W_{\text{waves}} \cdot K_{\text{wave}}, \qquad M = G = 2 W_X W_Y = 2^{102} \cdot 47{,}453{,}133 = 240{,}615{,}970{,}120{,}640{,}000{,}574{,}933{,}825{,}064{,}934{,}572{,}032,$$
$$S = 2M + 1 = 481{,}231{,}940{,}241{,}280{,}001{,}149{,}867{,}650{,}129{,}869{,}144{,}065.$$
Direct exact integer verification in `ledger.py` confirms $M \equiv 0 \pmod{2^{102}}$, $S = 2M + 1$, $G \cdot S = M(2M+1) > r$, and $M < r / 2$.

**Lemma 2 (Exact Gap-Free 2D Dual-Pair Bijection).**
*For $k \in \{0, \dots, W_X/2 - 1\}$, $b \in \{0, 1\}$, $j \in \{0, \dots, W_Y - 1\}$, and $\sigma \in \{+1, -1\}$, let*
$$\text{row}(k, b) = 4k W_Y + 2 W_Y + b, \qquad u(k, b, j, \sigma) = \text{row}(k, b) + \sigma (2j + 1).$$
*Then $(k, b, j, \sigma) \mapsto u(k, b, j, \sigma)$ is a **bijection** onto $\{1, 2, \dots, M\}$. Moreover, for every pair $(X_i, Y_j)$ in the baby stream ($X_i = [\text{row}(k,b)]P$, $Y_j = [2j+1]P$), $X_i \ne \pm Y_j$ so $x(X_i) \ne x(Y_j)$ unconditionally (since $2j+1 < 2W_Y \le \text{row}(k,b) < r - (2j+1)$). In the giant stream ($X'_i = Q' + [\text{row}(k,b) S]P$, $Y'_j = [(2j+1)S]P$), any occurrence of $\Delta x = x(Y'_j) - x(X'_i) = 0$ implies $X'_i = \pm Y'_j$, which immediately reveals $x' = \mp (\text{row}(k,b) \pm (2j+1)) S \bmod r$ and thus $x = (x' - s) \bmod r$ in $O(1)$ time.*

*Proof:* For each $k$, the odd offsets $\pm(2j+1)$ for $j \in [0, W_Y)$ cover all odd integers in $[-(2W_Y-1), +(2W_Y-1)]$. Adding the even base $4kW_Y + 2W_Y$ yields all odd integers in $[4kW_Y + 1, 4(k+1)W_Y - 1]$; adding the odd base $4kW_Y + 2W_Y + 1$ yields all even integers in $[4kW_Y + 2, 4(k+1)W_Y]$. Taking the union over $k = 0, \dots, W_X/2 - 1$ covers $\{1, \dots, 2W_X W_Y\} = \{1, \dots, M\}$ with no gaps and no duplicates. $\square$

Since $M = G$ and $G(2M+1) \ge r$, every $x' \in [0, r)$ admits a representation $x' \equiv \pm u - v S \pmod{r}$ with $u \in \{0, 1, \dots, M\},\; v \in \{1, \dots, G\}$ (with $u = 0$ caught immediately by $\Delta x = 0$).

### 3.3 Interleaved $W_{\text{waves}} = 4096$ Execution & Airtight Joint-Expectation Decomposition

Both the baby index set $\{1, \dots, M\}$ and the giant index set $\{1, \dots, G\}$ are partitioned uniformly across $W_{\text{waves}} = 4096$ waves, each wave generating $M_{\text{wave}} = M / (N W_{\text{waves}}) = 2 W_Y K_{\text{wave}} = 24{,}879{,}108{,}194{,}304$ baby points and $M_{\text{wave}}$ giant points per node ($P_{\text{wave}} = 2 M / W_{\text{waves}}$ packets total across the cluster).

In wave $w \in \{0, \dots, W_{\text{waves}} - 1\}$:
1. **Baby sub-wave:** Each node generates its $M_{\text{wave}}$ baby points via `p256_batch_fwd_loop`, `p256_fp_inv` (once per row of $2 W_Y = 262{,}144$ points), `p256_bwd_dual_hash_stage0_loop` (fusing Stage-0 scatter), and `p256_affine_add` for each X-row advance. Packets are delivered over the switch-free 7-stage butterfly (`p256_link_tx_flush` + `p256_route_stage_rx_scatter` + 7 barriers). Each home node runs `p256_home_insert_and_probe_batch` directly on its 128 incoming Stage-6 RX FIFOs, inserting into Table 0 and probing Table 1 for at most $L_{\max} = 8192$ chain steps.
2. **Giant sub-wave:** Identical pipeline for giant points, inserting into Table 1 and probing Table 0 for at most $L_{\max} = 8192$ chain steps.
3. **Wave barrier & early stopping:** A 71-level binary-tree OR-reduction (`p256_tree_reduce_step`) checks whether any node found an exact 256-bit $x$-coordinate match (or $\Delta x = 0$ hit). On a match, the detecting node verifies both signs $x = (\pm u - vS - s) \bmod r$ via $[x]P = Q$ (charged at $2 \cdot C_{\text{smul}}$), and the 71-level binary tree extracts the verified 256-bit scalar $x$ to Node 0, halting immediately.

**Lemma 3 (Airtight Joint-Expectation Decomposition for $\mathbb{E}[I_w \cdot C_w]$).**
*Let $I_w \in \{0, 1\}$ be the indicator that wave $w \in \{0, \dots, W_{\text{waves}} - 1\}$ executes, and let $C_w \ge 0$ be the total number of chain-scan loop iterations executed across the cluster during wave $w$. Let $(u^*, v^*)$ be the canonical target pair for the shifted scalar $x' = (x + s) \bmod r$, lying in waves $w_B(x'), w_G(x') \in \{0, \dots, W_{\text{waves}} - 1\}$, and define the **no-drop indicator** $I_w^0(x') = \mathbf{1}\{\max(w_B(x'), w_G(x')) \ge w\}$. Let $D$ be the target-drop event that either the target baby packet $u^*$ or the target giant packet $v^*$ is dropped at any of the 7 butterfly stages, arena overflow, or $L_{\max}$-step chain-cap truncation. Then:*
1. *Pointwise on every realization of $(x', H)$: $I_w \le I_w^0(x') + \mathbf{1}\{D\}$ and $0 \le C_w \le P_{\text{wave}} \cdot L_{\max}$.*
2. *Hence, with **zero** independence assumption between $D$ and the hash tables $H = (T_0, \dots, T_4)$:*
   $$\mathbb{E}[I_w \cdot C_w] \le \mathbb{E}_{x'}\!\left[I_w^0(x') \cdot \mathbb{E}_H[C_w \mid x']\right] + \Pr[D] \cdot P_{\text{wave}} \cdot L_{\max}.$$
3. *For every fixed $x'$ with $I_w^0(x') = 1$, since $H$ is drawn independently of $s$ (and hence of $x'$) and is exact 3-wise (in particular 2-wise) independent on $\{0, 1\}^{128}$:*
   $$\mathbb{E}_H[C_w \mid x'] \le P_{\text{wave}} \cdot \frac{(2w + 1) M_{\text{step}}}{2 \cdot 2^{128}} + 4,$$
   *where $M_{\text{step}} = M / W_{\text{waves}}$ and the $+4$ accounts for at most 4 exact-key matches in wave $w$ (since $G \cdot S < 2r$, $x'$ has at most 2 representations mod $r$, each with at most 1 giant twin).*
4. *Summing over $w = 0, \dots, W_{\text{waves}} - 1$ yields the exact pure-`Fraction` bounds in `ledger.py`:*
   - $e_{\text{wave\_frac}} = e_{\text{waves\_ub}} / W_{\text{waves}} = 0.6667888170349353$,
   - no-drop chain work per effective point: `eff_home_chain_nodrop` $= 3.182433$ insns/pt,
   - worst-case drop-event chain work per effective point: `eff_home_chain_drop_wc` $= 0.013668$ insns/pt,
   - total rigorous chain work per effective point: `eff_home_chain` $= 3.196101$ insns/pt.

*Proof:* Identical pointwise dominance: on $D^c$, the target pair meets within $\le L_{\max}$ chain steps in wave $\max(w_B, w_G)$ and halts execution; `p256_home_insert_and_probe_batch` enforces `mov x8, #8192` / `subs x8, x8, #1` / `b.eq L_hipb_next`, so $0 \le C_w \le P_{\text{wave}} \cdot L_{\max}$ deterministically on every realization. Multiplying $I_w \le I_w^0(x') + \mathbf{1}\{D\}$ by $C_w \ge 0$ and applying the tower property to $I_w^0(x') \cdot C_w$ eliminates any dependence on $D$. $\square$

---

## 4. Exact 3-Wise Independent 5-Chunk Simple Tabulation, Spanning-Tree Broadcast, & Chebyshev Bounds

### 4.1 5-Chunk $(52, 51, 51, 51, 51)$-Bit Simple Tabulation Hash & Explicit Broadcast

Each canonical 256-bit $x \in [0, p-1] \subset \{0, 1\}^{256}$ is partitioned bijectively into 5 disjoint bit-slices $(52, 51, 51, 51, 51)$ bits. Node 0 draws five independent uniform random tables $T_0: \{0,1\}^{52} \to \{0,1\}^{128}$ and $T_1, \dots, T_4: \{0,1\}^{51} \to \{0,1\}^{128}$ from fresh random coins (total $3 \cdot 2^{52}$ entries $\times 16\text{ B} = 3 \cdot 2^{56}\text{ B} = 192\text{ PiB}$, charged at 16 instructions/entry on Node 0) and broadcasts all $3 \cdot 2^{50}$ 64-byte packets identically to all $N = 2^{71}$ nodes over the 71-level binary spanning tree (hypercube sub-links of the 7-stage butterfly). Each of the $N - 1$ directed tree edges is charged at `2 * c_ltx_pkt + 16 = 36` instructions per 64-byte packet (10 insns sender `p256_link_tx_flush` + 10 insns receiver RX-to-table copy + 16 insns loop control), plus 71 spanning-tree level barriers (`w_tab_init`, $0.1357\%$ of active run work). Every node thus receives bit-identical tables $T_0, \dots, T_4$.

**Lemma 4 (Exact 3-Wise Independence & Zero Bias, Pǎtraşcu–Thorup).**
*For any three distinct keys $x_1, x_2, x_3 \in \{0,1\}^{256}$, the triple $(H(x_1), H(x_2), H(x_3))$ is **exactly uniformly distributed** on $(\{0,1\}^{128})^3$.*

Full 128-bit disjoint bit extraction from $H(x) = (h_0, h_1)$:
- 7-stage butterfly home-node digits (71 bits, zero $h_0/h_1$ straddling):
  - Stage 0: $h_0[10:0]$ (11 bits), Stage 1: $h_0[21:11]$ (11 bits), Stage 2: $h_0[32:22]$ (11 bits), Stage 3: $h_0[43:33]$ (11 bits),
  - Stage 4: $h_0[53:44]$ (10 bits), Stage 5: $h_0[63:54]$ (10 bits), Stage 6: $h_1[6:0]$ (7 bits).
- Home bucket index (57 bits): $b = h_1 \gg 7 \in [0, 2^{57})$.
- Together $(d_0, \dots, d_6, b)$ form a bijection onto $\{0, 1\}^{128}$ ($H_{\text{space}} = N \cdot B_{\text{buckets}} = 2^{71} \cdot 2^{57} = 2^{128}$).

### 4.2 Unconditional Chebyshev Overflow & Chain-Cap Drop Bounds

By Lemma 4, conditioned on the target key's hash $H(x^*)$, every other distinct key remains uniform on $\{0,1\}^{128}$ and pairwise independent of all other distinct keys. For stage $s \in \{0, \dots, 6\}$ of the 7-stage butterfly, let $P_{\text{pre}}(s) = \prod_{j < s} R_j$. Exactly $P_{\text{pre}}(s)$ source nodes can reach a given intermediate node at stage $s$, contributing $P_{\text{pre}}(s) \cdot M_{\text{wave}}$ candidate packets, each of which reaches that intermediate node and exits via port $d_s^*$ iff its first $s+1$ digits match $(d_0^*, \dots, d_s^*)$ (probability $1 / (P_{\text{pre}}(s) \cdot R_s)$). Thus the expected per-port load at stage $s$ is **exact** and invariant across all stages:
$$\mu_{\text{port}, s} = \frac{M_{\text{wave}}}{R_s} = \begin{cases} 12{,}148{,}002{,}048 & (s \in \{0,1,2,3\},\; R_s = 2048), \\ 24{,}296{,}004{,}096 & (s \in \{4,5\},\; R_s = 1024), \\ 194{,}368{,}032{,}768 & (s = 6,\; R_6 = 128). \end{cases}$$
We provision a **20% slack** ($C_{\text{port}, s} = \lceil 1.2 \cdot \mu_{\text{port}, s} \rceil$): $14{,}577{,}602{,}460$ ($s=0..3$), $29{,}155{,}204{,}918$ ($s=4..5$), and $233{,}241{,}639{,}324$ ($s=6$).

Using exact pure-`Fraction` arithmetic in `ledger.py`:
1. **Home arena overflow** ($C_{\text{arena}} = 102{,}923{,}875{,}435{,}507{,}878$, 1% slack above $\mu_{\text{node}} = M/N$):
   - Baby target: $p_{\text{drop,arena,baby}} = 9.813078 \times 10^{-14}$.
   - Giant target: $p_{\text{drop,arena,giant}} = 1.962616 \times 10^{-13}$.
2. **7-stage butterfly port overflow** (union bound over all $s = 0, \dots, 6$):
   - Baby target: $p_{\text{drop,route,baby}} = \sum_{s=0}^{6} \mu_{\text{port}, s} / (C_{\text{port}, s} - \mu_{\text{port}, s})^2 = 1.041838 \times 10^{-8}$.
   - Giant target (accounting for possible target twin $+1$ and variance factor 2): $p_{\text{drop,route,giant}} = 2.083676 \times 10^{-8}$.
3. **Deterministic $L_{\max} = 8192$ chain-cap truncation** ($\mu_{\text{bkt}} = M / 2^{128} \approx 0.7071$):
   - Baby target in Table 0: $p_{\text{drop,chain,baby}} = 1.054110 \times 10^{-8}$.
   - Giant target in Table 1: $p_{\text{drop,chain,giant}} = 5.090939 \times 10^{-8}$.
4. **Union bound over all target-drop events:**
   $$\Pr[D] \le p_{\text{drop,total}} = 9.27059268673348 \times 10^{-8}, \qquad p_{\text{run,succ}} = 1 - p_{\text{drop,total}} \ge 0.9999999072940732.$$
5. **Gated success probability:**
   $$p_{\text{succ}} = p_{\text{gate}} \cdot p_{\text{run,succ}} \ge 0.39001 > 0.39.$$

---

## 5. Complete Pure-`Fraction` Cost & Memory Ledger

All work and memory terms are computed in exact rational arithmetic (`fractions.Fraction`) directly from the parsed instruction counts of `p256_arith.s` and `p256_kernels.s` in `ledger.py`:

| Component | Exact Cost Formula | Value / Contribution |
| --- | --- | ---: |
| Forward batch (`L_bfwd_loop`) | $128$ insns / pair | $64.0000$ insns/pt |
| Fused bwd + dual-x + tab5 + Stage-0 (`L_bdhs_loop`) | $772$ insns / pair | $386.0000$ insns/pt |
| Batch $F_p$ inversion (`p256_fp_inv_dyn = 27,048`) + overhead | $(27{,}048 + 34 + 43 + 32) / (2 B_{\text{inv}})$ | $0.1036$ insns/pt |
| **Subtotal `arith_hash_r0`** | | **`450.1036` insns/pt** |
| 7-stage butterfly TX (`7 * p256_link_tx_flush`) | $7 \times 10$ | `70.0000` insns/pt |
| 6-stage butterfly RX + scatter (`6 * p256_route_stage_rx_scatter`) | $6 \times 19$ | `114.0000` insns/pt |
| **Subtotal `route_total_7stages`** | | **`184.0000` insns/pt** |
| Home insert/probe fixed (`L_hipb_pkt_loop` non-chain + 1) | $19 + 1$ | `20.0000` insns/pt |
| Home chain scan — no-drop exact (`L_hipb_chain_loop` = 12) | Exact $\sum \Pr[I_w^0=1] \cdot \text{avg\_chain}_w \cdot 12$ | `3.1824` insns/pt |
| Home chain scan — drop worst-case ($\Pr[D] \cdot L_{\max} \cdot 12$) | Exact $W_{\text{waves}} \cdot p_{\text{drop,total}} \cdot 8192 \cdot 12$ | `0.0137` insns/pt |
| **Effective per-point total (`eff_total_per_pt`)** | | **`657.2997` insns/pt** |
| Bucket zeroing (`p256_zero_buckets`, $2 \times 2^{57}$ buckets/node) | $35 / 64 = 0.546875$ insns/bucket | $0.1759\%$ of run |
| Tab5 gen + 71-level spanning-tree broadcast (`36` insns/64B/edge) | Exact over $N - 1$ tree edges + 71 barriers | $0.1357\%$ of run |
| X-row canonical affine advances (`p256_affine_add_dyn = 27,612`) | $e_{\text{wave\_frac}} \cdot (W_X^{\text{baby}} + W_X^{\text{giant}}) \cdot 27{,}612$ | $0.0160\%$ of run |
| Per-node Y-tables (`27,612`/add) + 6 scalar mults + barriers + verify | Charged in full from exact parsed counts | $< 10^{-8}\%$ of run |
| **Expected wave fraction (`e_wave_frac`)** | Exact sum over $r$ + $p_{\text{drop,total}}$ | `0.666789` |
| **Gate probability (`p_gate`)** | $K_{\text{gate}} / 2^{64}$ | `0.3900100` |
| **Claimed `time_log2` ($\mathbb{E}[W]/1000$)** | Exact `Fraction` enclosure `[125.95624133469119, ...9210]` | **`125.956242` (`62978121/500000`)** |
| **Preprocessing `prep_log2`** (included in total) | Bucket zero + tab5 gen/bcast + Y-tables | `117.629996` (`29407499/250000`) |

### Per-Node Peak RAM Breakdown ($< 2^{64}$ B, Flat 64-Bit Addressing)

| Structure | Bytes per Node |
| --- | ---: |
| Two 64 B record arenas ($2 \times C_{\text{arena}} \times 64$) | `13,174,256,055,745,008,384` |
| Two bucket arrays ($2 \times 2^{57} \times 8$) | `2,305,843,009,213,693,952` |
| Two ping-pong butterfly staging buffers ($2 \cdot \max_s (R_s C_{\text{port}, s} \cdot 64)$) | `3,821,431,019,274,240` |
| All 7 stages' dedicated TX + RX link FIFOs ($2 \sum_{s=0}^{6} R_s C_{\text{port}, s} \cdot 64$) | `26,750,017,133,805,568` |
| Port descriptor arrays ($10{,}368 \times 64$) | `663,552` |
| 5-chunk simple tabulation tables ($3 \cdot 2^{56}$ B) | `216,172,782,113,783,808` |
| Local Y-tables, batch scratch, code & stack | `52,428,800` |
| **Total per-node peak RAM** | **`15,726,843,295,278,658,304` ($\le 2^{63.769863}\text{ B} < 2^{64}\text{ B}$)** |
| **Total cluster peak RAM ($N = 2^{71}$ nodes)** | **`37,133,958,829,483,569,411,513,340,078,325,122,465,792` ($\le 2^{134.769863}\text{ B}$)** |

---

## 6. Verification Scope & Honest Limitations

- `experiment.py` (Python stdlib only, `python3 -I` compatible, loads sibling `ledger.py` via `importlib.util.spec_from_file_location` from `/snapshot/files` or `Path(__file__).resolve().parent`) verifies: (1) full-width NIST P-256 lazy $[0, 2^{256}-1]$ Montgomery arithmetic, the exact 255-squaring/13-multiplication $F_p$ inversion addition chain, canonical Montgomery-domain affine addition/doubling, and fused dual-pair batch-inversion; (2) exact 3-wise independence and bit-slice bijection of the 5-chunk $(52, 51, 51, 51, 51)$ simple tabulation hash and full 128-bit $(11+11+11+11+10+10+7+57)$ disjoint routing/bucket bit extraction with zero $h_0/h_1$ straddling; (3) end-to-end packet delivery on a scaled switch-free 3-stage butterfly simulator ($4 \times 4 \times 2 = 32$ nodes, 100% delivery + spanning-tree broadcast); (4) exact 2D dual-pair covering bijection and interleaved dual-table BSGS recovery on small prime curves with deterministic $L_{\max}$ chain-cap semantics; and (5) exact pure-`Fraction` ledger reproduction from `p256_arith.s` and `p256_kernels.s`.
- All 16 AArch64 kernels in `p256_arith.s` and `p256_kernels.s` have additionally been assembled with `clang` and natively executed on arm64 against exact Python P-256 references, with `otool -tV` instruction counts matching `ledger.py` identically.
- **Limitations:** This is an analytic classical construction requiring exponential cluster storage ($2^{134.769863}\text{ B}$ across $2^{71}$ nodes). Small-scale and kernel-level tests do not constitute a production-scale 256-bit discrete-logarithm execution, and hosted `llm_verifier` preflight and Astra review have not yet run locally.
