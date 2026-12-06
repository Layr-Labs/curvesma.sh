# Machine Model and Analytical Scalar AArch64 Instruction Bounds (`cheon-glv6-v1`)

This document derives conservative **analytical scalar AArch64 instruction-equivalent upper bounds** under `classical-group-work-v2.json` and `tracks/docs/COST_MODEL.md` (`word_bits = 64`, `C = 2,000` scalar AArch64 instruction equivalents per BLS12-381 $G_1$ reference unit). Every arithmetic operation, memory load/store, address calculation, branchless select, cache-line zeroing instruction, and inter-node packet transfer is counted explicitly on 64-bit general-purpose registers (`x0..x30`) without SIMD/NEON or uncharged 128-bit unit-cost primitives.

---

## 1. Flat 64-Bit 2D Mesh Architecture and Per-Node Address Map

For input auxiliary length $1 \le n < r$, let $k(n) = \min(31, \lfloor \log_2 n \rfloor)$, $d(n) = 2^{k(n)}$, and $\text{side\_bits}(n) = \max(32, 37 - \lfloor k(n)/4 \rfloor)$. The cluster is a 2D mesh of $N_{\text{nodes}}(n) = \text{SIDE}(n)^2$ identical 64-bit ARMv8.7-A scalar processors (`+rng`, 256-byte `DC ZVA` zeroing). At the protected scoring parameter $n = 2^{20}$, $k(2^{20}) = 20$, $\text{SIDE} = 2^{32}$, and $N_{\text{nodes}} = 2^{64}$.

Each node $(r_{\text{id}}, c_{\text{id}}) \in \{0, \dots, \text{SIDE}-1\}^2$ has private flat 64-bit byte-addressed RAM strictly below $2^{64}$ bytes:

| Region | Dimensions at $n = 2^{20}$ | Exact Bytes / Node | Purpose |
| --- | --- | ---: | --- |
| `HH_TABLE` | $2^{52}$ buckets $\times$ 16 slots $\times$ 32 B | `2,305,843,009,213,693,952` ($2.000\text{ EiB}$) | Home 16-slot baby-step hash table (`(tag128, valid_1b \| j0_127b)`) |
| `COMB_TABLES` | $10$ tables $\times 2^{51}$ rows $\times$ 128 B | `2,882,303,761,517,117,440` ($2.500\text{ EiB}$) | Local 5-window 51-bit affine Montgomery comb tables for $P_0$ and $A_d$ |
| `STAGE_TX_RX` | $2 \times 2^{32}$ peers $\times C_{\text{link}} \times$ 64 B | `806,144,653,218,938,880` ($0.699\text{ EiB}$) | Double-buffered lockstep Hop-1 / Hop-2 fixed-cap wire packet arrays |
| `PEER_CNT` | $2 \times 2^{32} \times$ 8 B | `68,719,476,736` ($64\text{ GiB}$) | 64-bit per-peer packet slot counters |
| `CAND_BUF` | $64 \times$ 64 B | `4,096` ($4\text{ KiB}$) | Local `(j0_128b, j1_128b)` 244-bit tag-match buffer |
| `SCRATCH_CODE` | Fixed 256 MiB | `268,435,456` ($256\text{ MiB}$) | Machine code, constants, `B_BATCH = 2,048` affine batch arrays, stacks |
| **Total / Node** | | **`5,994,360,139,165,863,936` ($\approx 2^{62.378}\text{ B}$)** | **Strictly $< 2^{64}\text{ B}$ on every node across all $1 \le n < r$** |

Every local pointer is a single 64-bit register `base + (idx << shift)` formed in $\le 2$ scalar AArch64 instructions; no 128-bit emulated addressing or bank-switching is needed anywhere.

---

## 2. Carry-Safe 6-Limb $\mathbb{F}_p$ and 4-Limb $\mathbb{F}_r$ Montgomery Kernels

### 2.1 Overflow-Free 6-Limb CIOS Multiplication Modulo $p$ (`FP_MUL_INSTS = 480`)

The BLS12-381 base-field prime $p < 2^{381}$ occupies 6 little-endian 64-bit words with Montgomery radix $R_p = 2^{384}$ and odd inverse $n_0 = -p^{-1} \bmod 2^{64}$. Crucially, $2p < 2^{382} < 2^{384} = R_p$.

