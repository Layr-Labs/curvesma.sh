# Zero-Heuristic Interleaved Dual-Table Dual-Pair BSGS on NIST P-256 (`gated-interleaved-bsgs-v4`)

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
*There exists an explicit, zero-heuristic classical algorithm (`gated-interleaved-bsgs-v4`) on a cluster of $N = 2^{71}$ flat-64-bit-addressed ARMv8.0 scalar nodes ($2^{35} \times 2^{36}$ 2D mesh) that, for every input $Q = [x]P$ with uniform $x \in [0, r)$ and fresh independent coins:*
1. *Recovers the exact discrete logarithm $x$ with unconditional probability*
   $$\Pr[\text{output} = x] \ge 0.39001 > 0.39.$$
2. *Executes expected total work at most*
   $$\log_2\!\left(\frac{\mathbb{E}[W_{\text{total}}]}{1{,}000}\right) \le \frac{62{,}780{,}059}{500{,}000} = 125.560118$$
   *(exact pure-`Fraction` enclosure $[125.56011785094961,\, 125.56011785095052]$), including all input validation, 5-chunk tabulation table generation, bucket zeroing, Y-table setup, X-row advances, wave barriers, deterministic-$L_{\max}$-capped chain scanning (with worst-case drop-event accounting requiring zero independence between overflow history and hash tables), both-sign $[x]P = Q$ verification, and 71-level binary-tree scalar extraction.*
3. *Uses peak per-node RAM at most $17{,}336{,}709{,}660{,}662{,}059{,}776\text{ B} \le 2^{63.910464}\text{ B} < 2^{64}\text{ B}$ (flat 64-bit addressing) and total cluster peak RAM at most $2^{134.910464}\text{ B}$ (exact rational $2{,}107{,}976 / 15{,}625$). Preprocessing work is at most $2^{118.050839}$ units ($118{,}050{,}839 / 1{,}000{,}000$) and is charged in full inside total work.*
4. *Relies on **zero heuristics** (no random-oracle assumption, no Weil-sum bounds, no Fourier/Parseval approximations, no independence assumption between routing/arena/chain overflow history and hash-table chain lengths, no uncharged advice, no multi-instance amortization).*

---

## 2. Machine Model & Pure ARMv8.0 Scalar AArch64 Kernels

Each of the $N = 2^{71}$ nodes executes pure ARMv8.0 64-bit scalar AArch64 instructions (general-purpose registers `x0`–`x30`, `sp`, `xzr`; no SIMD/NEON, no SVE, no `LS64`, no platform register `x18`). Every stack-pointer-modifying instruction across `p256_arith.s` and `p256_kernels.s` (10 SP ops total) preserves 64-byte stack-frame alignment (`imm % 64 == 0`).

### 2.1 Lazy $[0, 2^{256}-1]$ P-256 Montgomery Field Arithmetic

Let $R = 2^{256}$ and $c = R - p = 2^{224} - 2^{192} - 2^{96} + 1 = (1,\, \texttt{0xffffffff00000000},\, \texttt{0xffffffffffffffff},\, \texttt{0x00000000fffffffe})$. Since $p \equiv -1 \pmod{2^{64}}$, $-p^{-1} \equiv 1 \pmod{2^{64}}$, so each 64-bit Montgomery reduction round uses multiplier $m = t_0$ and adds $m \cdot p = m(2^{256} - 2^{224} + 2^{192} + 2^{96} - 1)$ in 7 shifted-operand AArch64 instructions (`lsr`, `subs` with `lsl #32`, `sbc`, `adds` with `lsl #32`, `adcs`, `adcs`, `adc`). Furthermore, because the low 64-bit limb of $p$ is $p_0 = 2^{64} - 1 = -1 \pmod{2^{64}}$, subtracting $p_0$ with carry-out (`subs r, a0, #-1`) is bit-for-bit identical in both value and carry flag `C` to `adds r, a0, #1` (since $a_0 + 1 \ge 2^{64} \iff a_0 \ge 2^{64} - 1$), saving 1 register load in `p256_canon_sub_p`, `P256_MOD_ADD_REG_INL`, and `P256_LAZY_CANON_SUB_REG_INL`.

**Lemma 1 (Lazy Montgomery Range Closure & Carry-Only Reduction).**
*For any $a, b \in [0, 2^{256}-1]$:*
1. *Let $M = \sum_{k=0}^{3} m_k 2^{64k} \le 2^{256}-1$ be the 256-bit Montgomery quotient. Then*
   $$T = \frac{a \cdot b + M \cdot p}{2^{256}} \le \frac{(2^{256}-1)^2 + (2^{256}-1)p}{2^{256}} < 2^{256} + p - 2.$$
   *Hence the 256-bit merge produces carry $C \in \{0, 1\}$. When $C = 1$, subtracting $p$ (equivalently adding $c = 2^{256}-p$ to the low 256 bits via `csetm x24, cs` and `x24, lsr #63`) produces $T - p < 2^{256} - 2$, guaranteed in $[0, 2^{256}-1]$ with **zero** secondary carry.*
