# Machine Model and Analytical Scalar AArch64 Instruction Bounds (`voronoi-z12-gt-v1`, FAPI-1)

This document derives conservative **analytical scalar AArch64 instruction-equivalent upper bounds** under `classical-group-work-v2.json` and `tracks/docs/COST_MODEL.md` (`word_bits = 64`, `C = 20,000` scalar AArch64 instruction equivalents per dense BLS12-381 $\mathbb{F}_{p^{12}}$ multiplication reference unit). Following `COST_MODEL.md` (`W = H + R / C`), each dense $\mathbb{F}_{p^{12}}$ multiplication in `blst` tower representation is charged as $H = 1$ reference unit, and all remaining computation—linear basis conversion, 32-mul 12-way Frobenius canonicalization, $\alpha$-compressed 3-wise Vandermonde hashing, 2-hop lockstep routing, 16-slot bucket operations, `DC ZVA` zeroing, pinned `py_ecc` pairing setup/verification, and $G_2$ output scalar multiplication—is charged explicitly in scalar AArch64 instructions divided by `C = 20,000` without double-counting. A standalone 3-level Karatsuba pure-instruction sensitivity (`39,104` insts per $\mathbb{F}_{p^{12}}$ product, without $H = 1$) is also derived below.

---

## 1. Flat 64-Bit 2D Mesh Architecture and Per-Node Memory Map

The cluster is a 2D mesh of $N_{\text{nodes}} = 2^{72}$ identical 64-bit ARMv8.7-A scalar processors (`SIDE = 2^36 x 2^36`, also indexed as $S_3 \times S_3 \times S_3$ with $S_3 = 2^{24}$ since $(2^{24})^3 = 2^{72}$). Each node has private flat 64-bit byte-addressed RAM strictly below $2^{64}$ bytes:

| Region | Dimensions | Exact Bytes / Node | Purpose |
| --- | --- | ---: | --- |
| `HH_TABLE` | $2^{54}$ buckets $\times$ 16 slots $\times$ 32 B | `9,223,372,036,854,775,808` ($8.000\text{ EiB}$) | Home 16-slot baby-step hash table (`(tag128, valid_1b \| baby_idx_126b)`) |
| `STAGE_TX_RX` | $2 \times 2^{36}$ peers $\times C_{\text{link,max}} \times$ 64 B | `2,383,596,650,965,598,208` ($2.067\text{ EiB}$) | Double-buffered lockstep Hop-1 / Hop-2 fixed-cap wire packet arrays |
| `PEER_CNT` | $2 \times 2^{36} \times$ 8 B | `1,099,511,627,776` ($1.000\text{ TiB}$) | 64-bit per-peer packet slot counters |
| `CAND_BUF` | $64 \times$ 64 B | `4,096` ($4\text{ KiB}$) | Local `(baby_idx_128b, q0_i32, q1_i32, q2_i32, q3_i32)` match buffer |
| `SCRATCH_CODE` | Fixed 256 MiB | `268,435,456` ($256\text{ MiB}$) | Code, constants, Frobenius tables, $\mathbb{F}_{p^{12}}$ / $G_2$ scratch, stacks |
| **Total / Node** | | **`11,606,969,788,152,614,912` ($\approx 2^{63.333}\text{ B}$)** | **Strictly $< 2^{64}\text{ B}$ on every node** |

Summed over $N_{\text{nodes}} = 2^{72}$ nodes, peak cluster storage is `54,812,681,829,344,771,860,305,791,488,833,283,194,880` bytes ($\le 2^{135.332705}\text{ B}$).

**Bit-Width Verification:**
- At $m = 4{,}790{,}000{,}000$, $|\mathcal{B}_{12,+}| = 3|\mathcal{B}_+|^2 + |\mathcal{B}_+| \approx 2^{125.045} < 2^{126}$, so `valid_1b | baby_idx_126b` fits in **127 bits** (`2` 64-bit words) alongside `tag128` (`2` 64-bit words) = **32 bytes/slot**.
- On $\mathcal{Q}_4 = \{Q_4(q) \le R_Q\}$, $|q_i| \le B_Q = \lfloor \sqrt{4 R_Q / 3} \rfloor = 1{,}855{,}249{,}935 < 2^{31} - 1$, so `(q0, q1, q2, q3)` packs losslessly as four signed 32-bit integers (`128` bits total) in the 64-byte wire packet and `CAND_BUF`.

---

## 2. Base-Field $\mathbb{F}_p$ Kernels and Tower / Flat $\mathbb{F}_{p^{12}}$ Conversion

### 2.1 Overflow-Free 6-Limb CIOS Arithmetic Modulo $p$