**Exact CIOS Accumulator Bound.** Let $A = \sum_{i=0}^5 a_i 2^{64i} \in [0, p)$ and $B = \sum_{j=0}^5 b_j 2^{64j} \in [0, p)$ be canonical Montgomery residues, and suppose at the start of outer pass $i \in \{0, \dots, 5\}$ the 6-word accumulator $T = \sum_{j=0}^5 t_j 2^{64j}$ satisfies $0 \le T < 2p$ (at $i = 0$, $T = 0$).
1. **Schoolbook row:** $T' = T + a_i B < 2p + (2^{64} - 1)p = (2^{64} + 1)p < 2^{446} < 2^{448}$, so $T'$ fits strictly in 7 words `(t0..t6)` with zero 8th-word carry.
2. **Montgomery reduction row:** With $q = (t_0 \cdot n_0) \bmod 2^{64} \le 2^{64} - 1$, $T'' = T' + q p \equiv 0 \pmod{2^{64}}$ satisfies
   $$T_{\text{next}} = \frac{T''}{2^{64}} < \frac{(2^{64} + 1)p + (2^{64} - 1)p}{2^{64}} = 2p < 2^{382} < 2^{384}.$$
   Hence $T_{\text{next}}$ fits strictly in **6 words** `(t0..t5)` (`t6 == 0` identically at the end of every outer pass $i = 0..5$). One final 6-word conditional subtraction of $p$ (`subs`/`sbcs` + 6 `csel`) returns a strictly canonical residue in $[0, p)$.

**Register Allocation and Exact Instruction Count.** AArch64 provides 31 general-purpose 64-bit registers: `b[0..5]` in `x3..x8`, `p[0..5]` in `x9..x14`, `n0` in `x15`, running accumulator `t0..t6` in `x16..x22` (zero stack spills), and temporaries `x23..x26`:

| Operation inside `fp_mul_p381` | Count | Scalar Instructions | Subtotal |
| --- | ---: | ---: | ---: |
| Prologue: load `b[0..5]` (`3 ldp`), zero `t0..t5` (`6 mov`, or folded into `i=0`) | 1 | 9 | 9 |
| Outer pass $i \in \{0..5\}$: `ldr a_i` (1) + `j=0` cell (`mul, umulh, adds, adc` = 4) + `j=1..5` cells ($5 \times 6 = 30$) | 6 | 35 | 210 |
| Outer pass $i \in \{0..5\}$: `q = t0 * n0` (`mul` = 1) + `j=0` cancel (`mul, umulh, adds, adc` = 4) + `j=1..5` shifted REDC ($5 \times 6 = 30$) + `add t5, t6, carry` (1) | 6 | 36 | 216 |
| Epilogue: `subs`/`sbcs` against `p[0..5]` (6) + `csel` canonical `[0, p)` (6) + store `dst[0..5]` (`3 stp` = 3) + frame/control (6) | 1 | 21 | 21 |
| **Exact Unrolled Total** | | | **456 $\le$ `480`** |

Charging **`FP_MUL_INSTS = 480`** includes a 24-instruction safety margin on every call (and exceeds the pinned `blst_fp_mul` Callgrind measurement of 383 instructions in `COST_MODEL.md` by +97 instructions).

### 2.2 Symmetric 6-Limb Squaring, Modular Add/Sub, Inversion, and $\mathbb{F}_r$ Arithmetic

- **6-Limb Squaring (`FP_SQR_INSTS = 384`):** Computing $\sum_{0 \le i < j \le 5} a_i a_j 2^{64(i+j)}$ once (15 `mul`/`umulh` cells = 90 insts), doubling the 12-word cross-product via `adds` chain (12 insts), adding the 6 diagonal squares $a_i^2$ (24 insts), and running the same 6-pass Montgomery REDC + canonical conditional subtraction ($216 + 21 = 237$ insts, plus 12 load/prologue insts) totals **375** instructions $\le$ **`384`**.
- **6-Limb Add / Sub / Neg (`FP_ADD_INSTS = 64`):** `3 ldp` (operands) + 6 `adds`/`adcs` (or `subs`/`sbcs`) + 6 `subs`/`sbcs` (or `adds`/`adcs` with $p$) + 6 `csel` + `3 stp` = **24–30** instructions $\le$ **`64`**.
- **Field Inversion (`FP_INV_INSTS = 345,568`):** Fermat powering $a^{p-2} \bmod p$ ($\text{bit\_length}(p - 2) = 381$) executes $\le 381$ squarings and $\le 381$ multiplications plus bit-scan/copy overhead $\le 16{,}384$: $381 \times 384 + 381 \times 480 + 16{,}384 = \mathbf{345{,}568}$ instructions.
- **4-Limb Scalar Field $\mathbb{F}_r$ (`FR_MUL_INSTS = 256`, `FR_ADD_INSTS = 48`):** Since $r < 2^{255}$, $2r < 2^{256} = R_r$ (4 limbs). The identical 4-limb CIOS routine uses $4 \times (23 + 24) + 18 = 206 \le \mathbf{256}$ instructions per multiplication and $\le 22 \le \mathbf{48}$ instructions per modular add/sub.

---

## 3. Per-Step Comb, Canonicalizer, Vandermonde Hash, and 2-Hop Routing Budget