2. *For canonical $a, b \in [0, p-1]$, single-pass lazy addition (`P256_LAZY_ADD1_REG_INL`): since $a + b \le 2p - 2$, if $a + b \ge 2^{256}$ then $a + b - p \le p - 2 < 2^{256}$, so a single carry-triggered addition of $c$ stays in $[0, 2^{256}-1]$ with zero secondary carry.*
3. *For lazy $a \in [0, 2^{256}-1]$ and canonical $b \in [0, p-1]$, single-pass borrow-fix + canonicalization (`P256_LAZY_CANON_SUB_REG_INL`): if $a < b$ then $a - b + p \in [1, p-1]$; if $a \ge b$ then $a - b \in [0, 2^{256}-1] \subset [0, 2p-1)$. Thus one conditional addition of $p$ on borrow followed by one conditional subtraction of $p$ (using `adds #1` for $p_0 = 2^{64}-1$) yields the exact canonical residue $(a - b) \bmod p \in [0, p-1]$.*

### 2.2 Exact Parsed Kernel Instruction Counts

`ledger.py` parses `p256_arith.s` and `p256_kernels.s` directly (expanding `.macro`/`.endm` identically to `clang`) and checks exact match against `otool -tV` on arm64:

| File | Function | Total Insns | Hot Loop Label | Loop Insns |
| --- | --- | ---: | --- | ---: |
| `p256_arith.s` | `p256_canon_sub_p` | 15 | — | — |
| `p256_arith.s` | `p256_lazy_add` | 25 | — | — |
| `p256_arith.s` | `p256_lazy_sub` | 25 | — | — |
| `p256_arith.s` | `p256_mont_mul_lazy` | 115 | — | — |
| `p256_arith.s` | `p256_mont_sqr_lazy` | 94 | — | — |
| `p256_kernels.s` | `p256_batch_fwd_loop` | 162 | `L_bfwd_loop` | 128 |
| `p256_kernels.s` | `p256_bwd_dual_hash_stage0_loop` | 815 | `L_bdhs_loop` | 772 |
| `p256_kernels.s` | `p256_route_stage1` | 20 | `L_rs1_loop` | 17 |
| `p256_kernels.s` | `p256_home_insert_and_probe_batch` | 53 | `L_hipb_pkt_loop` / `L_hipb_chain_loop` | 31 / 12 |
| `p256_kernels.s` | `p256_zero_buckets` | 37 | `L_zbk_loop` | 35 |

