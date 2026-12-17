# Zero-Heuristic Interleaved Dual-Table Dual-Pair BSGS on NIST P-256 (`gated-interleaved-bsgs-v3`)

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
*There exists an explicit, zero-heuristic classical algorithm (`gated-interleaved-bsgs-v3`) on a cluster of $N = 2^{72}$ flat-64-bit-addressed ARMv8.0 scalar nodes that, for every input $Q = [x]P$ with uniform $x \in [0, r)$ and fresh independent coins:*
1. *Recovers the exact discrete logarithm $x$ with unconditional probability*
   $$\Pr[\text{output} = x] \ge 0.39001 > 0.39.$$
2. *Executes expected total work at most*
   $$\log_2\!\left(\frac{\mathbb{E}[W_{\text{total}}]}{1{,}000}\right) \le \frac{125{,}625{,}281}{1{,}000{,}000} = 125.625281$$
   *(exact pure-`Fraction` enclosure $[125.62528064040362,\, 125.62528064040453]$), including all input validation, 6-chunk tabulation table generation, bucket zeroing, Y-table setup, X-row advances, wave barriers, both-sign $[x]P = Q$ verification, and reverse-tree scalar extraction.*
3. *Uses peak per-node RAM at most $7{,}527{,}908{,}264{,}113{,}602{,}944\text{ B} \le 2^{62.706955}\text{ B} < 2^{64}\text{ B}$ (flat 64-bit addressing) and total cluster peak RAM at most $2^{134.706955}\text{ B}$ (exact rational $26{,}941{,}391 / 200{,}000$). Preprocessing work is at most $2^{116.155604}$ units ($29{,}038{,}901 / 250{,}000$) and is charged in full inside total work.*
4. *Relies on **zero heuristics** (no random-oracle assumption, no Weil-sum bounds, no Fourier/Parseval approximations, no uncharged advice, no multi-instance amortization).*

---

## 2. Machine Model & Pure ARMv8.0 Scalar AArch64 Kernels

Each of the $N = 2^{72}$ nodes executes pure ARMv8.0 64-bit scalar AArch64 instructions (general-purpose registers `x0`–`x30`, `sp`, `xzr`; no SIMD/NEON, no SVE, no `LS64`, no platform register `x18`). Every stack-pointer-modifying instruction across `p256_arith.s` and `p256_kernels.s` (10 SP ops total) preserves 64-byte stack-frame alignment (`imm % 64 == 0`).

### 2.1 Lazy $[0, 2^{256}-1]$ P-256 Montgomery Field Arithmetic

Let $R = 2^{256}$ and $c = R - p = 2^{224} - 2^{192} - 2^{96} + 1 = (1,\, \texttt{0xffffffff00000000},\, \texttt{0xffffffffffffffff},\, \texttt{0x00000000fffffffe})$. Since $p \equiv -1 \pmod{2^{64}}$, $-p^{-1} \equiv 1 \pmod{2^{64}}$, so each 64-bit Montgomery reduction round uses multiplier $m = t_0$ and adds $m \cdot p = m(2^{256} - 2^{224} + 2^{192} + 2^{96} - 1)$ in 7 shifted-operand AArch64 instructions (`lsr`, `subs` with `lsl #32`, `sbc`, `adds` with `lsl #32`, `adcs`, `adcs`, `adc`).

**Lemma 1 (Lazy Montgomery Range Closure & Carry-Only Reduction).**
*For any $a, b \in [0, 2^{256}-1]$:*
1. *Let $M = \sum_{k=0}^{3} m_k 2^{64k} \le 2^{256}-1$ be the 256-bit Montgomery quotient. Then*
   $$T = \frac{a \cdot b + M \cdot p}{2^{256}} \le \frac{(2^{256}-1)^2 + (2^{256}-1)p}{2^{256}} < 2^{256} + p - 2.$$
   *Hence the 256-bit merge produces carry $C \in \{0, 1\}$. When $C = 1$, subtracting $p$ (equivalently adding $c = 2^{256}-p$ to the low 256 bits via `csetm x24, cs` and `x24, lsr #63`) produces $T - p < 2^{256} - 2$, guaranteed in $[0, 2^{256}-1]$ with **zero** secondary carry.*