### 3.1 Guarded Batched Incomplete Affine $G_1$ Addition (`B_BATCH = 2,048`)

By `proof.md` Lemma 2, unsigned 51-bit comb partial sums for $0 < x < r$ never trigger point doubling or point cancellation ($P + (-P) = \mathcal{O}$); only the trivial identity cases (`acc_inf == 1` or `w_k == 0`) occur, handled by branchless flag masks (`dx_eff = bypass ? 1 : (x2 - x1)` so the Montgomery prefix product is always nonzero in $\mathbb{F}_p^*$, followed by `csel` on `(x3, y3, out_inf)` in $\le 96$ scalar instructions/lane):
- **Full batched lane (`x3, y3`):** `dx = x2 - x1` (`1A`), prefix product (`1M`), inverse unpeel (`2M`), `dy = y2 - y1` (`1A`), $\lambda = \text{dy} \cdot \text{dx}^{-1}$ (`1M`), $\lambda^2$ (`1S`), `x3 = lam^2 - x1 - x2` (`2A`), `y3 = lam*(x1 - x3) - y1` (`1M + 2A`), plus 96 guard/copy instructions $= 5(480) + 384 + 6(64) + 96 = \mathbf{3{,}264}$ instructions/lane (plus amortized `FP_INV_INSTS / 2048 = 168.73` instructions/lane).
- **X-only final comb lane (`x3` only):** Omits `y3` (`-1M - 2A`), costing $4(480) + 384 + 4(64) + 96 = \mathbf{2{,}656}$ instructions/lane (plus `168.73` amortized inversion).
- **Complete 5-window comb step (`COMB_ARITH_PER_STEP_EXACT`):**
  - Multiplicative scalar step $s_{j+1} = s_j \cdot \text{step\_mult} \bmod r$ (`256` insts) + 5 unsigned 51-bit `lsr`/`and` bit-field extractions (`64` insts) $= 320$ instructions.
  - 5 local 128-byte comb-table reads (`base + (w_k << 7)` + `8 ldp` $\le 24$ insts each) $\le 128$ instructions.
  - 3 full batched $G_1$ additions + 1 x-only batched $G_1$ addition + $4 \times \text{FP\_INV\_INSTS} / 2048 = 448 + 3(3{,}264) + 2{,}656 + 674.9375 = \mathbf{13{,}570.9375}$ instructions/step.

### 3.2 1-Mul GLV Canonicalizer + 3-Wise Vandermonde Hash (`CANON_AND_HASH_INSTS = 1,952`)

- **Canonicalizer (`800` insts):** Given canonical $x \in [0, p)$ of a non-identity $G_1$ point, compute $x_1 = \omega_1 x \bmod p$ (`1 FP_MUL = 480`), $x_2 = (2p - x - x_1) \bmod p$ (`2 FP_ADD = 128`), and select $K = x_{\text{canon}} = \min(x, x_1, x_2)$ via two 6-limb `subs`/`sbcs` comparisons and 12 `csel` instructions ($\le 192$ insts). Total: **800** instructions.
- **Vandermonde Hash (`1,152` insts):** Evaluate $y = ((c_2 K + c_1) K + c_0) \bmod p$ via Horner's rule (`2 FP_MUL + 2 FP_ADD = 1,088` insts), convert $y$ out of Montgomery form by multiplying by $1$ (`already absorbed by storing c_2 R_p^{-1}, c_1, c_0 R_p^{-1}` so `mont_mul(mont_mul(K_std, c2_adj) + c1_std, K_std)`? Even simpler: keep $K$ in canonical standard form $[0, p)$, convert $K \mapsto K R_p \bmod p$? No: `(x, y)` in `COMB_TABLES` and `G1` additions are in **canonical Montgomery form** $\tilde{x} = x R_p \bmod p$! Note that $\widetilde{\omega_1 x} = \text{mont\_mul}(\tilde{\omega}_1, \tilde{x}) = (\omega_1 x) R_p \bmod p$ and $2p - \tilde{x} - \widetilde{\omega_1 x} \equiv (\omega_2 x) R_p \pmod p$! Since $x \mapsto x R_p \bmod p$ is a **bijection** on $\mathbb{F}_p$, taking $\tilde{K} = \min(\tilde{x}, \widetilde{\omega_1 x}, \widetilde{\omega_2 x}) \in [0, p)$ is ALREADY an exact $\mu_6$-orbit invariant in $\mathbb{F}_p$, and `mont_mul(mont_mul(c2, K_tilde) + c1, K_tilde) + c0` IS a uniform degree-2 polynomial in $\tilde{K}$ over $\mathbb{F}_p$ with **zero representation conversions**!). Extract `(r_dest, c_dest, bkt_local, tag128)` by bit shifts/masks in $\le 64$ instructions. Total: **1,152** instructions.

