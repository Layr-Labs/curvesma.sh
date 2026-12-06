# Machine Model and Analytical Scalar AArch64 Instruction Bounds (`voronoi-glv6-v1`)

This document derives conservative **analytical scalar AArch64 instruction-equivalent upper bounds** under `classical-group-work-v2.json` and `tracks/docs/COST_MODEL.md` (`word_bits = 64`, `C = 2,000` scalar AArch64 instruction equivalents per BLS12-381 $G_1$ reference unit). Every field multiplication, squaring, addition, inversion, segment initialization, branchless exceptional-slope guard, `DC ZVA` cache-line zeroing instruction, and 2-hop lockstep packet transfer is counted explicitly on 64-bit general-purpose registers (`x0..x30`) without SIMD/NEON or uncharged 128-bit primitives.

---

## 1. Flat 64-Bit 2D Mesh Architecture and Per-Node Memory Map

The cluster is a 2D mesh of $N_{\text{nodes}} = 2^{72}$ identical 64-bit ARMv8.7-A scalar processors (`SIDE = 2^36 x 2^36`, `+rng`, 256-byte `DC ZVA` zeroing). Each node $(r_{\text{id}}, c_{\text{id}}) \in \{0, \dots, 2^{36}-1\}^2$ has private flat 64-bit byte-addressed RAM strictly below $2^{64}$ bytes:

| Region | Dimensions | Exact Bytes / Node | Purpose |
| --- | --- | ---: | --- |
| `HH_TABLE` | $2^{54}$ buckets $\times$ 16 slots $\times$ 32 B | `9,223,372,036,854,775,808` ($8.000\text{ EiB}$) | Home 16-slot baby-step hash table (`(tag128, valid_1b \| da_63b \| db_63b)`) |
| `STAGE_TX_RX` | $2 \times 2^{36}$ peers $\times C_{\text{link,max}} \times$ 64 B | `3,389,031,796,262,076,416` ($2.939\text{ EiB}$) | Double-buffered lockstep Hop-1 / Hop-2 fixed-cap wire packet arrays |
| `PEER_CNT` | $2 \times 2^{36} \times$ 8 B | `1,099,511,627,776` ($1.000\text{ TiB}$) | 64-bit per-peer packet slot counters |
| `CAND_BUF` | $64 \times$ 64 B | `4,096` ($4\text{ KiB}$) | Local `(da_64b, db_64b, qa_i64, qb_i64)` match buffer |
| `SCRATCH_CODE` | Fixed 256 MiB | `268,435,456` ($256\text{ MiB}$) | Code, constants, `B_BATCH = 2,048` affine batch arrays, stacks |
| **Total / Node** | | **`12,612,404,933,098,176,512` ($\approx 2^{63.451}\text{ B}$)** | **Strictly $< 2^{64}\text{ B}$ on every node** |

Summed over $N_{\text{nodes}} = 2^{72}$ nodes, peak cluster storage is `59,560,261,208,588,505,642,847,738,679,534,113,587,200` bytes ($\le 2^{135.451404}\text{ B}$). Every local pointer is a single 64-bit register `base + (idx << shift)` formed in $\le 2$ scalar AArch64 instructions.

**Bit-Width Verification for 32-Byte Home Slots and 64-Byte Wire Packets:**
- With $m = 2^{64} - 2$, every baby remainder $(\Delta a, \Delta b) \in \mathcal{B}_+$ satisfies $1 \le \Delta a \le \lfloor m/2 \rfloor = 2^{63} - 1$ (63 bits) and $0 \le \Delta b \le \lfloor (m-1)/2 \rfloor = 2^{63} - 1$ (63 bits). Packing `(valid_1b << 126) | (da << 63) | db` fits in **127 bits** (`2` 64-bit words), alongside `tag128` (`2` 64-bit words) = **32 bytes/slot**.
- Every giant quotient $(q_a, q_b) \in \mathcal{Q}$ satisfies $|q_a|, |q_b| \le \lfloor \sqrt{4 R_Q / 3} \rfloor < 2^{63}$, fitting in two signed 64-bit integers (`qa_i64, qb_i64` = 128 bits) inside the 64-byte wire packet `(c_dest_36b | bkt_local_54b | valid_1b, tag128, idx_128b)`.