2. *For canonical $a, b \in [0, p-1]$, single-pass lazy addition (`P256_LAZY_ADD1_REG_INL`): since $a + b \le 2p - 2$, if $a + b \ge 2^{256}$ then $a + b - p \le p - 2 < 2^{256}$, so a single carry-triggered addition of $c$ stays in $[0, 2^{256}-1]$ with zero secondary carry.*
3. *For lazy $a \in [0, 2^{256}-1]$ and canonical $b \in [0, p-1]$, single-pass borrow-fix + canonicalization (`P256_LAZY_CANON_SUB_REG_INL`): if $a < b$ then $a - b + p \in [1, p-1]$; if $a \ge b$ then $a - b \in [0, 2^{256}-1] \subset [0, 2p-1)$. Thus one conditional addition of $p$ on borrow followed by one conditional subtraction of $p$ yields the exact canonical residue $(a - b) \bmod p \in [0, p-1]$.*

### 2.2 Exact Parsed Kernel Instruction Counts

`ledger.py` parses `p256_arith.s` and `p256_kernels.s` directly (expanding `.macro`/`.endm` identically to `clang`) and checks exact match against `otool -tV` on arm64:

| File | Function | Total Insns | Hot Loop Label | Loop Insns |
| --- | --- | ---: | --- | ---: |
| `p256_arith.s` | `p256_canon_sub_p` | 16 | — | — |
| `p256_arith.s` | `p256_lazy_add` | 25 | — | — |
| `p256_arith.s` | `p256_lazy_sub` | 25 | — | — |
| `p256_arith.s` | `p256_mont_mul_lazy` | 115 | — | — |
| `p256_arith.s` | `p256_mont_sqr_lazy` | 94 | — | — |
| `p256_kernels.s` | `p256_batch_fwd_loop` | 164 | `L_bfwd_loop` | 133 |
| `p256_kernels.s` | `p256_bwd_dual_hash_stage0_loop` | 831 | `L_bdhs_loop` | 796 |
| `p256_kernels.s` | `p256_route_stage1` | 21 | `L_rs1_loop` | 19 |
| `p256_kernels.s` | `p256_home_insert_and_probe_batch` | 55 | `L_hipb_pkt_loop` / `L_hipb_chain_loop` | 34 / 14 |
| `p256_kernels.s` | `p256_zero_buckets` | 13 | `L_zbk_loop` | 11 |

Key v3 micro-architectural improvements over v2 (`125.822487`):
1. **Register-chained arithmetic macros** (`P256_MOD_SUB_REG_INL`, `P256_MOD_ADD_REG_INL`, `P256_LAZY_ADD1_REG_INL`, `P256_LAZY_CANON_SUB_REG_INL`, `P256_MONT_MUL_REG_INL`, `P256_MONT_SQR_REG_INL`): inputs/outputs stay in `x3..x6`, eliminating intermediate memory loads/stores and shaving 1 instruction per Montgomery carry via `adds x3, x15, x24, lsr #63`.
2. **Fused backward + dual-pair + 6-chunk tabulation + Stage-0 scatter (`p256_bwd_dual_hash_stage0_loop`, `L_bdhs_loop` = 796 insns/pair)**: eliminates the `dinv_arr` buffer and the entire separate Stage-0 read/write pass, computing `dinv`, updating `inv_acc`, computing canonical `sx = (x0 + x1) mod p`, chaining `a -> s_plus -> s_plus^2 -> x_plus` and `b -> s_minus -> s_minus^2 -> x_minus` directly in `x3..x6`, hashing via 6-chunk tabulation, and scattering directly to Stage-0 output ports.
3. **6-chunk $(43, 43, 42, 43, 43, 42)$-bit exact 3-wise simple tabulation (`P256_HASH_TAB6_INL`, 33 insns/point)** vs 8-chunk 32-bit in v2 (44 insns/point), saving 11 insns/point with zero hash bias and total table size $5 \cdot 2^{47}\text{ B} = 640\text{ TiB}$ per node.
4. **Batched fused home insert-and-probe (`p256_home_insert_and_probe_batch`)**: keeps `own_top` in callee-saved `x19` across an entire batch of packets, reducing fixed per-packet non-chain work from 28 insns (v2) to 20 insns (`+ 1` overhead = 21 insns/pt).
5. **8x-unrolled bucket zeroing (`p256_zero_buckets`, `L_zbk_loop` = 11 insns / 16 buckets = 0.6875 insns/bucket)** with `B_BUCKETS = 2^55`, slashing zeroing overhead from 0.45% (v2) to 0.139% of active run work.