### 3.3 Direct O(1) Indexed Scatter, 2-Hop Lockstep XOR Exchange, and 16-Slot Bucket (`400` insts)

At the end of the baby phase (and analogously the giant phase), all nodes execute one deterministic lockstep 2-hop column-then-row exchange:
1. **Local Hop-1 scatter (`48` insts/step):** Read `cnt = peer_cnt[r_dest]`; if `cnt < C_link`, store the 64-byte wire record (`4 stp`) at `STAGE_TX[r_dest * C_link + cnt]` and write `cnt + 1`.
2. **Hop-1 column XOR schedule (`64` insts/step):** Across phases $\delta = 1, \dots, \text{SIDE}-1$, node $(r_0, c_0)$ exchanges $C_{\text{link}}$ 64-byte wire slots (`2` wire slots per generated step) with column peer $(r_0 \oplus \delta, c_0)$ (`4 ldp + 4 stp = 24` insts/slot $\times 2 = 48$ insts/step) and clears `STAGE_TX` + `peer_cnt` via `DC ZVA` (`16` insts/step).
3. **Relay Hop-2 scatter (`64` insts/step):** Inspect `2` received Hop-1 slots/step; if `valid_flag == 1` and `peer_cnt[c_dest] < C_link`, copy 64 B into Hop-2 `STAGE_TX[c_dest * C_link + cnt]`.
4. **Hop-2 row XOR schedule (`64` insts/step):** Exchange $C_{\text{link}}$ 64-byte wire slots with row peer $(r_0, c_0 \oplus \delta)$ and `DC ZVA`-clear buffers (`64` insts/step).
5. **Home 16-slot bucket operation (`160` insts/step):** Compute local bucket address `HH_TABLE + (bkt_local << 9)` (512 B = 16 $\times$ 32 B). During the baby phase, scan the 16 slots' `valid_1b` bit (`16 x 8 = 128` insts) and write `(tag128, 1 | j0)` into the first empty slot (`32` insts). During the giant phase, compare `tag128` (`2 ldp + 2 eor + orr + cbz = 8` insts/slot $\times 16 = 128$ insts) and, on a 244-bit match with `cand_cnt < 64`, append `(j0, j1)` to `CAND_BUF` (`32` insts).

Total per-step Phase 1 cost: `13,570.9375 + 1,952 + 400 = 15,922.9375` scalar AArch64 instructions (`7.96146875` $G_1$ reference units).

---

## 4. Preprocessing, Verification, and Dyadic Lift Bounds

- **Input Validation & Coins (`w_setup = 2^32` insts):** Node $(0,0)$ reads only the $k(n) + 1 \le 32$ dyadic points $A_{2^0}, A_{2^1}, \dots, A_{2^{k(n)}}$ from input $A_1, \dots, A_n$, checks canonical hex encoding, checks $y^2 \equiv x^3 + 4 \pmod p$, and checks subgroup membership $[r]A_{2^t} = \mathcal{O}$ ($\le 32 \times 510$ projective $G_1$ ops $< 2^{25}$ insts). Node $(0,0)$ draws 384-bit words via `MRS Xd, RNDR` (up to `T_REJ = 64` draws per scalar) to sample $(c_2, c_1, c_0) \in \mathbb{F}_p^3$ and broadcasts them along the 2D mesh tree. All fit well below $2^{32}$ instructions on Node $(0,0)$ (and tree broadcast is absorbed into `w_comb_build`).
- **Comb Construction & Broadcast (`w_comb_build`):** A helper subgrid of $2^{40}$ nodes builds the $10 \times 2^{51}$ affine Montgomery entries via batched doubling/addition ($< 2^{70}$ insts total, bounded by $2^{72}$) and broadcasts all $2.50\text{ EiB}$ down the 2D mesh binary tree (`32` scalar receive/store insts per 128 B entry per node $= N_{\text{nodes}} \cdot 10 \cdot 2^{51} \cdot 32$ insts).
- **Memory Zeroing (`w_zero_mem`):** Every node zeroes `HH_TABLE`, `STAGE_TX_RX`, and `PEER_CNT` using 256-byte `DC ZVA` (`4` scalar insts per 256 B cache line).
- **Candidate Gather & Phase 2 Lift (`w_gather_and_phase2`):** A 2D binary-tree reduction gathers at most `CAND_CAP = 64` candidate `(j0, j1)` pairs to Node $(0,0)$ ($\le 64 \times 4{,}096$ insts/node). Node $(0,0)$ tests each candidate by full scalar multiplication on $P_0$ and $A_d$ across all 6 endomorphisms ($< 2^{28}$ insts), executes the $k(n)$-step dyadic Pohlig–Hellman lift ($< 2^{26}$ insts), checks $[s]P_0 = T$, and formats the 64-hex output (`<= 2^40` insts reserve).