---

## 2. Carry-Safe 6-Limb $\mathbb{F}_p$ Kernels and Complete Projective Initialization

### 2.1 Overflow-Free 6-Limb CIOS Arithmetic Modulo $p$

As proven in detail for $p < 2^{381}$ ($R_p = 2^{384}$, $n_0 = -p^{-1} \bmod 2^{64}$, $2p < 2^{382} < R_p$):
- **Schoolbook + REDC Bound:** For canonical operands $A, B \in [0, p)$ and running 6-word accumulator $T < 2p$, $T' = T + a_i B < (2^{64} + 1)p < 2^{446} < 2^{448}$ fits in 7 words `(t0..t6)`, and $T_{\text{next}} = (T' + q p) / 2^{64} < 2p < 2^{382} < 2^{384}$ fits strictly in **6 words** `(t0..t5)` (`t6 == 0` after every pass $i = 0..5$).
- **Register-Resident Scalar Counts:**
  - `FP_MUL_INSTS = 480` (exact unrolled AArch64 count: `9` prologue + $6 \times 35$ schoolbook + $6 \times 36$ REDC + `21` canonical conditional subtraction/store = `456 <= 480` insts).
  - `FP_SQR_INSTS = 384` (15 off-diagonal `mul`/`umulh` cells + 12-word double + 6 diagonal squares + REDC/canonicalize = `375 <= 384` insts).
  - `FP_ADD_INSTS = 64` (6-limb `adds`/`adcs` or `subs`/`sbcs` + conditional `p` correction + `csel` + loads/stores $\le 30 \le 64$ insts).
  - `FP_INV_INSTS = 345,568` ($a^{p-2} \bmod p$: $381 \times 384 + 381 \times 480 + 16{,}384$ insts).

### 2.2 Complete Projective $G_1$ Addition/Doubling for Segment Starts (`G1_PROJ_ADD_INSTS = 10,240`)

Each horizontal sub-segment of length $W_{\text{seg}} = 2^{19} = 524{,}288$ steps initializes its starting point $[a_0 + b_0 u^2 \bmod r] P_0$ (baby) or $T - [m(q_{a,0} + q_{b,0} u^2) \bmod r] P_0$ (giant) via binary double-and-add over a 255-bit scalar ($\le 255$ doublings + $\le 255$ additions $= 510$ projective $G_1$ operations, followed by batch-inverted conversion to affine Montgomery coordinates absorbed into the first batch). Using standard homogeneous projective formulas (`12M..16M + <= 32A + 512` branch/copy instructions $\le 16 \times 480 + 32 \times 64 + 512 = \mathbf{10{,}240}$ insts/op), each segment initialization costs at most $510 \times 10{,}240 = 5{,}222{,}400$ instructions, or **$\frac{5{,}222{,}400}{524{,}288} = 9.9609375$ instructions/step**.

---

## 3. Guarded Batched Affine Stepping, Canonicalization, Hashing, and Routing

### 3.1 Guarded Batched Affine $G_1$ Step (`STEP_ARITH_EXACT = 3,442.6953125` insts)