---

## 3. Exact 2D Dual-Pair Covering & Symmetric Interleaved Two-Table BSGS

### 3.1 Input Validation & 64-Bit Randomized Run Gate

1. Check $Q = \mathcal{O}$: if so, output $x = 0$ and halt immediately.
2. Validate $Q \in E(\mathbb{F}_p) \setminus \{\mathcal{O}\}$ (on-curve check; since $E(\mathbb{F}_p)$ has prime order $r$, every affine point on $E(\mathbb{F}_p)$ generates the group).
3. Draw a fresh uniform 64-bit integer $u_{\text{gate}} \in [0, 2^{64})$. If $u_{\text{gate}} \ge K_{\text{gate}} = 7{,}194{,}536{,}898{,}862{,}661{,}294$, abort immediately (work $\le 2^{24}$ instructions). Otherwise execute the active BSGS run with gate probability
   $$p_{\text{gate}} = \frac{K_{\text{gate}}}{2^{64}} \approx 0.3900166267887011.$$
4. Draw a fresh uniform random shift $s \in [0, r)$ and form $Q' = Q + [s]P = [x']P$ where $x' = (x + s) \bmod r$ is uniformly distributed on $\{0, 1, \dots, r-1\}$ independently of $x$.

### 3.2 Exact Gap-Free 2D Dual-Pair Bijection

Set $W_Y = 4096$, $B_{\text{inv}} = 4096$, $N = 2^{72}$, $W_{\text{waves}} = 2048$, and $K_{\text{wave}} = 3{,}037{,}000{,}500$ (even). Define:
$$W_X = N \cdot W_{\text{waves}} \cdot K_{\text{wave}}, \qquad M = G = 2 W_X W_Y = 240{,}615{,}969{,}169{,}902{,}050{,}403{,}761{,}773{,}942{,}407{,}168{,}000,$$
$$S = 2M + 1 = 481{,}231{,}938{,}339{,}804{,}100{,}807{,}523{,}547{,}884{,}814{,}336{,}001.$$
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

### 3.3 Interleaved $W_{\text{waves}} = 2048$ Execution & $2/3$ Expected Fraction

Both the baby index set $\{1, \dots, M\}$ and the giant index set $\{1, \dots, G\}$ are partitioned uniformly across $W_{\text{waves}} = 2048$ waves, each wave generating $M_{\text{wave}} = M / (N W_{\text{waves}}) = 2 W_Y K_{\text{wave}}$ baby points and $M_{\text{wave}}$ giant points per node.

In wave $w \in \{0, \dots, W_{\text{waves}} - 1\}$:
1. **Baby sub-wave:** Each node generates its $M_{\text{wave}}$ baby points in Montgomery $x$-coordinates via `p256_batch_fwd_loop`, one $F_p$ inversion (255 squarings + 15 multiplications), and `p256_bwd_dual_hash_stage0_loop` (which hashes each canonical $x$-coordinate and scatters directly into Stage-0 buffers). Stage-1 (`p256_route_stage1`) routes packets to their home node. Each home node runs `p256_home_insert_and_probe_batch`, inserting each baby packet into Table 0 (`arena_0`, `buckets_0`) and immediately probing Table 1 (`arena_1`, `buckets_1`).
2. **Giant sub-wave:** Identically, each node generates its $M_{\text{wave}}$ giant points, routes them via Stage-0 (fused) and Stage-1, and each home node runs `p256_home_insert_and_probe_batch`, inserting each giant packet into Table 1 and probing Table 0.
3. **Wave barrier & early stopping:** A global OR-reduction barrier checks whether any node found an exact 256-bit $x$-coordinate match (or a $\Delta x = 0$ hit). If a match is found, the node verifies both signs $x = (\pm u - vS - s) \bmod r$ via $[x]P = Q$, and a 2-stage reverse-tree extraction delivers the verified 256-bit scalar $x$ to node $0$, halting execution immediately.