With $p < 2^{381}$, $R_p = 2^{384}$, $n_0 = -p^{-1} \bmod 2^{64}$, and $2p < 2^{382} < R_p$:
- Every 6-limb CIOS pass keeps $T' = T + a_i B < (2^{64} + 1)p < 2^{446} < 2^{448}$ in 7 words and reduces $T_{\text{next}} = (T' + q p)/2^{64} < 2p < 2^{384}$ into **6 words** (`t6 == 0` identically after every pass).
- Unrolled scalar AArch64 upper bounds: **`FP_MUL_INSTS = 480`** (exact count `456`), **`FP_SQR_INSTS = 384`** (exact count `375`), **`FP_ADD_INSTS = 64`** (exact count $\le 30$).

### 2.2 Exact Isomorphism Between `blst` Tower and Protected Flat Basis (`384` insts)

The protected flat polynomial ring is $\mathbb{F}_{p^{12}} = \mathbb{F}_p[w]/(w^{12} - 2w^6 + 2)$ with $u = w^6 - 1$ ($u^2 = -1$). Setting $v = w^2$ gives $v^3 = w^6 = u + 1$ and $w^2 = v$, which is identically `blst`'s tower $\mathbb{F}_{p^2} = \mathbb{F}_p[u]/(u^2+1)$, $\mathbb{F}_{p^6} = \mathbb{F}_{p^2}[v]/(v^3 - (u+1))$, $\mathbb{F}_{p^{12}} = \mathbb{F}_{p^6}[w]/(w^2 - v)$. Since $(a_t + b_t u) w^t = (a_t - b_t) w^t + b_t w^{t+6}$ for $t \in \{0, \dots, 5\}$, converting a `blst` tower state `(a_t, b_t)_{t=0..5}` (in canonical Montgomery limbs) into the flat 12-tuple $\tilde{c}_0, \dots, \tilde{c}_{11}$ requires **only 6 modular subtractions** $\tilde{c}_t = (\tilde{a}_t - \tilde{b}_t) \bmod p$ and $\tilde{c}_{t+6} = \tilde{b}_t$: $6 \times 64 = \mathbf{384}$ scalar instructions.

*(Standalone 3-Level Karatsuba Sensitivity: Without $H = 1$, multiplying in $\mathbb{F}_{p^{12}}/\mathbb{F}_{p^6}/\mathbb{F}_{p^2}/\mathbb{F}_p$ uses $3 \times 6 \times 3 = 54$ `fp_mul` + $\le 180$ `fp_add/sub` + `1,664` copy/control $= 54(480) + 180(64) + 1{,}664 = \mathbf{39{,}104}$ scalar instructions $= 1.9552$ units.)*

---

## 3. 32-Mul 12-Way Frobenius Canonicalizer and $\alpha$-Linear Vandermonde Hash

### 3.1 Exact 32-`fp_mul` 12-Element Frobenius Orbit Canonicalizer (`21,504` insts)

Let $\pi(z) = z^p$ in $\mathbb{F}_{p^{12}}$. On the flat basis $\{1, w, \dots, w^{11}\}$:
1. **Single $\pi^1$ evaluation (`16 fp_mul`):** In $\mathbb{F}_p[w]/(w^{12} - 2w^6 + 2)$, $1^p = 1$ and $(w^6)^p = 2 - w^6$ use zero multiplications; $(w^3)^p \in \mathbb{F}_p w^9$, $(w^9)^p \in \mathbb{F}_p w^3$, $(w^4)^p \in \mathbb{F}_p w^4$, $(w^8)^p \in \mathbb{F}_p w^8$ use 1 multiplication each (4 total); $(w^2)^p, (w^{10})^p$ have 2 nonzeros each, Wait—`(w^2)^p` has `[2, 8]` and `(w^{10})^p` has `[4, 10]` (4 total); and `(w^1)^p, (w^7)^p, (w^5)^p, (w^{11})^p` have 2 nonzeros each (8 total). Thus $\tilde{z} = \pi(z)$ has **exactly 16 non-trivial $\mathbb{F}_p$ multiplications** and $\le 16$ modular additions/subtractions.
2. **All 6 even powers $\{X, \pi^2(X), \pi^4(X), \pi^6(X), \pi^8(X), \pi^{10}(X)\}$ (`8 fp_mul` per seed $X \in \{z, \tilde{z}\}$):** Because $p \equiv 7 \pmod{12} \implies p^2 \equiv 1 \pmod{12}$ and $(w^{12})^{p^2} = w^{12}$, $\pi^2$ acts **diagonally** on flat coordinates via $w^{m p^2} = \zeta_{6,p}^m w^m$, where $\zeta_{6,p} \in \mathbb{F}_p$ is a primitive 6th root of unity and $\omega_a := (\zeta_{6,p} - 1) \bmod p = \zeta_{6,p}^2$ is a primitive cube root of unity.
   - Indices $m \in \{0, 6\}$ have $\zeta_{6,p}^m = 1$ (unchanged); indices $m \in \{3, 9\}$ have $\zeta_{6,p}^m = -1$ (sign flip only).
   - For each of the **8** indices $m \in \{1, 2, 4, 5, 7, 8, 10, 11\}$, computing $v_1 = \text{mont\_mul}(\tilde{\omega}_a, \tilde{X}_m)$ (**1 `fp_mul`**) and $v_2 = (2p - \tilde{X}_m - v_1) \bmod p$ (`2 fp_add`), together with negations $p - \tilde{X}_m, p - v_1, p - v_2$, yields all 6 powers $\{\zeta_{6,p}^{k m} \tilde{X}_m : k = 0..5\}$!