Key v4 architectural, kernel, and proof upgrades over v3 (`125.625281`):
1. **Deterministic $L_{\max} = 8192$ chain-scan cap (`p256_home_insert_and_probe_batch`)**: initializes `mov x8, #8192` before entering `L_hipb_chain_loop` and decrements `subs x8, x8, #1` / `b.eq L_hipb_next` inside the chain loop. Post-indexed `x21 = &own_arena[own_top]`, biased `x4 = other_arena - 64`, post-indexed `x6`, and `cmp` + 3x `ccmp` 256-bit comparison cut `L_hipb_chain_loop` to **12 insns** and fixed per-packet work to $31 - 12 = 19$ insns (+ 1 hit-check allowance = 20 insns/pt). This enforces a deterministic worst-case bound of at most $L_{\max} = 8192$ chain steps per packet on **every** realization, enabling the airtight joint-expectation decomposition of Lemma 3 without any independence assumption between the drop/overflow history and the hash tables.
2. **5-chunk $(52, 51, 51, 51, 51)$ exact 3-wise tabulation + full 128-bit hash utilization (`N_NODES = 2^71`, `B_BUCKETS = 2^57`, `H_SPACE_EFF = 2^128`)**: pinning `x29 = T0` and caching `{T1, T2, T3, T4}` at `[sp, #224..255]` cuts `P256_HASH_TAB5_INL` to **28 instructions** (saving 6 instructions per point vs v3's 6-chunk tabulation). Halving the cluster from $2^{72}$ to $2^{71}$ nodes ($2^{35} \times 2^{36}$) halves cluster-wide tabulation-table initialization ($0.3174\%$ of run) while keeping per-node RAM at $2^{63.910464}\text{ B} < 2^{64}\text{ B}$. Extracting the full 57-bit bucket index `lsr x9, x9, #7` from `h1[63:7]` (disjoint from the 71-bit home node address `h0[63:0] || h1[6:0]`) maintains the full $2^{128}$ hash space.
3. **$W_Y = B_{\text{inv}} = 131{,}072$ batch inversion, $W_{\text{waves}} = 4096$, and 512x routing port slack (`C_PORT_0 = 372,224`, `C_PORT_1 = 186,880`)**: amortizes the single P-256 $F_p$ inversion (25,774 insns) over $262{,}144$ points ($0.098$ insns/pt), lowers expected wave fraction to $0.666789$, and drives total routing + arena + chain-cap drop probability down to $p_{\text{drop,total}} \le 1.0848 \times 10^{-7}$, keeping the worst-case drop-event chain term $p_{\text{drop,total}} \cdot L_{\max} \cdot c_{\text{chain}} / e_{\text{wave\_frac}}$ to just $0.0160$ insns/pt.
4. **Pure ARMv8.0 scalar AArch64 hot-loop optimizations**: `adds #1` canonical reduction, pinned `x0, x30 = x_pt.x[0..1]` in `L_bfwd_loop` (128 insns), pinned `x0 = out_ptrs_ends`, `x29 = T0`, and `x30 = 2j+1` countdown in `L_bdhs_loop` (772 insns), post-indexed `x21` in `L_hipb_pkt_loop` (31 insns), biased `x0 = in_buf + 48` in `p256_route_stage1` (17 insns), and 32x-unrolled `p256_zero_buckets` (`35 / 64 = 0.546875` insns/bucket).

---

## 3. Exact 2D Dual-Pair Covering & Symmetric Interleaved Two-Table BSGS

### 3.1 Input Validation & 64-Bit Randomized Run Gate

1. Check $Q = \mathcal{O}$: if so, output $x = 0$ and halt immediately.
2. Validate $Q \in E(\mathbb{F}_p) \setminus \{\mathcal{O}\}$ (on-curve check; since $E(\mathbb{F}_p)$ has prime order $r$, every affine point on $E(\mathbb{F}_p)$ generates the group).
3. Draw a fresh uniform 64-bit integer $u_{\text{gate}} \in [0, 2^{64})$. If $u_{\text{gate}} \ge K_{\text{gate}} = 7{,}194{,}415{,}436{,}656{,}453{,}460$, abort immediately (work $\le 2^{24}$ instructions). Otherwise execute the active BSGS run with gate probability
   $$p_{\text{gate}} = \frac{K_{\text{gate}}}{2^{64}} \approx 0.3900100423093088.$$
4. Draw a fresh uniform random shift $s \in [0, r)$ and form $Q' = Q + [s]P = [x']P$ where $x' = (x + s) \bmod r$ is uniformly distributed on $\{0, 1, \dots, r-1\}$ independently of $x$.

### 3.2 Exact Gap-Free 2D Dual-Pair Bijection

Set $W_Y = 131{,}072$, $B_{\text{inv}} = 131{,}072$, $N = 2^{71}$, $W_{\text{waves}} = 4096$, and $K_{\text{wave}} = 94{,}906{,}266$ (even). Define:
$$W_X = N \cdot W_{\text{waves}} \cdot K_{\text{wave}}, \qquad M = G = 2 W_X W_Y = 240{,}615{,}970{,}120{,}640{,}000{,}574{,}933{,}825{,}064{,}934{,}572{,}032,$$
$$S = 2M + 1 = 481{,}231{,}940{,}241{,}280{,}001{,}149{,}867{,}650{,}129{,}869{,}144{,}065.$$
Verify directly:
$$G \cdot S = M(2M + 1) > r \quad\text{and}\quad M < \frac{r}{2}.$$