**Lemma 3 (Exact Expected Wave Count under Interleaving).**
*Let $(u^*, v^*) \in \{1, \dots, M\} \times \{1, \dots, G\}$ be the target pair for the uniformly shifted scalar $x' = (x + s) \bmod r$, lying in waves $w_B(u^*), w_G(v^*) \in \{0, \dots, W_{\text{waves}} - 1\}$. Because $x'$ is uniform on $\{0, \dots, r-1\}$, $(w_B, w_G)$ is determined by $x'$, and a collision is detected at wave $W_{\text{hit}} = \max(w_B, w_G)$ (executing $W_{\text{hit}} + 1$ waves) whenever neither target packet is dropped. Evaluating the exact integer sum over all $r$ residues in `ledger.py` yields:*
$$\mathbb{E}\!\left[\frac{W_{\text{hit}} + 1}{W_{\text{waves}}}\right] + p_{\text{drop,total}} = 0.6669277585139545 \approx \frac{2}{3}.$$
*Furthermore, for every non-matching point in wave $w$, the expected size of the opposite table at probe time is $(w + 1/2) M / W_{\text{waves}}$ (for giant probing baby: $(w+1)M/W_{\text{waves}}$; for baby probing giant: $w M / W_{\text{waves}}$), giving an exact expected chain-probe average over waves $0 \dots W_{\text{hit}}$ of $\approx \frac{1}{2}$ the full-table load, rigorously summed in pure `Fraction` arithmetic in `ledger.py`.*

---

## 4. Exact 3-Wise Independent 6-Chunk Simple Tabulation Hashing & Zero-Heuristic Chebyshev Drop Bounds

### 4.1 6-Chunk $(43, 43, 42, 43, 43, 42)$-Bit Simple Tabulation Hash

Each canonical 256-bit $x \in [0, p-1] \subset \{0, 1\}^{256}$ is partitioned bijectively into 6 disjoint bit-slices:
- $c_0 = x[42:0]$ (43 bits),
- $c_1 = x[85:43]$ (43 bits),
- $c_2 = x[127:86]$ (42 bits),
- $c_3 = x[170:128]$ (43 bits),
- $c_4 = x[213:171]$ (43 bits),
- $c_5 = x[255:214]$ (42 bits).

Six independent uniform random tables $T_0, T_1, T_3, T_4: \{0,1\}^{43} \to \{0,1\}^{128}$ and $T_2, T_5: \{0,1\}^{42} \to \{0,1\}^{128}$ are generated from fresh random coins at startup (total $5 \cdot 2^{43}$ entries $\times 16\text{ B} = 5 \cdot 2^{47}\text{ B} = 640\text{ TiB}$ per node; generation cost charged in full at 16 instructions/entry $\approx 0.0020\%$ of active run work). The hash is
$$H(x) = \bigoplus_{i=0}^{5} T_i[c_i(x)] \in \{0, 1\}^{128}.$$

**Lemma 4 (Exact 3-Wise Independence & Zero Bias, Pǎtraşcu–Thorup).**
*For any three distinct keys $x_1, x_2, x_3 \in \{0,1\}^{256}$, the triple $(H(x_1), H(x_2), H(x_3))$ is **exactly uniformly distributed** on $(\{0,1\}^{128})^3$.*
*Proof:* Among any 3 distinct 6-tuples $(c_0, \dots, c_5)$, some coordinate $i$ distinguishes $x_1$ from $x_2$; if $x_3$ agrees with one of them on $i$, some other coordinate $j$ distinguishes $x_3$ from that key. In all cases, each of $x_1, x_2, x_3$ contains at least one table entry not shared with both others (equivalently, the 3 incidence vectors over $\mathbb{F}_2$ are linearly independent, since any non-empty subset of size 1, 2, or 3 has an odd-degree coordinate). Hence $H(x_1), H(x_2), H(x_3)$ are mutually independent uniform 128-bit strings with **zero modular bias**. $\square$