3. **Lexicographic Minimum (`2,048` insts):** Running step 2 on $z$ (`8 fp_mul`) and on $\tilde{z} = \pi(z)$ (`8 fp_mul`) produces all 12 canonical Montgomery 12-tuples $\{\widetilde{\pi^k(z)}\}_{k=0}^{11}$ using $16 + 8 + 8 = \mathbf{32}$ `fp_mul` and $\le 64$ `fp_add/neg`, and 11 branchless 72-word comparisons select $\tilde{K}(z) = \min_{\text{lex}}\{\widetilde{\pi^k(z)}\}_{k=0}^{11}$ in $\le 2{,}048$ instructions:
   $$32 \times 480 + 64 \times 64 + 2{,}048 = \mathbf{21{,}504} \text{ scalar AArch64 instructions}.$$

### 3.2 $\alpha$-Linear Compression, Vandermonde Hash, and 2-Hop Routing (`7,536` insts)

- **$\alpha$-Linear Compression + Degree-2 Vandermonde Hash (`7,136` insts):** Using fresh public-coin $(\alpha_1, \dots, \alpha_{11}, c_2, c_1, c_0) \in \mathbb{F}_p^{14}$, evaluate $y(\tilde{K}) = (\tilde{K}_0 + \sum_{t=1}^{11} \alpha_t \tilde{K}_t) \bmod p$ (`11M + 11A = 5,984` insts), then $h_3(y) = ((c_2 y + c_1) y + c_0) \bmod p$ plus 254-bit `(r_dest, c_dest, bkt_local, tag128)` extraction (`2M + 2A + 64 = 1,152` insts).
- **Direct O(1) Scatter + 2-Hop Lockstep XOR Exchange + 16-Slot Bucket (`400` insts):** Identical 2-hop column/row packet exchange and 512 B home-bucket insert/probe (`400` insts).

Total non-reference per-step work: `384 + 21,504 + 7,136 + 400 = 29,424` scalar instructions $= 1.4712$ units, giving **`2.4712` $\mathbb{F}_{p^{12}}$ units/step** (`H = 1` + `1.4712`).

---

## 4. Setup, Pinned `py_ecc` Pairing, $G_2$ Recovery, and Interval Initialization

- **Interval Initializations:** Each baby horizontal interval (`<= |B_+| * (3*m + 4) + N_NODES`) and each giant $q_0$-interval (`<= N_NODES * K_3^3`) computes its starting $G_T$ element by binary powering over a 255-bit exponent: at most **510 reference `blst_fp12_mul` operations** plus `131,072` scalar control/index instructions (including integer `isqrt` inversion of the closed-form baby index bijection $u \mapsto (i_1, i_2)$).
- **Startup & Output Verification (`r_setup_insts`, `r_verify_insts`):**
  - At startup, Node $(0,0)$ validates canonical non-identity $P \in G_1 \setminus \{\mathcal{O}\}$ ($y^2 \equiv x^3 + 4 \pmod p$, $[r]P = \mathcal{O}$) and $z \in G_T$ ($z \ne 0$, $z^r = 1$), handles $z = 1 \implies Q = \text{null}$ directly, computes $g = e(P, Q_0) = \texttt{pairing}(Q_0, P)$ via the exact pinned `py_ecc` v8.0.0 Miller schedule and final exponentiation (`pairing-kernels.md`: $< 85{,}000$ $\mathbb{F}_{p^{12}}$ ops $< 2^{33}$ scalar instructions), precomputes step multipliers, samples 14 scalars in $\mathbb{F}_p$ (`T_REJ = 128`), and broadcasts them across the $2^{72}$-node tree (`<= 2^40 + N_NODES * 4,096` insts).
  - At output, after gathering $\le 64$ candidates (`N_NODES * 64 * 4,096` insts), Node $(0,0)$ tests up to 64 candidates across $k \in \{0..11\}$ (`<= 768` $G_T$ exponentiations $< 2^{35}$ insts), computes $Q = [a]Q_0 \in G_2$ over $\mathbb{F}_{p^2}$ ($\le 510$ projective $\mathbb{F}_{p^2}$ curve ops $< 2^{26}$ insts), verifies $[r]Q = \mathcal{O}$ and full 12-coefficient equality $e(P, Q) = z$ (`< 2^34` insts), all comfortably within the `2^40` scalar instruction verification budget.