Each node processes `B_BATCH = 2,048` independent horizontal sub-segments in parallel, advancing every baby lane by $+P_0$ and every giant lane by $S := -[m]P_0$:
1. **Branchless `dx == 0` / Infinity Guard (`96` insts/lane):** Check `valid == 0 || pt_inf == 1 || x_cur == x_step`. If true, substitute `dx_safe = R_p mod p` (`1` in Montgomery form) into the Montgomery batch-inversion prefix product so all normal lanes invert cleanly, and set `exc_flag = (valid == 1) & (pt_inf == 1 || x_cur == x_step)`.
2. **Batched Incomplete Affine Addition (`5M + 1S + 6A`):** `dx = x_step - x_cur` (`1A`), prefix product (`1M`), inverse unpeel (`2M`), `dy = y_step - y_cur` (`1A`), $\lambda = \text{dy} \cdot \text{dx}^{-1}$ (`1M`), $\lambda^2$ (`1S`), `x_next = lam^2 - x_cur - x_step` (`2A`), `y_next = lam*(x_cur - x_next) - y_cur` (`1M + 2A`), plus amortized `FP_INV_INSTS / 2,048 = 168.734375` insts/lane.
3. **Exceptional Lane Fallback ($\le 3$ Giant Occurrences Globally):**
   - On $\mathcal{B}_+$, $0 < Q_2(\Delta a, \Delta b) \le m^2 / 3 \ll r / 4$, so $\Delta a + \Delta b u^2 \not\equiv 0, -1 \pmod r$ at step input ($1 \le \Delta a + \Delta b u^2 \not\equiv r - 1$), and $x_{\text{cur}} = x_{P_0}$ occurs only at $(\Delta a, \Delta b) = (1, 0)$ where `[1]P_0 + P_0 = [2]P_0`! Wait—at $(\Delta a, \Delta b) = (1, 0)$ (row $\Delta b = 0$, very first baby point!), $B_{1,0} = P_0$, so advancing from $(1, 0)$ to $(2, 0)$ adds $P_0 + P_0 = [2]P_0$ (**1 single lane in the entire baby set**)! Even simpler: `(1, 0)` is emitted **before** advancing, and the one doubling $P_0 + P_0 = [2]P_0$ on node $(0, 0)$ is handled by the exact same `exc_flag` fallback (`<= 524,288` insts once)!
   - On $\mathcal{Q}$, $G_{q_a, q_b} \in \{\mathcal{O}, \pm [m]P_0\}$ occurs only when $m(q_a + q_b u^2) \equiv x, x - m,$ or $x + m \pmod r$. Because $(q_a, q_b) \mapsto m(q_a + q_b u^2) \bmod r$ is injective on $\mathcal{Q}$ ($4 R_Q < r$), at most **3** giant steps across the **entire $2^{72}$-node cluster** ever set `exc_flag == 1` (and if $G_{q_a, q_b} = \mathcal{O}$, the node records `(0, 0, qa, qb)` directly into `CAND_BUF`). Charging `3 * 524,288` instructions (including the single `(1,0)->(2,0)` baby doubling inside the $2^{32}$-inst setup reserve) covers all exceptional point additions globally.

### 3.2 1-Mul Canonicalizer, 3-Wise Vandermonde Hash, and 2-Hop Lockstep Routing (`2,352` insts)

- **1-Mul Montgomery 6-Orbit Canonicalizer (`800` insts):** Compute $\tilde{x}_1 = \text{mont\_mul}(\tilde{\omega}_1, \tilde{x})$ (`480` insts), $\tilde{x}_2 = (2p - \tilde{x} - \tilde{x}_1) \bmod p$ (`128` insts), and branchless 3-way 6-limb minimum $\tilde{K} = \min(\tilde{x}, \tilde{x}_1, \tilde{x}_2) \in [0, p)$ (`192` insts).
- **3-Wise Vandermonde Hash (`1,152` insts):** Evaluate $y = ((c_2 \tilde{K} + c_1)\tilde{K} + c_0) \bmod p$ (`2M + 2A = 1,088` insts) and extract `r_dest = y[35:0]`, `c_dest = y[71:36]`, `bkt_local = y[125:72]`, `tag128 = y[253:126]` (`64` insts). (Note $254 < 380$, so every `(global_bkt, tag128)` tuple corresponds to at most $\lceil p / 2^{254} \rceil$ field elements.)
- **Direct O(1) Scatter + 2-Hop Column/Row Lockstep XOR Exchange + 16-Slot Bucket (`400` insts):** Identical to `cheon-glv6-v1`: O(1) local indexed scatter into `STAGE_TX[r_dest][cnt++]` (`48` insts), Hop-1 column XOR wire exchange + `DC ZVA` clear (`64` insts), relay O(1) scatter into Hop-2 `STAGE_TX[c_dest][cnt++]` (`64` insts), Hop-2 row XOR wire exchange + `DC ZVA` clear (`64` insts), and 16-slot 512 B home-bucket insert or 128-bit tag scan (`160` insts).

Total per-step cost: `3,442.6953125 + 1,952 + 400 = 5,794.6953125` scalar AArch64 instructions (`2.89734765625` $G_1$ reference units).