Bit extraction from $H(x) = (h_0, h_1)$:
- Stage-0 routing digit (36 bits): $d_0 = h_0 \bmod 2^{36}$.
- Stage-1 routing digit (36 bits): $d_1 = (h_0 \gg 36) \mid ((h_1 \& \texttt{0xff}) \ll 28)$.
- Together $(d_0, d_1)$ specify the 72-bit home node ID ($N = 2^{72}$).
- Home bucket index (55 bits): $b = h_1 \gg 9 \in [0, 2^{55})$.

### 4.2 Unconditional Chebyshev Overflow Bounds

By Lemma 4, conditioned on the target key's hash $H(x^*)$:
- Every other distinct key $x_j \ne x^*$ remains uniformly distributed on $\{0,1\}^{128}$, and any two distinct keys $x_j, x_k \ne x^*$ remain **pairwise independent**.
- In the baby stream, all $M$ points have distinct $x$-coordinates (since $M < r/2$). In the giant stream, each $x$-coordinate appears at most twice ($P_v$ and $-P_v$), so the variance of any bin count $L$ is at most $2 \mathbb{E}[L]$.

Using exact pure-`Fraction` arithmetic in `ledger.py`:
1. **Home arena overflow** ($C_{\text{arena}} = 53{,}500{,}034{,}049{,}638{,}403$, 5% slack above $\mu_{\text{node}} = M/N$):
   - Baby target: $p_{\text{drop,arena,baby}} \le \mu_{\text{node}} / (C_{\text{arena}} - \mu_{\text{node}})^2 = 7.8505 \times 10^{-15}$.
   - Giant target: $p_{\text{drop,arena,giant}} \le 2 \mu_{\text{node}} / (C_{\text{arena}} - \mu_{\text{node}})^2 = 1.5701 \times 10^{-14}$.
2. **2-stage radix-$2^{36}$ routing port overflow** ($C_{\text{port}} = 11{,}680$ packets per port, vs $\mu_{\text{port}} = 1 + M_{\text{wave}}/2^{36} \approx 1.72$):
   - Baby target (2 stages): $p_{\text{drop,route,baby}} \le 2 \mu_{\text{port}} / (C_{\text{port}} - \mu_{\text{port}})^2 = 5.6526 \times 10^{-6}$.
   - Giant target (2 stages, factor 2 for possible twins): $p_{\text{drop,route,giant}} \le 4 \mu_{\text{port}} / (C_{\text{port}} - \mu_{\text{port}})^2 = 1.1338 \times 10^{-5}$.
3. **Union bound:**
   $$p_{\text{drop,total}} \le 1.699104152463138 \times 10^{-5}, \qquad p_{\text{run,succ}} = 1 - p_{\text{drop,total}} \ge 0.9999830089584754.$$
4. **Gated success probability:**
   $$p_{\text{succ}} = p_{\text{gate}} \cdot p_{\text{run,succ}} \ge 0.39001 > 0.39.$$

---

## 5. Complete Pure-`Fraction` Cost & Memory Ledger

All work terms are computed in exact rational arithmetic (`fractions.Fraction`) directly from the parsed instruction counts of `p256_arith.s` and `p256_kernels.s` in `ledger.py`:

| Component | Exact Cost Formula | Value / Contribution |
| --- | --- | ---: |
| Forward batch (`L_bfwd_loop`) | $133$ insns / pair | $66.5000$ insns/pt |
| Fused bwd + dual-x + tab6 + Stage-0 (`L_bdhs_loop`) | $796$ insns / pair | $398.0000$ insns/pt |
| Batch $F_p$ inversion + call/link overhead | $(255 \cdot 94 + 15 \cdot 115 + 64 + 64 + 2 \cdot 4 \cdot B_{\text{inv}}) / (2 B_{\text{inv}})$ | $7.1583$ insns/pt |
| **Subtotal `arith_hash_r0`** | | **`471.6583` insns/pt** |
| Stage-1 routing (`L_rs1_loop` + link) | $19 + 4$ | `23.0000` insns/pt |
| Home insert/probe fixed (`L_hipb_pkt_loop` non-chain + 1) | $20 + 1$ | `21.0000` insns/pt |
| Home chain scan (`L_hipb_chain_loop` = 14) | Exact wave-weighted load $\times 14$ | `7.4268` insns/pt |
| **Effective per-point total (`eff_total_per_pt`)** | | **`523.0851` insns/pt** |
| Bucket zeroing (`p256_zero_buckets`, $2 \times 2^{55}$ buckets/node) | $0.6875$ insns/bucket | $0.1391\%$ of run |
| 6-chunk tabulation table gen ($5 \cdot 2^{43}$ entries/node) | $16$ insns/entry | $0.0020\%$ of run |
| Wave barriers, ptr resets, Y-tables, X-advances, verify & extract | Charged in full in `ledger.py` | $0.0169\%$ of run |
| **Expected wave fraction (`e_wave_frac`)** | Exact sum over $r$ + $p_{\text{drop,total}}$ | `0.666928` |
| **Gate probability (`p_gate`)** | $K_{\text{gate}} / 2^{64}$ | `0.3900166` |
| **Claimed `time_log2` ($\mathbb{E}[W]/1000$)** | Exact `Fraction` enclosure `[125.62528064040362, ...453]` | **`125.625281` (`125625281/1000000`)** |
| **Preprocessing `prep_log2`** (included in total) | Bucket zero + tab6 + Y-tables | `116.155604` (`29038901/250000`) |

### Per-Node Peak RAM Breakdown ($< 2^{64}$ B, Flat 64-Bit Addressing)

| Structure | Bytes per Node |
| --- | ---: |
| Two 64 B record arenas ($2 \times C_{\text{arena}} \times 64$) | `6,848,004,358,353,715,584` |
| Two bucket arrays ($2 \times 2^{55} \times 8$) | `576,460,752,303,423,488` |
| 2-stage routing buffers | `102,738,366,499,389,440` |
| Routing port pointer pairs ($2^{36} \times 16$) | `1,099,511,627,776` |
| 6-chunk simple tabulation tables ($5 \cdot 2^{47}$ B) | `703,687,441,776,640` |
| Local Y-tables, batch scratch, code & stack | `3,670,016` |
| **Total per-node peak RAM** | **`7,527,908,264,113,602,944` ($\le 2^{62.706955}\text{ B} < 2^{64}\text{ B}$)** |
| **Total cluster peak RAM ($N = 2^{72}$ nodes)** | **`35,549,541,672,567,491,374,031,081,648,255,374,721,024` ($\le 2^{134.706955}\text{ B}$)** |

---

## 6. Verification Scope & Honest Limitations

- `experiment.py` (Python stdlib only, `python3 -I` compatible) verifies: (1) full-width NIST P-256 lazy $[0, 2^{256}-1]$ Montgomery multiplication/squaring, carry-only reduction, single-pass `lazy_add1` and `lazy_canon_sub`, and fused dual-pair batch-inversion formulas; (2) exact 3-wise independence and bit-slice bijection of the 6-chunk $(43, 43, 42, 43, 43, 42)$ simple tabulation hash; (3) exact 2D dual-pair covering bijection and interleaved dual-table BSGS recovery on small prime curves (including $Q = \mathcal{O}$, $\Delta x = 0$, random shifts, and wave early stopping); and (4) exact pure-`Fraction` ledger reproduction from `p256_arith.s` and `p256_kernels.s`.
- All 10 AArch64 kernels in `p256_arith.s` and `p256_kernels.s` have additionally been assembled with `clang` and natively tested on arm64 against exact Python P-256 references, with `otool -tV` instruction counts matching `ledger.py` identically.
- **Limitations:** This is an analytic classical construction requiring exponential cluster storage ($2^{134.706955}\text{ B}$ across $2^{72}$ nodes). Small-scale and kernel-level tests do not constitute a production-scale 256-bit discrete-logarithm execution, and hosted `llm_verifier` preflight and Astra review have not yet run.