**Lemma 2 (Exact Gap-Free 2D Dual-Pair Bijection).**
*For $k \in \{0, \dots, W_X/2 - 1\}$, $b \in \{0, 1\}$, $j \in \{0, \dots, W_Y - 1\}$, and $\sigma \in \{+1, -1\}$, let*
$$\text{row}(k, b) = 4k W_Y + 2 W_Y + b, \qquad u(k, b, j, \sigma) = \text{row}(k, b) + \sigma (2j + 1).$$
*Then $(k, b, j, \sigma) \mapsto u(k, b, j, \sigma)$ is a **bijection** onto $\{1, 2, \dots, M\}$. Moreover, for every pair $(X_i, Y_j)$ in the baby stream ($X_i = [\text{row}(k,b)]P$, $Y_j = [2j+1]P$), $X_i \ne \pm Y_j$ so $x(X_i) \ne x(Y_j)$ unconditionally (since $2j+1 < 2W_Y \le \text{row}(k,b) < r - (2j+1)$). In the giant stream ($X'_i = Q' + [\text{row}(k,b) S]P$, $Y'_j = [(2j+1)S]P$), any occurrence of $\Delta x = x(Y'_j) - x(X'_i) = 0$ implies $X'_i = \pm Y'_j$, which immediately reveals $x' = \mp (\text{row}(k,b) \pm (2j+1)) S \bmod r$ and thus $x = (x' - s) \bmod r$ in $O(1)$ time.*

*Proof:* For each $k$, the odd offsets $\pm(2j+1)$ for $j \in [0, W_Y)$ cover all odd integers in $[-(2W_Y-1), +(2W_Y-1)]$. Adding the even base $4kW_Y + 2W_Y$ yields all odd integers in $[4kW_Y + 1, 4(k+1)W_Y - 1]$; adding the odd base $4kW_Y + 2W_Y + 1$ yields all even integers in $[4kW_Y + 2, 4(k+1)W_Y]$. Taking the union over $k = 0, \dots, W_X/2 - 1$ covers $\{1, \dots, 2W_X W_Y\} = \{1, \dots, M\}$ with no gaps and no duplicates. $\square$

Since $M = G$ and $G(2M+1) \ge r$, every $x' \in [0, r)$ admits a representation
$$x' \equiv \pm u - v S \pmod{r}, \qquad u \in \{0, 1, \dots, M\},\; v \in \{1, \dots, G\}$$
(with $u = 0$ caught immediately by $X'_i \pm Y'_j = \mathcal{O}$ / $\Delta x = 0$). Equivalently, $x([u]P) = x(Q' + [vS]P)$.

### 3.3 Interleaved $W_{\text{waves}} = 4096$ Execution & Airtight Joint-Expectation Decomposition

Both the baby index set $\{1, \dots, M\}$ and the giant index set $\{1, \dots, G\}$ are partitioned uniformly across $W_{\text{waves}} = 4096$ waves, each wave generating $M_{\text{wave}} = M / (N W_{\text{waves}}) = 2 W_Y K_{\text{wave}}$ baby points and $M_{\text{wave}}$ giant points per node ($P_{\text{wave}} = 2 M / W_{\text{waves}}$ packets total across the cluster).

In wave $w \in \{0, \dots, W_{\text{waves}} - 1\}$:
1. **Baby sub-wave:** Each node generates its $M_{\text{wave}}$ baby points in Montgomery $x$-coordinates via `p256_batch_fwd_loop`, one $F_p$ inversion (255 squarings + 15 multiplications), and `p256_bwd_dual_hash_stage0_loop` (which hashes each canonical $x$-coordinate and scatters directly into Stage-0 radix-$2^{35}$ buffers). Stage-1 (`p256_route_stage1`, radix-$2^{36}$) routes packets to their home node. Each home node runs `p256_home_insert_and_probe_batch`, inserting each baby packet into Table 0 (`arena_0`, `buckets_0`) and probing Table 1 (`arena_1`, `buckets_1`) for at most $L_{\max} = 8192$ chain steps.
2. **Giant sub-wave:** Identically, each node generates its $M_{\text{wave}}$ giant points, routes them via Stage-0 (fused) and Stage-1, and each home node runs `p256_home_insert_and_probe_batch`, inserting each giant packet into Table 1 and probing Table 0 for at most $L_{\max} = 8192$ chain steps.
3. **Wave barrier & early stopping:** A global OR-reduction barrier checks whether any node found an exact 256-bit $x$-coordinate match (or a $\Delta x = 0$ hit). If a match is found, the node verifies both signs $x = (\pm u - vS - s) \bmod r$ via $[x]P = Q$, and a 71-level binary-tree extraction delivers the verified 256-bit scalar $x$ to node $0$, halting execution immediately.

**Lemma 3 (Airtight Joint-Expectation Decomposition for $\mathbb{E}[I_w \cdot C_w]$).**
*Let $I_w \in \{0, 1\}$ be the indicator that wave $w \in \{0, \dots, W_{\text{waves}} - 1\}$ executes, and let $C_w \ge 0$ be the total number of chain-scan loop iterations executed across the cluster during wave $w$. Let $(u^*, v^*)$ be the canonical target pair for the shifted scalar $x' = (x + s) \bmod r$, lying in waves $w_B(x'), w_G(x') \in \{0, \dots, W_{\text{waves}} - 1\}$, and define the **no-drop indicator***
$$I_w^0(x') = \mathbf{1}\!\left\{\max(w_B(x'), w_G(x')) \ge w\right\}.$$
*Let $D$ be the target-drop event that either the target baby packet $u^*$ or the target giant packet $v^*$ is dropped at any routing stage, arena overflow, or $L_{\max}$-step chain-cap truncation. Then:*
1. *Pointwise on every realization of $(x', H)$:*
   $$I_w \le I_w^0(x') + \mathbf{1}\{D\}, \qquad 0 \le C_w \le P_{\text{wave}} \cdot L_{\max}.$$
2. *Hence, with **zero** independence assumption between $D$ and the hash tables $H = (T_0, \dots, T_4)$:*
   $$\mathbb{E}[I_w \cdot C_w] \le \mathbb{E}_{x'}\!\left[I_w^0(x') \cdot \mathbb{E}_H[C_w \mid x']\right] + \Pr[D] \cdot P_{\text{wave}} \cdot L_{\max}.$$
3. *For every fixed $x'$ with $I_w^0(x') = 1$, since $H$ is drawn independently of $s$ (and hence of $x'$) and is exact 3-wise (in particular 2-wise) independent on $\{0, 1\}^{128}$:*
   $$\mathbb{E}_H[C_w \mid x'] \le P_{\text{wave}} \cdot \frac{(2w + 1) M_{\text{step}}}{2 \cdot 2^{128}} + 4,$$
   *where $M_{\text{step}} = M / W_{\text{waves}}$ and the $+4$ accounts for at most 4 exact-key matches in wave $w$ (since $G \cdot S < 2r$, $x'$ has at most 2 representations mod $r$, each with at most 1 giant twin).*
4. *Summing over $w = 0, \dots, W_{\text{waves}} - 1$ gives:*
   $$\sum_{w=0}^{W_{\text{waves}}-1} \mathbb{E}[I_w] \le \sum_{w=0}^{W_{\text{waves}}-1} \Pr[I_w^0 = 1] + W_{\text{waves}} \cdot \Pr[D] = e_{\text{waves\_ub}},$$
   $$\sum_{w=0}^{W_{\text{waves}}-1} \mathbb{E}[I_w \cdot C_w] \le P_{\text{wave}} \!\left(\sum_{w=0}^{W_{\text{waves}}-1} \Pr[I_w^0 = 1] \cdot \left(\frac{(2w+1) M_{\text{step}}}{2 \cdot 2^{128}} + \frac{4}{P_{\text{wave}}}\right) + W_{\text{waves}} \cdot \Pr[D] \cdot L_{\max}\right).$$

*Proof:*
- **(1)** On the complement $D^c$, neither target packet is dropped and the second-arriving target packet encounters the first-arriving target packet within at most $L_{\max}$ chain steps during wave $W_{\text{hit}} = \max(w_B(x'), w_G(x'))$, halting the algorithm at the wave-$W_{\text{hit}}$ barrier. Thus $I_w = 0$ for all $w > W_{\text{hit}}$ on $D^c$, so $I_w \le I_w^0(x') + \mathbf{1}\{D\}$ holds pointwise. Meanwhile, `p256_home_insert_and_probe_batch` enforces a deterministic counter `x8 = 8192` inside `L_hipb_chain_loop`, so each of the at most $P_{\text{wave}}$ packets in wave $w$ executes at most $L_{\max} = 8192$ chain steps deterministically on every realization. Thus $0 \le C_w \le P_{\text{wave}} \cdot L_{\max}$ pointwise.
- **(2)** Multiplying $I_w \le I_w^0(x') + \mathbf{1}\{D\}$ by $C_w \ge 0$ gives $I_w \cdot C_w \le I_w^0(x') \cdot C_w + \mathbf{1}\{D\} \cdot P_{\text{wave}} \cdot L_{\max}$ pointwise. Taking expectations and applying the tower property to $\mathbb{E}[I_w^0(x') \cdot C_w]$ yields (2). Crucially, the overflow/drop indicator $\mathbf{1}\{D\}$ is NEVER multiplied by an unconditional expected chain length: it is bounded by the deterministic worst-case cap $P_{\text{wave}} \cdot L_{\max}$.
- **(3)** Fix any $x' \in [0, r)$ with $I_w^0(x') = 1$ (so $w \le \max(w_B, w_G)$). This deterministically fixes the exact multisets of baby and giant $x$-coordinates generated in waves $0, \dots, w$. Because any dropped packet performs 0 chain steps and any truncated bucket performs $\le L_{\max}$ steps, $C_w$ is bounded above by the total number of $(p, q)$ pairs where $p$ is a packet probed in wave $w$, $q$ is a packet already inserted into the opposite table, and $H(x(p)) = H(x(q))$. In baby half-wave $w$, $M_{\text{step}}$ baby packets probe $w M_{\text{step}}$ giant packets in Table 1; in giant half-wave $w$, $M_{\text{step}}$ giant packets probe $(w+1) M_{\text{step}}$ baby packets in Table 0. For every pair with $x(p) \ne x(q)$, exact 2-wise independence of $H$ (from Lemma 4) over the fresh hash tables $H$ independent of $x'$ gives $\Pr_H[H(x(p)) = H(x(q)) \mid x'] = 2^{-128}$. For exact-key pairs $x(p) = x(q)$: all $M$ baby $x$-coordinates are distinct, and any giant $x$-coordinate occurs at most twice (a point and its negation). Because $G \cdot S < 2r$, any $x' \in [0, r)$ has at most 2 representations $x' \equiv \pm u - vS \pmod{r}$ with $u \in \{1, \dots, M\}, v \in \{1, \dots, G\}$, each with at most 1 giant twin, yielding at most 4 exact-key pairs $(p, q)$ in wave $w$ (charged explicitly as $+4/P_{\text{wave}}$ inside `avg_chain_w` in `ledger.py`). Linearity of expectation gives (3) and summing over $w$ gives (4). $\square$

Evaluating the exact pure-`Fraction` sums in `ledger.py` yields:
- $e_{\text{wave\_frac}} = e_{\text{waves\_ub}} / W_{\text{waves}} = 0.6667888328116223$,
- no-drop chain work per effective point: `eff_home_chain_nodrop` $= 3.182433$ insns/pt,
- worst-case drop-event chain work per effective point: `eff_home_chain_drop_wc` $= 0.015993$ insns/pt,
- total rigorous chain work per effective point: `eff_home_chain` $= 3.198427$ insns/pt.

---

## 4. Exact 3-Wise Independent 5-Chunk Simple Tabulation Hashing & Zero-Heuristic Chebyshev Drop Bounds

### 4.1 5-Chunk $(52, 51, 51, 51, 51)$-Bit Simple Tabulation Hash

Each canonical 256-bit $x \in [0, p-1] \subset \{0, 1\}^{256}$ is partitioned bijectively into 5 disjoint bit-slices:
- $c_0 = x[51:0]$ (52 bits),
- $c_1 = x[102:52]$ (51 bits),
- $c_2 = x[153:103]$ (51 bits),
- $c_3 = x[204:154]$ (51 bits),
- $c_4 = x[255:205]$ (51 bits).

Five independent uniform random tables $T_0: \{0,1\}^{52} \to \{0,1\}^{128}$ and $T_1, T_2, T_3, T_4: \{0,1\}^{51} \to \{0,1\}^{128}$ are generated from fresh random coins at startup (total $2^{52} + 4 \cdot 2^{51} = 3 \cdot 2^{52}$ entries $\times 16\text{ B} = 3 \cdot 2^{56}\text{ B} = 192\text{ PiB}$ per node; generation cost charged in full at 16 instructions/entry $\approx 0.3174\%$ of active run work). The hash is
$$H(x) = \bigoplus_{i=0}^{4} T_i[c_i(x)] \in \{0, 1\}^{128}.$$

**Lemma 4 (Exact 3-Wise Independence & Zero Bias, Pǎtraşcu–Thorup).**
*For any three distinct keys $x_1, x_2, x_3 \in \{0,1\}^{256}$, the triple $(H(x_1), H(x_2), H(x_3))$ is **exactly uniformly distributed** on $(\{0,1\}^{128})^3$.*
*Proof:* Among any 3 distinct 5-tuples $(c_0, \dots, c_4)$, some coordinate $i$ distinguishes $x_1$ from $x_2$; if $x_3$ agrees with one of them on $i$, some other coordinate $j$ distinguishes $x_3$ from that key. In all cases, each of $x_1, x_2, x_3$ contains at least one table entry not shared with both others (the 3 incidence vectors over $\mathbb{F}_2$ are linearly independent). Hence $H(x_1), H(x_2), H(x_3)$ are mutually independent uniform 128-bit strings with **zero modular bias**. $\square$

Full 128-bit disjoint bit extraction from $H(x) = (h_0, h_1)$:
- Stage-0 routing digit (35 bits): $d_0 = h_0 \bmod 2^{35}$.
- Stage-1 routing digit (36 bits): $d_1 = (h_0 \gg 35) \mid ((h_1 \& \texttt{0x7f}) \ll 29)$.
- Home bucket index (57 bits): $b = h_1 \gg 7 \in [0, 2^{57})$.
- Together $(d_0, d_1, b)$ form a bijection onto $\{0, 1\}^{128}$ ($H_{\text{space}} = N \cdot B_{\text{buckets}} = 2^{71} \cdot 2^{57} = 2^{128}$).

### 4.2 Unconditional Chebyshev Overflow & Chain-Cap Drop Bounds

By Lemma 4, conditioned on the target key's hash $H(x^*)$:
- Every other distinct key $x_j \ne x^*$ remains uniformly distributed on $\{0,1\}^{128}$, and any two distinct keys $x_j, x_k \ne x^*$ remain **pairwise independent**.
- In the baby stream, all $M$ points have distinct $x$-coordinates (since $M < r/2$). In the giant stream, each $x$-coordinate appears at most twice ($P_v$ and $-P_v$), so the variance of any bin count $L$ is at most $2 \mathbb{E}[L]$, and a target twin $-P_{v^*}$ adds at most $+1$ deterministically.

Using exact pure-`Fraction` arithmetic in `ledger.py`:
1. **Home arena overflow** ($C_{\text{arena}} = 102{,}923{,}875{,}435{,}507{,}878$, 1% slack above $\mu_{\text{node}} = M/N$):
   - Baby target: $p_{\text{drop,arena,baby}} \le \mu_{\text{node}} / (C_{\text{arena}} - \mu_{\text{node}})^2 = 9.8131 \times 10^{-14}$.
   - Giant target: $p_{\text{drop,arena,giant}} \le 2 \mu_{\text{node}} / (C_{\text{arena}} - \mu_{\text{node}})^2 = 1.9626 \times 10^{-13}$.
2. **2-stage radix-$2^{35} \times 2^{36}$ routing port overflow** ($C_{\text{port},0} = 372{,}224$, $C_{\text{port},1} = 186{,}880$, 512x slack per stage). In Stage 0, each of the $M_{\text{wave}}$ local packets hits port $d_0^*$ with probability $2^{-35}$, giving mean $\mu_{\text{port},0} = M_{\text{wave}}/2^{35} \approx 0.724$. In Stage 1, each of the $2^{35} M_{\text{wave}}$ packets across the target's column traverses intermediate node $(d_0^*, \text{col})$ and exits port $d_1^*$ iff $(d_0, d_1) = (d_0^*, d_1^*)$ (probability $2^{-71}$), giving mean $\mu_{\text{port},1} = (2^{35} M_{\text{wave}})/2^{71} = M_{\text{wave}}/2^{36} \approx 0.362$:
   - Baby target (union bound over 2 stages): $p_{\text{drop,route,baby}} \le \mu_{\text{port},0}/(C_{\text{port},0}-\mu_{\text{port},0})^2 + \mu_{\text{port},1}/(C_{\text{port},1}-\mu_{\text{port},1})^2 = 1.5653 \times 10^{-8}$.
   - Giant target (union bound over 2 stages, factor 2 for possible twins): $p_{\text{drop,route,giant}} \le 3.1379 \times 10^{-8}$.
3. **Deterministic $L_{\max} = 8192$ chain-cap truncation** (condition on $H(x^*)$; bin load $\mu_{\text{bkt}} = M / 2^{128} \approx 0.7071$):
   - Target baby in Table 0 missed by giant probe ($\ge L_{\max} - 1$ other baby keys in bin $H(x^*)$):
     $$p_{\text{drop,chain,baby}} \le \frac{\mu_{\text{bkt}}}{(L_{\max} - 1 - \mu_{\text{bkt}})^2} = 1.0541 \times 10^{-8}.$$
   - Target giant in Table 1 missed by baby probe (accounting for possible target twin $+1$ and variance factor 2):
     $$p_{\text{drop,chain,giant}} \le \frac{2 (1 + \mu_{\text{bkt}})}{(L_{\max} - 1 - (1 + \mu_{\text{bkt}}))^2} = 5.0909 \times 10^{-8}.$$
4. **Union bound over all target-drop events:**
   $$\Pr[D] \le p_{\text{drop,total}} = 1.0848261378640081 \times 10^{-7}, \qquad p_{\text{run,succ}} = 1 - p_{\text{drop,total}} \ge 0.9999998915173862.$$
5. **Gated success probability:**
   $$p_{\text{succ}} = p_{\text{gate}} \cdot p_{\text{run,succ}} \ge 0.39001 > 0.39.$$

---

## 5. Complete Pure-`Fraction` Cost & Memory Ledger

All work terms are computed in exact rational arithmetic (`fractions.Fraction`) directly from the parsed instruction counts of `p256_arith.s` and `p256_kernels.s` in `ledger.py`:

| Component | Exact Cost Formula | Value / Contribution |
| --- | --- | ---: |
| Forward batch (`L_bfwd_loop`) | $128$ insns / pair | $64.0000$ insns/pt |
| Fused bwd + dual-x + tab5 + Stage-0 (`L_bdhs_loop`) | $772$ insns / pair | $386.0000$ insns/pt |
| Batch $F_p$ inversion + call/link overhead | $(255 \cdot 94 + 15 \cdot 115 + 15 + 64 + 34 + 43 + 32 + 8 B_{\text{inv}}) / (2 B_{\text{inv}})$ | $4.0987$ insns/pt |
| **Subtotal `arith_hash_r0`** | | **`454.0987` insns/pt** |
| Stage-1 routing (`L_rs1_loop` + link) | $17 + 4$ | `21.0000` insns/pt |
| Home insert/probe fixed (`L_hipb_pkt_loop` non-chain + 1) | $19 + 1$ | `20.0000` insns/pt |
| Home chain scan — no-drop exact (`L_hipb_chain_loop` = 12) | Exact $\sum \Pr[I_w^0=1] \cdot \text{avg\_chain}_w \cdot 12$ | `3.1824` insns/pt |
| Home chain scan — drop worst-case ($\Pr[D] \cdot L_{\max} \cdot 12$) | Exact $W_{\text{waves}} \cdot p_{\text{drop,total}} \cdot 8192 \cdot 12$ | `0.0160` insns/pt |
| **Effective per-point total (`eff_total_per_pt`)** | | **`498.2972` insns/pt** |
| Bucket zeroing (`p256_zero_buckets`, $2 \times 2^{57}$ buckets/node) | $35 / 64 = 0.546875$ insns/bucket | $0.2315\%$ of run |
| 5-chunk tabulation table gen ($3 \cdot 2^{52}$ entries/node) | $16$ insns/entry | $0.3174\%$ of run |
| Wave barriers, ptr resets, Y-tables, X-advances, verify & extract | Charged in full in `ledger.py` | $0.0132\%$ of run |
| **Expected wave fraction (`e_wave_frac`)** | Exact sum over $r$ + $p_{\text{drop,total}}$ | `0.666789` |
| **Gate probability (`p_gate`)** | $K_{\text{gate}} / 2^{64}$ | `0.3900100` |
| **Claimed `time_log2` ($\mathbb{E}[W]/1000$)** | Exact `Fraction` enclosure `[125.56011785094961, ...5052]` | **`125.560118` (`62780059/500000`)** |
| **Preprocessing `prep_log2`** (included in total) | Bucket zero + tab5 + Y-tables | `118.050839` (`118050839/1000000`) |

### Per-Node Peak RAM Breakdown ($< 2^{64}$ B, Flat 64-Bit Addressing)

| Structure | Bytes per Node |
| --- | ---: |
| Two 64 B record arenas ($2 \times C_{\text{arena}} \times 64$) | `13,174,256,055,745,008,384` |
| Two bucket arrays ($2 \times 2^{57} \times 8$) | `2,305,843,009,213,693,952` |
| 2-stage routing buffers ($(2^{35} \cdot 372{,}224 + 2^{36} \cdot 186{,}880) \times 64$) | `1,640,436,164,269,703,168` |
| Routing port pointer pairs ($(2^{35} + 2^{36}) \times 16$) | `1,649,267,441,664` |
| 5-chunk simple tabulation tables ($3 \cdot 2^{56}$ B) | `216,172,782,113,783,808` |
| Local Y-tables, batch scratch, code & stack | `52,428,800` |
| **Total per-node peak RAM** | **`17,336,709,660,662,059,776` ($\le 2^{63.910464}\text{ B} < 2^{64}\text{ B}$)** |
| **Total cluster peak RAM ($N = 2^{71}$ nodes)** | **`40,935,148,312,376,445,796,447,396,325,369,522,946,048` ($\le 2^{134.910464}\text{ B}$)** |

---

## 6. Verification Scope & Honest Limitations

- `experiment.py` (Python stdlib only, `python3 -I` compatible, loads sibling `ledger.py` via `importlib.util.spec_from_file_location` from `/snapshot/files` or `Path(__file__).resolve().parent`) verifies: (1) full-width NIST P-256 lazy $[0, 2^{256}-1]$ Montgomery multiplication/squaring, carry-only reduction, single-pass `lazy_add1` and `lazy_canon_sub`, and fused dual-pair batch-inversion formulas; (2) exact 3-wise independence and bit-slice bijection of the 5-chunk $(52, 51, 51, 51, 51)$ simple tabulation hash and full 128-bit $(35+36+57)$ disjoint bit extraction; (3) exact 2D dual-pair covering bijection and interleaved dual-table BSGS recovery on small prime curves with deterministic $L_{\max}$ chain-cap semantics (including $Q = \mathcal{O}$, $\Delta x = 0$, random shifts, and wave early stopping); and (4) exact pure-`Fraction` ledger reproduction from `p256_arith.s` and `p256_kernels.s`.
- All 10 AArch64 kernels in `p256_arith.s` and `p256_kernels.s` have additionally been assembled with `clang` and natively executed on arm64 against exact Python P-256 references (including the deterministic $L_{\max} = 8192$ truncation boundary), with `otool -tV` instruction counts matching `ledger.py` identically.
- **Limitations:** This is an analytic classical construction requiring exponential cluster storage ($2^{134.910464}\text{ B}$ across $2^{71}$ nodes). Small-scale and kernel-level tests do not constitute a production-scale 256-bit discrete-logarithm execution, and hosted `llm_verifier` preflight and Astra review have not yet run locally.
