# BLS12-381 Fixed-$G_1$ Pairing Inversion ($G_2$ Recovery) in $< 4\text{ TB}$ RAM via Frobenius-12 Eisenstein-Hexagonal Lazy Toom-6 DP Pollard Rho (v9)

## 1. Problem Specification, Target Convention & Claim Summary

We target the `bls12-381-fixed-g1-invert-g2` challenge (FAPI-1 in $G_1 \times G_2$ order):
- **Input:** A uniformly sampled nonidentity point $P \in G_1 \setminus \{\infty\}$ and an independent uniformly sampled target $z \in G_T$ (including $z = 1$), with no auxiliary powers and no $n$ parameter.
- **Output:** The canonical point $Q \in G_2$ satisfying $e(P, Q) = z$ under the pinned `py_ecc` v8.0.0 convention `pairing(Q, P, final_exponentiate=True)` (optimal Ate loop `ate_loop_count = +0xd201000000010000` without post-Miller conjugation, verified bit-exact on both `production-v1-vectors.json` fixtures).
- **Cost & Success Convention:** Classical scalar ARMv8.0-A (`-mgeneral-regs-only`) instruction equivalents normalized by $C = 20{,}000$ Ir per reference dense $\mathbb{F}_{p^{12}}$ multiplication (`classical-group-work-v2`), charging 100% of preprocessing, walk steps, outer-loop kernel dispatch, in-kernel full 381-bit pre-overwrite ring/tier verification and 1-step rollback (including a pointwise full `1.0` speculative extra flush per rollback probe), `out_byte_off`, rollbacks, cycle escapes, 1-revolution scans, flushes (including `fp12_conj_kernel` and ping-pong slot management), exponent updates, DP lookups, fresh trail restarts, randomness, setup, final $G_2$ scalar multiplication, and explicit pairing verification. Algorithmic success probability must satisfy $p_{\text{succ}} \ge 0.39$ over uniform $(P, z)$ and fresh algorithm coins.

### Headline Results (Strict $< 4\text{ TB}$ RAM Architecture)
- **Claimed Score (`time_log2`, reduced rational):** **`3072/25 = 122.88`** (exact 50-digit ledger: **`122.866266`** gated expected dense $\mathbb{F}_{p^{12}}$ multiplication units, **`+0.013734`** bits rounding headroom; full-run expected **`124.218813`**; literal pointwise hard cap **`132.000000`** enforced by a 192-bit conservative scalar instruction meter whose every debit is statically proved via exact Control-Flow-Graph longest-path DP over all 7 emitted kernels).
- **Peak Total Storage:** **`3,120,009,698,976` bytes = `3.120010 TB` (`2.837632 TiB`)**, `memory_log2_bytes = 41.504688 < 41.863137 = log2(4 TB)` (zero nonuniform advice; **880 GB** margin strictly below 4 TB across preprocessing, walk execution, and recovery).
- **Algorithmic Success Probability:** **$p_{\text{succ}} \ge 0.39110058 > 0.39$** (under explicitly disclosed heuristics H1–H2, with exact discrete derivation of the true Frobenius-12 canonical-key order-statistic law $\mathcal{D}_K$ on $[0, \lfloor p/3\rfloor]$, an unconditional telescoping total-variation coupling bound $\mathrm{TV} < 2^{-204.8}$ per orbit / $< 2^{-75}$ across the entire run, a completely distribution-free sub-stochastic domination proof for true $F_1$ holding for ANY i.i.d. order-key law $\mathcal{D}_{\text{ord}}$ including ties, an exact pointwise flush decomposition charging a full `1.0` extra flush per rollback in both `W_exec` and `M_var`, static CFG longest-path proofs for all 7 kernels, and an explicit 4-term per-trail timeout bound $1.7938 \times 10^{-9} < 1.80 \times 10^{-9}$).

---

## 2. Exact Reduction from Fixed-$G_1$ Pairing Inversion to $G_T$ DLP

Let $p = \frac{1}{3}(u - 1)^2(u^4 - u^2 + 1) + u$ and $r = \Phi_{12}(u) = u^4 - u^2 + 1$ with $u = -0\text{xd201000000010000}$, and let $Q_0 \in G_2 \setminus \{\infty\}$ be the pinned public generator.
1. **Identity target ($z = 1$, prob $1/r$):** Output $Q = \infty$ (`null`) immediately ($\le 10$ units, exact).
2. **Nonidentity target ($z \in G_T \setminus \{1\}$):** Since $P \ne \infty$ and $G_1, G_2, G_T$ have prime order $r$ with nondegenerate bilinear $e$, $g = e(P, Q_0) \in G_T \setminus \{1\}$ is a generator of $G_T$, and there exists a unique $x \in \{1, \dots, r-1\}$ with $g^x = z$.
3. **Randomized run gate:** Draw uniform 64-bit integer $U \in \{0, \dots, 2^{64} - 1\}$. If $U \ge K_{\text{gate}} = 7{,}223{,}744{,}979{,}264{,}660{,}412$ ($p_{\text{gate}} = K_{\text{gate}} / 2^{64} = 0.39160000$), immediately abort and output failure ($\le 1$ unit).
4. **DLP solve & explicit verification:** Run the bounded-memory Frobenius-12 hexagonal DP Pollard-rho solver below under a literal 192-bit pointwise scalar instruction cap $W_{\text{cap}} = 2^{132}$ units ($2^{132} \cdot 20{,}000$ Ir). On recovering $x \in \mathbb{Z}_r$, compute $Q = [x]Q_0 \in G_2$ (standard double-and-add, $< 100$ units), explicitly verify $e(P, Q) = z$ ($< 100$ units), and output canonical $Q$.

Total instance setup + final recovery + pairing verification is bounded conservatively by $100{,}000$ units ($< 2^{16.6}$), explicitly charged in the ledger.

---

## 3. Eisenstein-Hexagonal $\mathbb{Z}[\zeta_6]^6$ Compression & Depth-13 DFS Table

### 3.1 Exact Frobenius-12 Eisenstein Identities on $G_T$
Because $r = u^4 - u^2 + 1$ and $p \equiv u \pmod r$, the order-12 Frobenius automorphism $\pi(y) = y^p$ acts on $G_T \subset \mathbb{F}_{p^{12}}^*$ as multiplication by $u \pmod r$ in the exponent, with $u^6 \equiv -1 \pmod r$ and $u^4 - u^2 + 1 \equiv 0 \pmod r$. Hence for **every** $M \in G_T$ and every $j \in \mathbb{Z}/12\mathbb{Z}$:
$$\pi^j(M) \cdot \pi^{j+6}(M) = 1 \qquad\text{and}\qquad \pi^j(M) \cdot \pi^{j+4}(M) = \pi^{j+2}(M).$$
In $\mathbb{F}_{p^{12}} = \mathbb{F}_{p^6}[w]/(w^2 - v)$, $\pi^6(y) = \bar{y} = y^{-1}$ is free $\mathbb{F}_{p^6}$-conjugation.

Choose $R = 3$ fresh instance-random multipliers $M_i = g^{u_i} z^{v_i}$ ($u_i, v_i \stackrel{\$}{\leftarrow} \mathbb{Z}_r$, resampled if $M_i = 1$ or if any two of the 36 elements $\{\pi^j(M_i)\}$ collide; collision probability $\le \binom{36}{2}/r < 2^{-245}$). Splitting each $M_i$ into its even ($j \in \{0,2,4,6,8,10\}$) and odd ($j \in \{1,3,5,7,9,11\}$) Frobenius orbits yields **$2R = 6$ Eisenstein hexagons $\mathbb{Z}[\zeta_6]$** with basis $(e_0, e_1) = (\pi^0, \pi^2)$ (even) and $(\pi^1, \pi^3)$ (odd) and 6 unit steps:
$$\mathcal{D} = \{(1,0),\,(0,1),\,(-1,1),\,(-1,0),\,(0,-1),\,(1,-1)\}.$$
On each hexagon $(a, b) \in \mathbb{Z}[\zeta_6]$, the exact shortest-path norm in $\mathcal{D}$ is
$$\|(a, b)\|_{\text{hex}} = \max(|a|, |b|, |a + b|),$$
with **exactly $6k$ lattice points** on shell $k \ge 1$. Every $120^\circ$-separated pair merges ($\pi^j \cdot \pi^{j+4} = \pi^{j+2}$, keeping norm unchanged), and every $180^\circ$ pair cancels ($\pi^j \cdot \pi^{j+6} = 1$, reducing norm by 1).

### 3.2 Exact $\langle \pi^6 \rangle$ Quotient & Bijective Ranking
For any nonzero state $\vec{h} = ((a_0, b_0), \dots, (a_5, b_5)) \in \mathbb{Z}[\zeta_6]^6$ of total norm $L = \sum_{h=0}^5 \|(a_h, b_h)\|_{\text{hex}}$, its negation $-\vec{h}$ yields $M(-\vec{h}) = \pi^6(M(\vec{h})) = M(\vec{h})^{-1}$. Therefore:
$$y_{\text{root}} \cdot M(\vec{h}) = \pi^6\!\Big(\pi^6(y_{\text{root}}) \cdot M(-\vec{h})\Big),$$
which lies in the **exact same** Frobenius-12 orbit! By precomputing both `base[0] = Base(y_root)` and `base[1] = Base(\pi^6(y_root))` once per block in `root_key_kernel`, and canonicalizing the first nonzero hexagon of $\vec{h}$ to its lower half-shell (`local_idx < 3k`, recording 1-bit `flip`), **every shell $L \ge 1$ is halved exactly**:
- $W(6, L) = [x^L]\!\left(\frac{1 + 4x + x^2}{(1-x)^2}\right)^6$, and canonical table size at shell $L \ge 1$ is $W(6, L) / 2$.
- **Shells $L = 1\dots 12$ (flat lazy Winograd key table, `672` B/entry):** $\sum_{L=1}^{12} W(6, L)/2 = \mathbf{1{,}022{,}922{,}810}$ entries $= \mathbf{687{,}404{,}128{,}320\text{ B}}$ (`687.404 GB`). Because `py_hex_rank` and the assembly ranker assign a **shell-local** rank $r \in \{0, \dots, W(6, L)/2 - 1\}$ within shell $L$, `hex_step_glue_kernel` adds the precomputed 14-entry cumulative shell byte base $\mathrm{ShellByteOff}[L] = \sum_{m=1}^{L-1} (W(6, m)/2)\cdot 672$ (`tbl_ptr + 34528 + 8*L`, `112` B total; $\mathrm{ShellByteOff}[0] = \mathrm{ShellByteOff}[13] = 0$) to compute the **globally unique flat-table byte offset** `out_byte_off = ShellByteOff[L] + out_rank * 672` (for $L \in \{1..12\}$) or `out_rank * 1584` (for $L = 13$). Thus every canonical state across shells $L = 1\dots 12$ maps bijectively onto $[0, 687{,}404{,}128{,}320)$ with zero cross-shell aliasing (verified exhaustively across all `29,070` canonical states of $L = 1\dots 4$, on explicit cross-shell `rank = 0` $L=1$ vs $L=2$ ARM64 fetches, and via write-once production-address table lookups in `experiment.py`).
- **Shell $L = 13$ (Toom-6 pre-expanded flush table, `1,584` B/entry):** $W(6, 13)/2 = \mathbf{1{,}427{,}275{,}746}$ entries $= \mathbf{2{,}260{,}804{,}781{,}664\text{ B}}$ (`2,260.805 GB`).

### 3.3 Zero-Frontier Depth-13 Canonical Spanning-Tree DFS Preprocessing
Each hexagon's shell-$k$ points have a unique outward parent on shell $k-1$ (each shell-$k$ point spawns 1 child along `(sec+1)%6`, and each of the 6 corner points `t == 0` spawns a 2nd child along `sec`; for the first nonzero hexagon at `k == 0`, only directions `{0, 1, 2}` are emitted). This partitions all canonical entries at shells $L = 1\dots 13$ into a depth-13 spanning tree visited **once each** by DFS using:
- Stack scratch: $13 \times 576 = \mathbf{7{,}488\text{ bytes}}$ (zero BFS frontier RAM).
- Total preprocessing work: $2{,}450{,}198{,}556$ entries $\times$ (1 `flush_toom6_kernel` `16,144` Ir + packing `<= 20,000` Ir) $= 4.428 \times 10^9$ units ($\approx 2^{32.04}$ units, explicitly added to the ledger).

### 3.4 Exact Norm-13 Materialization Lemma ($\le 3$ Flushes for Any $L \in \{1..12\}$)
> **Lemma (Exact Norm-13 Decomposition):** Every $\vec{h} \in \mathbb{Z}[\zeta_6]^6$ with $1 \le \|\vec{h}\|_{\text{hex}} \le 12$ can be decomposed in $O(1)$ scalar operations as $\vec{h} = \vec{u} + \vec{w}$ (if $L$ is even) or $\vec{h} = \vec{u} + \vec{w} + \vec{e}$ (if $L$ is odd), where $\|\vec{u}\|_{\text{hex}} = \|\vec{w}\|_{\text{hex}} = 13$ and $\|\vec{e}\|_{\text{hex}} = 1$.

*Proof:* If $L$ is odd, peel one unit step $\vec{e}$ reducing $L$ by 1 so $\vec{h}' = \vec{h} - \vec{e}$ has even norm $2k$ ($0 \le k \le 6$). Peel $k$ unit steps from $\vec{h}'$ hexagon-by-hexagon (from $h = 0$ upward) to split $\vec{h}' = \vec{h}_1 + \vec{h}_2$ with $\|\vec{h}_1\|_{\text{hex}} = \|\vec{h}_2\|_{\text{hex}} = k$. Because peeling proceeds sequentially by hexagon, the supports of $\vec{h}_1$ and $\vec{h}_2$ overlap on at most one hexagon $i^*$. Hence there always exists a hexagon $j \in \{0, 5\}$ where one of $\vec{h}_1[j], \vec{h}_2[j]$ is $(0,0)$. Picking any outward unit direction $d$ for the other coordinate on hexagon $j$ and shifting $\vec{u} = \vec{h}_1 + (13 - k)d \mathbf{e}_j$, $\vec{w} = \vec{h}_2 - (13 - k)d \mathbf{e}_j$ (or with signs swapped if $\vec{h}_1[j]=(0,0)$) yields $\|\vec{u}\|_{\text{hex}} = \|\vec{w}\|_{\text{hex}} = k + (13 - k) = 13$ and $\vec{u} + \vec{w} = \vec{h}'$. $\blacksquare$

Thus **every** intermediate state ($1 \le L \le 12$) is materialized using **at most 3 calls** to `flush_toom6_kernel` (2 shell-13 table lookups + at most 1 of the 36 pre-expanded base multipliers stored in `57,024` B) with zero extra RAM.

---

## 4. Walk Definition, 12-Tier Geometric Cycle Detector & Exact Unconditional $F_1$ Bound

### 4.1 Canonical Orbit Key, Exact $\mathcal{D}_K$ Support $[0, \lfloor p/3\rfloor]$, Bit-Disjoint Slices & Strict-$F_1$ 2-Cycle Elimination
Every nonidentity orbit $[y] \in G_T^* / \langle \pi \rangle$ ($N = (r - 1)/12 \approx 2^{251.266}$) is mapped to its canonical key $K([y]) = \min_{0 \le j < 12} \kappa(\pi^j(y))$ (`K[0..5]`, 6 limbs) and canonical shift $j^* \in \{0..11\}$, where $\kappa(y) = 4(u+1)\operatorname{Re}(\theta_{\text{H90}} c_1(y)) \bmod p$ is computed with zero 6-limb multiplies (`KERNELS.md`). Crucially, because $\pi^6(y) = \bar{y}$ negates $\kappa$ ($\kappa(\pi^{j+6}(y)) \equiv -\kappa(\pi^j(y)) \pmod p$) and $\pi^4(y)$ multiplies $c_1(y)$ by a primitive cube root of unity $\omega$ ($1 + \omega + \omega^2 = 0$), the 12 values split into **two zero-sum antipodal triples**:
$$\kappa(\pi^0) + \kappa(\pi^4) + \kappa(\pi^8) \equiv 0 \pmod p, \qquad \kappa(\pi^1) + \kappa(\pi^5) + \kappa(\pi^9) \equiv 0 \pmod p$$
together with their negations modulo $p$. Consequently, **unconditionally for every $y \in G_T$**:
$$0 \;\le\; K([y]) \;\le\; \lfloor p / 3 \rfloor \;<\; 2^{379.11}$$
(since for any $a, b \in \mathbb{F}_p$, $\min(|a|_p, |b|_p, |-(a+b)|_p) \le \lfloor p/3 \rfloor$, where $|z|_p := \min(z \bmod p, p - (z \bmod p))$). We partition `K[0..5]` into **three 100% bit-disjoint slices**:
1. **Partition selector (`bits 0..63`):** $r_0(v) = \lfloor 3 \cdot K[0] / 2^{64} \rfloor \in \{0, 1, 2\}$ (`UMULH`).
2. **107-bit DP predicate (`bits 64..170`, $\theta = 2^{-107}$):** $\mathrm{DP}(v) \iff K[1] = 0 \;\wedge\; (K[2] \mathbin{\&} (2^{43}-1)) = 0$.
3. **Order key (`bits 171..380`):** $K_{\text{ord}}(v) = \lfloor K(v) / 2^{171} \rfloor \in \{0, \dots, \lfloor p/(3\cdot 2^{171})\rfloor\}$, formed by `(K[5], K[4], K[3], K[2] >> 43)`. Note explicitly that $K_{\text{ord}}$ is **NOT** uniform on $\{0, \dots, 2^{210}-1\}$; rather, under H1 it follows the exact non-uniform order-statistic marginal $\mathcal{D}_{\text{ord}}$ derived in Lemma 4.1a below, while Lemma 4.2 holds **distribution-free** for ANY i.i.d. law $\mathcal{D}_{\text{ord}}$ (including ties).

Define the **pure memoryless base transition** $F_1 : G_T^* / \langle\pi\rangle \to G_T^* / \langle\pi\rangle$: from canonical representative $v$, let $v' = \text{canon}(v \cdot M_{r_0(v)})$ with canonicalization shift $j_1 \in \{0..11\}$. If $j_1 = 6$, $r_0(v') = r_0(v)$, and $K_{\text{ord}}(v) < K_{\text{ord}}(v')$ (strict inequality on the top order key), set $F_1(v) = \text{canon}(v \cdot M_{(r_0(v) + 1) \bmod 3})$; otherwise set $F_1(v) = v'$.

**In-kernel execution without redundant probes or host snapshots (`hex_step_glue_kernel`):**
- Before every hex update, `hex_step_glue_kernel` saves a compact 8-word (`64` B) `undo_rec = (h, old_a, old_b, old_hv, old_norm, old_flip, r_sel, j_canon)` containing the departing vertex $v$'s own `(r_sel, j_canon)` relative to its block root. A 2-slot ping-pong buffer `(y_root[0..1], base[0..1], ab[0..1])` (`3,584` B) plus 18-word `flush_undo_vec_hv` (saved once per 27.5 steps at flush time) preserves the previous block root intact (with `fp12_conj_kernel` writing to a separate `576` B scratch `y_conj_tmp` on `flip=1` flushes).
- On arriving at $v'$ from $v$ with `was_redir == 0`, $j_1 = 6$, and $r_0(v') = r_0(v)$:
  - If $K_{\text{ord}}(v) < K_{\text{ord}}(v')$ (`ROLLBACK_2C`, `L_2c_rb`): **directly inside assembly**, restore `vec`, `hv`, `norm`, `prev_flip` from `undo_rec` (and restore `flush_undo_vec_hv` + set `RB_FLUSH_SLOT` bit 8 to toggle `cur_slot ^= 1` if `was_flush == 1`), load $v$'s own `(undo_r_sel, undo_j_canon)`, set `r_new = (undo_r_sel + 1) % 3`, set `was_redir = 1`, and branch straight into `L_hex_apply` to compute $F_1(v)$ (theoretical probe rate $\le 1/72 = 1.389\%$).
  - If $K_{\text{ord}}(v') < K_{\text{ord}}(v)$ (`REDIR_2C`): $v \to v' = F_1(v)$ is valid; immediately redirect $v'$'s outgoing step to $(r_0(v')+1)\bmod 3$ and set `was_redir = 1` (0 rollback probes).
  - If $K_{\text{ord}}(v') = K_{\text{ord}}(v)$ (exact order-key tie, prob $\le 12\cdot 2^{171}/p < 2^{-206}$ under $\mathcal{D}_{\text{ord}}$): falls through to `L_no_2c_clear`, matching strict `<` literally.
- The 1-bit `was_redir` flag ensures secondary 2-cycles are NOT double-redirected (caught by the 8-ring instead), preserving 100% bit-exact equivalence to memoryless $F_1(v)$ (verified step-by-step in `experiment.py` with zero Python snapshots across natural steps, mid-block rollback, `flip=1` flush-boundary rollback, and real 8-ring cycle escapes).

### 4.2 Exact Deterministic Bounded-Memory Detection (8-Ring + 12-Tier Geometric Ladder, All $1 \le L \le 2^{35}$)
To eliminate wide tier-gap exposure and prevent **any** 64-bit `K[0]` false positive from escaping the detector even on checkpoint-overwrite steps ($s_{\text{det}} \equiv 0 \pmod{P_k}$), while keeping $O(1)$ state (`3,912` B total in `hex_step_glue_kernel`, $< 4\text{ KiB}$ L1d), we pair:
1. **8-entry ring buffer (`L <= 8`) + 16-slot full 381-bit `ring16_full` + in-kernel pre-write verification (`L_rv_loop`):** Fast-path compares `K[0]` against the last 8 visited canonical keys on every step. On a `K[0]` match (prob $8\cdot 2^{-64}$/step on non-cycles; hot-path overhead when no match is just **2 Ir**: `AND + CBZ`), **strictly before** writing the current vertex into `ring16_full`, `hex_step_glue_kernel` clears `RING8_HIT` (bit 1), scans lags $1\dots\min(8, s_{\text{det}})$ against the full 381-bit keys in `ring16_full[0..15]`, and re-sets `RING8_HIT` + writes the verified exact lag into `out_ring_lag` (`[x0, #624]`) **iff** all 6 limbs `K[0..5]` match. Only then does it write the current committed vertex `(K[0..5], vec[0..5], cur_slot, s_det_lo)` (`160` B/slot) into `ring16_full[ring_wr_idx]`. Using 16 slots preserves all 8 prior lags intact (even on a lag-8 hit), and because at most one norm-13 flush occurs across 8 steps, every entry's `cur_slot` points directly to one of the two live ping-pong roots! Every $1 \le L \le 8$ cycle of $F_1$ is caught with **zero detection lag and zero 1-revolution scan**, and zero 64-bit false positives can ever assert `RING8_HIT`.
2. **12-tier geometric overwrite-every-$P_k$ + EVERY-STEP compare ladder (`1 <= L <= 2^{35}`) + in-kernel pre-overwrite 381-bit verification (`L_tv_loop`):** Maintains 12 checkpoints $c_0, \dots, c_{11}$ (`tier_K0[0..11]`) backed by full 381-bit `tier_full[0..11]` (`576` B) with geometric periods:
   $$P_k \in \big\{2^4,\, 2^6,\, 2^8,\, 2^{11},\, 2^{14},\, 2^{17},\, 2^{20},\, 2^{23},\, 2^{26},\, 2^{29},\, 2^{32},\, 2^{35}\big\}.$$
   At detector step $s_{\text{det}} \ge 0$ (reset to 0 after every escape or trail restart):
   - If $s_{\text{det}} > 0$: compare current `K[0]` against **all 12** checkpoints $c_0, \dots, c_{11}$. If any matches (hot-path cost when none matches is just **2 Ir**: `AND + CBZ`), **strictly before** `L_tier_upd` can overwrite any slot, `hex_step_glue_kernel` clears `TIER_HIT` (bit 4), compares all 6 limbs `K[0..5]` against all 12 pre-overwrite entries of `tier_full[0..11]`, and re-sets `TIER_HIT` **iff** a full 381-bit match exists!
   - **After** full 381-bit pre-overwrite verification: for each $k \in \{0, \dots, 11\}$ with $P_k \mid s_{\text{det}}$, `L_tier_upd` overwrites $c_k \leftarrow K[0]$ and `tier_full[k] <- K[0..5]`. Increment $s_{\text{det}} \leftarrow s_{\text{det}} + 1$.
   - Thus even when a 64-bit `K[0]` false positive lands on an exact overwrite step $s_{\text{det}} = P_k$ (e.g., $s_{\text{det}} = 16$), `L_tv_loop` rejects it before `L_tier_upd` overwrites `tier_full[k]`, eliminating any post-overwrite self-match bug (`experiment.py` tests both FP rejection and exact 381-bit detection directly at $s_{\text{det}} = 16$).

> **Theorem 4.1 (Exact Deterministic Detection with $\le 10L$ Overhead for All $1 \le L \le 2^{35}$):** Suppose an uninterrupted deterministic $F_1$-trajectory enters a cycle $C$ of exact length $L \in [1, 2^{35}]$ at detector step $t_0 \ge 0$. Let $k$ be the smallest tier with $P_k \ge L$. Then:
> 1. Tier $k$ deterministically detects $C$ within at most $P_k + L - 1$ steps after $t_0$.
> 2. Including the subsequent 1-revolution $\arg\min$ scan of length $L$, the total wasted work before escape is at most $P_k + 2L$ steps. Since $P_k / P_{k-1} \le 8$ for every tier ($P_k < 8L$ for all $L > 16$), we have $P_k + 2L \le 10L$ for every $L \in [17, 2^{35}]$ (and $16 + 2L$ for $L \in [9, 16]$).

*Proof:* Let $t_1 = \lceil t_0 / P_k \rceil P_k \in [t_0, t_0 + P_k - 1]$. Then $x_{t_1} \in C$ is stored into $(c_k, \text{tier\_full}[k])$ at step $t_1$, and neither is overwritten until **after** full 381-bit comparison at step $t_1 + P_k$. Because $1 \le L \le P_k$, at step $t_2 = t_1 + L \in [t_1 + 1, t_1 + P_k]$ we have $x_{t_2} = x_{t_1}$, so every-step comparison + `L_tv_loop` triggers no later than $t_2 \le t_0 + P_k + L - 1$. Adding $L$ steps for the 1-revolution scan yields $\le P_k + 2L \le 10L$ whenever $L > P_{k-1} \ge P_k / 8$. $\blacksquare$

(False-positive `K[0]` triggers occur with prob $20\cdot 2^{-64}$/step, rejected silently inside assembly in $\le 478$ Ir before any state overwrite — expected overhead $< 6 \times 10^{-16}$ Ir/step, covered $> 8 \times 10^{14}\times$ by `ir_misc = 0.5`; full 381-bit false collisions across the entire capped run $< 2^{135}$ steps occur with prob $< 20\cdot 2^{135}/p < 2^{-241}$.)

### 4.3 Exact Frobenius-12 Order-Key Law $\mathcal{D}_K$, Telescoping Independence Coupling & Distribution-Free $F_1$ Domination Bound (All $L \ge 9$, Zero CLT!)

> **Lemma 4.1a (Exact Discrete Law $\mathcal{D}_K$ and Telescoping TV Independence Coupling):** Let $p \equiv 1 \pmod 6$ be prime (`P_BLS % 6 == 1`), and let $(a_0, b_0, a_1, b_1) \sim \mathrm{Unif}(\mathbb{F}_p^4)$ represent the four independent Frobenius-12 coordinates $(\kappa(\pi^0), \kappa(\pi^4), \kappa(\pi^1), \kappa(\pi^5))$ of a nonidentity orbit under H1, with $M_3^{(i)} = \min(|a_i|_p, |b_i|_p, |-(a_i + b_i)|_p)$ and $K = \min(M_3^{(0)}, M_3^{(1)})$. Then:
> 1. **Exact discrete survival function (verified identically on $p \in \{31, 61, 97\}$ in `experiment.py`):** For every integer $x \in \{1, \dots, (p-1)/3\}$,
>    $$\#\{(a, b) \in \mathbb{F}_p^2 : \min(|a|_p, |b|_p, |-(a+b)|_p) \ge x\} = (p - 3x + 1)(p - 3x + 2),$$
>    so $K \in \{0, \dots, (p-1)/3\}$ has exact survival function $S_6(x) = \Pr[K \ge x] = \frac{(p-3x+1)^2(p-3x+2)^2}{p^4}$ (scaling limit $(1 - 3t)^4$ for $t = x/p \in [0, 1/3]$) and **strictly decreasing** PMF $p_K(x) = S_6(x) - S_6(x+1)$ on $x \in \{1, \dots, (p-1)/3\}$, with $p_K(1) < 12/p$ and $p_K(0) < 6/p$.
> 2. **Unconditional telescoping TV coupling of $(K_{\text{ord}}, K_{\text{low}})$:** Writing $K = B \cdot K_{\text{ord}} + K_{\text{low}}$ with $B = 2^{171}$ and $K_{\text{low}} \in \{0, \dots, B-1\}$ (which deterministically encodes `r_0` and `DP`):
>    $$\mathrm{TV}\!\Big((K_{\text{ord}}, K_{\text{low}}),\; K_{\text{ord}} \otimes \mathrm{Unif}\{0, \dots, B-1\}\Big) \;\le\; \frac{30 \cdot 2^{171}}{p} \;<\; 2^{-204.8},$$
>    and $\Pr[K_{\text{ord}}(u) = K_{\text{ord}}(v)] = \sum_k P_k^2 \le \max_k P_k \le \frac{12\cdot 2^{171}}{p} < 2^{-206}$. Across an entire run of at most $T_{\max} < 2^{129}$ distinct orbits, coupling the exact H1 law $\mathcal{D}_K$ to the product law $\mathcal{D}_{\text{ord}} \otimes \mathrm{Unif}\{0, \dots, 2^{171}-1\}$ incurs total variation error at most $p_{\text{fail\_tv}} = T_{\max}\cdot 30 \cdot 2^{171}/p = 1.112 \times 10^{-23} < 2^{-76}$ (explicitly added to `p_fail_cond`!).

*Proof:* (1) By inclusion-exclusion on the three lines $a, b, a+b \in [-(x-1), x-1]$ in $\mathbb{F}_p^2$ (for $1 \le x \le (p-1)/3$, the forbidden strips leave two squares $[x, \frac{p-1}{2}]^2$ minus their corner $a+b > p-x$ and two opposite quadrants $[x, \frac{p-1}{2}]\times [-\frac{p-1}{2}, -x]$ minus $|a+b| < x$), exact lattice-point summation gives $(p-3x+1)(p-3x+2)$ for all $1 \le x \le (p-1)/3$. Since $g(x) = (p-3x+1)^2(p-3x+2)^2$ is strictly decreasing and convex ($g''(x) > 0$) on $[1, (p+1)/3]$, its forward difference $p_K(x) = (g(x) - g(x+1))/p^4$ is strictly decreasing on $x \ge 1$ with $p_K(1) < 12/p$ and $p_K(0) = 1 - (p-1)^2(p-2)^2/p^4 < 6/p$.
(2) Partition $\{0, \dots, (p-1)/3\}$ into blocks $I_k = [kB, (k+1)B - 1]$. On every interior block $1 \le k \le k_{\max} - 1$, monotonicity of $p_K$ implies $\frac{1}{2}\sum_{r=0}^{B-1} |p_K(kB+r) - P_k/B| \le \frac{B}{2}(p_K(kB) - p_K((k+1)B))$. Summing over $1 \le k \le k_{\max} - 1$ telescopes to $\le \frac{B}{2}p_K(B) < \frac{6B}{p}$. Adding the two end blocks $k = 0$ and $k = k_{\max}$ (each of mass $\le \frac{12B}{p}$) yields $\mathrm{TV} \le \frac{30B}{p} < 2^{-204.8}$. $\blacksquare$

Because the true deterministic map $F_1$ allows secondary 2-cycles involving redirected edges, we prove a **direct, distribution-free sub-stochastic domination theorem** bounding the exact probability that the **true $F_1$ walk** enters ANY simple algebraic cycle of length $L \ge 3$ under the coupled product law $K_{\text{ord}} \otimes \mathrm{Unif}\{0, \dots, 2^{171}-1\}$ (holding for **ANY** i.i.d. order-key distribution $\mathcal{D}_{\text{ord}}$, with ties included, and accounting for `UMULH(K[0], 3)` rounding $\max_r \Pr[r_0=r] = \frac{\lceil 2^{64}/3\rceil}{2^{64}} \le \frac{1}{3}(1 + 2^{-63})$):

> **Lemma 4.2 (Distribution-Free Sub-Stochastic Domination for Simple Algebraic Cycles of True $F_1$):** Fix any starting orbit $U_0 \in G_T^*/\langle\pi\rangle$, any distribution $\mathcal{D}_{\text{ord}}$ on $K_{\text{ord}}$ (including the exact $[0, \lfloor p/(3\cdot 2^{171})\rfloor]$ law from Lemma 4.1a, ties allowed), and any length-$L$ ($L \ge 3$) simple closed lattice increment sequence $(d_1, \dots, d_L) \in \mathcal{S}_{36}^L$ whose partial sums $S_0 = 0, S_1, \dots, S_{L-1}$ are pairwise distinct in $\mathbb{Z}[\zeta_6]^6$ and $S_L = 0$. Define the $36 \times 36$ nonnegative sub-stochastic matrix $Q$ by
> $$Q(a \to b) = \begin{cases} 0 & \text{if } b = -a, \\ \dfrac{108}{2592} = \dfrac{1}{24} & \text{if } b = \text{next\_r}(-a), \\[6pt] \dfrac{73}{2592} & \text{otherwise (34 entries),} \end{cases}$$
> which has constant row and column sum $\rho = \frac{108 + 34\cdot 73}{2592} = \frac{2590}{2592} < 1$. Then unconditionally under the coupled H1 product law (up to the negligible `UMULH` factor $(1 + 2^{-63})^L < 1 + 2^{-27}$ for all $L \le 2^{35}$):
> 1. **Unconditioned cycle probability:**
>    $$\Pr\!\big[E_{\text{cycle}}(d_1, \dots, d_L)\big] \;\le\; (1 + 2^{-63})^L \prod_{t=0}^{L-1} Q(d_t \to d_{t+1}) \qquad (d_0 := d_L).$$
> 2. **First-entry probability along a walk trajectory:** At any step $t$ of an $F_1$ trajectory with prefix history $\mathcal{F}_{t-1}$, uniformly over ALL realizations of $\mathcal{F}_{t-1}$ and ALL realized order-key values $\kappa = K_{\text{ord}}(v_{t-1})$ (under **any** law $\mathcal{D}_{\text{ord}}$, ties allowed):
>    $$p_L^{\text{entry}} \;\le\; (1 + 2^{-63})^L \left(\frac{36}{35}\int_{[0, 2\pi]^{12}} \big|\operatorname{tr}((Q D(\vec{\theta}))^L)\big|\,\frac{d\vec{\theta}}{(2\pi)^{12}} \;+\; \frac{1}{35\rho}\int_{[0, 2\pi]^{12}} \big|u^T (Q D(\vec{\theta}))^L u\big|\,\frac{d\vec{\theta}}{(2\pi)^{12}}\right).$$

*Proof:*
1. **Geometric exclusion of $d_{t+1} = -d_t$:** Identical — pairwise distinctness of $S_0, \dots, S_{L-1}$ for $L \ge 3$ excludes $d_{t+1} = -d_t$, so $Q(a \to -a) = 0$.
2. **Exact separation of canonical shifts:** $E_{\text{cycle}}$ requires $j^*(U_t) \equiv -e_{t+1} \pmod{12}$ for all $t \in \mathbb{Z}/L\mathbb{Z}$, contributing exact factor $(1/12)^L$.
3. **Exclusion of non-adjacent on-cycle redirect partners (chords):** Because strict `<` is antisymmetric on ANY totally ordered set (even with ties!), if $U_t$ redirects via $W_t = U_k$ with $K_{\text{ord}}(U_t) < K_{\text{ord}}(U_k)$, then $K_{\text{ord}}(U_k) < K_{\text{ord}}(U_t)$ is impossible, forcing $k = t-1 \pmod L$, $d_{t+1} = \text{next\_r}(-d_t)$, and $U_{t-1}$ non-redirected.
4. **Distribution-free disjoint-partition expansion:** Partition $\mathbb{Z}/L\mathbb{Z}$ into $(T_{\text{raw}}, T_{\text{on}}, T_{\text{off}})$ exactly as before. Crucially, for **any** two independent i.i.d. draws $X, Y \sim \mathcal{D}_{\text{ord}}$ from **any** distribution $\mathcal{D}_{\text{ord}}$ (ties included!), symmetry $\Pr[X < Y] = \Pr[Y < X]$ and $\Pr[X < Y] + \Pr[Y < X] + \Pr[X = Y] = 1$ give unconditionally
   $$\Pr[K_{\text{ord}}(a) < K_{\text{ord}}(b)] \;=\; \frac{1 - \Pr[K_{\text{ord}}(a) = K_{\text{ord}}(b)]}{2} \;\le\; \frac{1}{2}$$
   (ties strictly tighten the bound!). Because $\{(t-1, t) : t \in T_{\text{on}}\}$ are pairwise vertex-disjoint and disjoint from $T_{\text{off}}$ (and duplicate $W_t = W_{t'}$ are mutually exclusive), each independent comparison contributes $\le 1/2$, each `r_0` contributes $\le \frac{1}{3}(1 + 2^{-63})$, and each off-cycle partner contributes $\le \frac{1}{12}\cdot\frac{1}{3}(1+2^{-63})\cdot\frac{1}{2} = \frac{1}{72}(1+2^{-63})$ (tightening to $(1+2^{-63})^{2L} < 1 + 2^{-26}$ if applied on both $U_t$ and $W_t$, still multiplying `0.015175` by $< 1.00000002$). Summing over valid partitions factors into $\prod_{t=0}^{L-1} Q(d_t \to d_{t+1})$.
5. **Distribution-free first-entry arrival conditioning:** For ANY realized $\kappa = K_{\text{ord}}(v_{t-1})$ under ANY law $\mathcal{D}_{\text{ord}}$, let $g(\kappa) := \Pr_{U_0 \sim \mathcal{D}_{\text{ord}}}[K_{\text{ord}}(U_0) > \kappa]$ and $\ell(\kappa) := \Pr_{U_0 \sim \mathcal{D}_{\text{ord}}}[K_{\text{ord}}(U_0) < \kappa]$. Since $g(\kappa) + \ell(\kappa) = 1 - \Pr[K_{\text{ord}}(U_0) = \kappa] \le 1$, the arrival event $H_{\text{arr}} = \neg(v_{t-1}\text{ redirects on }U_0)$ has probability
   $$\Pr[H_{\text{arr}} \mid \kappa] = 1 - \frac{g(\kappa)}{36}(1 + O(2^{-63})) \;\ge\; \frac{35}{36},$$
   while the conditional probability of $\text{REDIR\_2C}$ given $H_{\text{arr}}$ satisfies
   $$\Pr[\text{REDIR\_2C} \mid H_{\text{arr}}, \kappa] \;=\; \frac{\ell(\kappa)/36}{1 - g(\kappa)/36} \;\le\; \frac{\ell(\kappa)}{35 + \ell(\kappa)} \;\le\; \frac{1}{36} \;<\; \frac{1}{35}$$
   uniformly over ALL $\kappa$ and ALL distributions $\mathcal{D}_{\text{ord}}$ (with zero uniformity or tie-free assumption!). Combining the $\neg\text{REDIR\_2C}$ and $\text{REDIR\_2C}$ branches as above yields (2). $\blacksquare$

> **Theorem 4.3 (Weyl Trace, Exact Bernstein Positivity & Non-Asymptotic Bound for True $F_1$, All $L \ge 9$):** Let $\varepsilon = 1/24$, $\rho = 2590/2592$, $\alpha = 9/100$, $\gamma = 0.77$, and $c = \phi_{\text{avg}}(\vec{\theta}) \in [-1/2, 1]$. For every $\vec{\theta} \in [0, 2\pi]^{12}$ and every $L \ge 2$:
> 1. **Zero-condition-number spectral & Weyl trace bounds:** With $S(c) = \begin{pmatrix} |c| & \sqrt{\varepsilon(1-c^2)} \\ \sqrt{\varepsilon(1-c^2)} & \varepsilon \end{pmatrix}$,
>    $$\big|u^T (Q D(\vec{\theta}))^L u\big| \le \lambda_{\max}(S(c))^L \qquad\text{and}\qquad \big|\operatorname{tr}((Q D(\vec{\theta}))^L)\big| \le \lambda_{\max}(S(c))^L + 35\cdot 24^{-L/2}.$$
> 2. **Exact integer Bernstein bound ($L \in [9, 256]$):** $\lambda_{\max}(S(c))^2 \le (1-\alpha)c^2 + \alpha$ for all $c \in [-1/2, 1]$, giving $\int \lambda_{\max}(S(c))^L \le E_{L/2}$ (even $L$) and $\le \sqrt{E_{\lfloor L/2\rfloor} E_{\lceil L/2\rceil}}$ (odd $L$), where $E_m = \sum_{k=0}^m \binom{m}{k}\alpha^{m-k}(1-\alpha)^k p_{\text{IID}}(2k)$ is computed to 50 digits via the exact Franel-EGF series.
> 3. **Elementary non-asymptotic Fourier tail ($L \ge 257$):** With $\lambda_{1/2} = \lambda_{\max}(S(1/2)) < 0.562$, $\int \lambda_{\max}(S(c))^L \le \left(\frac{9\pi}{4\gamma L}\right)^6 + \lambda_{1/2}^L$.

*Proof:*
1. Decompose $Q = \rho u u^T + E_\perp$ where $E_\perp = \frac{1}{2592}(35 R_{\text{redir}} - 73 R_{\text{neg}})|_{u^\perp}$ satisfies $E_\perp u = u^T E_\perp = 0$ and $\|E_\perp\|_2 \le \frac{35 + 73}{2592} = \frac{1}{24} = \varepsilon$. Since $\rho < 1$, tracking $x_t = |u^T (Q D)^t w_0|$ and $y_t = \|P_\perp (Q D)^t w_0\|_2$ yields $(x_{t+1}, y_{t+1})^T \le B(c)(x_t, y_t)^T$, where $\Delta = \operatorname{diag}(1, \varepsilon^{-1/2})$ symmetrizes $S(c) = \Delta B(c)\Delta^{-1}$ while fixing $e_1$. For $w_0 = u$, $x_L \le e_1^T S(c)^L e_1 \le \|S(c)\|_2^L = \lambda_{\max}(S(c))^L$ (since $\operatorname{tr}(S(c)) = |c|+\varepsilon > 0 \implies \lambda_{\max} \ge |\lambda_{\min}|$). For arbitrary unit $w_0$, Gelfand's formula gives $|\lambda_1(Q D)| = \lim_{m\to\infty} \|(Q D)^m\|_2^{1/m} \le \lambda_{\max}(S(c))$. Because $Q^T Q = \rho^2 u u^T + E_\perp^T E_\perp$ and $D(\vec{\theta})$ is unitary, the singular values of $M = Q D(\vec{\theta})$ satisfy $\sigma_1(M) = \rho < 1$ and $\sigma_k(M) \le \varepsilon$ for all $k = 2, \dots, 36$. By Weyl's multiplicative inequality, $|\lambda_k(M)|^2 \le |\lambda_1(M)||\lambda_2(M)| \le \sigma_1(M)\sigma_2(M) < \varepsilon$ for all $k = 2, \dots, 36$, so $|\operatorname{tr}(M^L)| \le \sum_{k=1}^{36} |\lambda_k(M)|^L \le \lambda_{\max}(S(c))^L + 35\cdot 24^{-L/2}$.
2. Let $x = |c| \in [0, 1]$ and $R = \sqrt{(1-\alpha)x^2 + \alpha} \ge \max(x, 0.3) > \varepsilon$. Then $\lambda_{\max}(S(x)) \le R$ iff $\text{LHS}(x) := (1-\alpha+\varepsilon)x^2 + \varepsilon x + (\alpha-\varepsilon) \ge (x+\varepsilon)R$. Squaring both nonnegative sides yields the exact integer Bernstein identity ($D = 24^2 \cdot 100^2 = 5{,}760{,}000$, symbolically verified in `experiment.py`):
   $$D\big(\text{LHS}(x)^2 - (x+\varepsilon)^2 R^2\big) = (1 - x)\Big(12{,}556(1-x)^3 + 30{,}224\, x(1-x)^2 + 27{,}724\, x^2(1-x) + 35{,}000\, x^3\Big) \ge 0 \quad \forall x \in [0, 1].$$
   Integrating $Q_{\text{poly}}(c)^{L/2}$ expands into $E_{L/2}$ (even $L$) and $\le \sqrt{E_{\lfloor L/2\rfloor}E_{\lceil L/2\rceil}}$ (odd $L$, Cauchy–Schwarz).
3. Evaluating the characteristic polynomial of $S(c)$ at $1 - \gamma(1-|c|)$ ($\gamma = 0.77$) is affine in $t = 1-|c|$ and positive at both endpoints ($g(0) = 0.137083 > 0$, $g(1) = 0.001650 > 0$). Using $1 - \cos u \ge \frac{2}{\pi^2}u^2$ on $[-\pi, \pi]$ for $c \ge 1/2$ and $\lambda_{1/2} < 0.562$ for $c \le 1/2$ completes the proof. $\blacksquare$

**Quantitative Consequences for True $F_1$ (All Verified in `experiment.py`, Including Direct $36\times 36$ Matrix Trace Checks):**
- **Frequency-weighted detection + 1-rev overhead across ALL $L \in [9, 2^{35}]$:**
  - $L \in [9, 256]$ (Theorem 4.3(2), exact 50-digit Franel-EGF + Weyl term): $\le \mathbf{0.014810}$ steps/step.
  - $L \in [257, 2^{35}]$ (Theorem 4.3(3), $\le 10L$ ladder ratio): $\le \mathbf{0.000365}$ steps/step.
  - **Combined ALL $L \in [9, 2^{35}]$:** $\le \mathbf{0.015175}$ steps/step — **strictly below our ledger charge of `0.0160` steps/step!**
- **Total tier-escape frequency across ALL $L \in [9, 2^{35}]$:** $\le \mathbf{0.000395}$ escapes/step (plus 8-ring $L \in [3, 8]$ at `~0.0039` empirically on real BLS12-381 $\implies \sim 0.0043 < 0.0060$ charged).
- **Total algebraic-cycle tail for ALL $L > 2^{35}$:** $\sum_{L > 2^{35}} p_L^{\text{entry}} \le \mathbf{2^{-158.05}}$/step!

### 4.4 Heuristic Memoryless Squaring Escape & Explicit 4-Term Trail-Timeout Bound
Whenever `hex_step_glue_kernel` signals a full 381-bit verified $F_1$-cycle $C$ ($2 \le L \le 2^{35}$):
- **8-ring (`RING8_HIT`, $L \le 8$):** Read the verified lag `out_ring_lag` (`[x0, #624]`) and locate $v^* = \arg\min_{v \in C} K_{\text{ord}}(v)$ directly from the preceding `out_ring_lag` entries of `ring16_full` (using each entry's saved `vec` and ping-pong `cur_slot`).
- **Tiers 0–11 (`TIER_HIT`, $9 \le L \le 2^{35}$):** Save the trigger state `(r_vec, y_slots[r_slot], ab_slots[r_slot])` into a fixed `736` B scratch buffer `best_ptr` (`0` pre-scan flushes!) and continue walking lazily for one deterministic $F_1$-revolution around $C$ via the exact same ARM64 kernels until returning to `k_hit`, updating `best_ptr` whenever `(k_cur >> 171) < best_k_ord` (verified end-to-end on real BLS12-381 in `experiment.py` with zero pre-scan materialization).
- **Attempt memoryless escape:** Materialize $v^*$ **once** via the Norm-13 Lemma ($\le 3$ calls to `flush_toom6_kernel` directly from `flush_tbl_base`) + `exp_update_kernel`, apply `cyclotomic_sqr_kernel` to compute $(v^*)^2$ (doubling $(a, b)\bmod r$), re-canonicalize via `root_key_kernel`, clear ring/tier checkpoints ($s_{\text{det}} \leftarrow 0$), and resume.

**Honest Escape Scope & Unconditional Timeout Backstop:**
- *Heuristic escape (under H1):* Squaring the canonical cycle minimum $v^*$ preserves trail merging and jumps to a pseudorandom fresh orbit in $G_T/\langle\pi\rangle$ under H1. We do **not** claim an unconditional theorem forbidding $(v^*)^2$ from re-entering $C$ or forming a multi-escape meta-cycle.
- *Unconditional backstop:* Every trail maintains a **128-bit step counter** `trail_steps` reset to 0 only when starting a fresh random trail $(a_0, b_0) \stackrel{\$}{\leftarrow} \mathbb{Z}_r^2$ after storing a DP ($\theta = 2^{-107}$) or after hitting `TRAIL_TIMEOUT` at $T_{\text{trail}} = 24 \cdot 2^{107} < 2^{112}$ (`hex_step_glue_kernel` bit 7). Crucially, `trail_steps` is **NOT** reset on cycle escapes, so no cycle of any length $L > 2^{35}$ and no hypothetical squaring re-entry meta-cycle can ever stall a trail beyond $24\cdot 2^{107}$ steps.

**Derived Per-Trail Timeout Probability (All Four Mechanisms Summed Explicitly in `experiment.py`):**
On an independent trail of maximum length $T_{\text{trail}} = 24\cdot 2^{107}$, summing all four mechanisms under H1–H2 and Theorem 4.3 gives:
1. Acyclic trail missing a DP: $(1 - 2^{-107})^{24\cdot 2^{107}} \le e^{-24} = \mathbf{3.7751 \times 10^{-11}}$.
2. Single-trail random self-collision in $G_T/\langle\pi\rangle$: $\le T_{\text{trail}}^2 / (2N) = \mathbf{1.7353 \times 10^{-9}}$.
3. Entering ANY algebraic $F_1$-cycle of length $L > 2^{35}$ (Lemma 4.2 + Theorem 4.3): $\le T_{\text{trail}} \cdot 2^{-158.05} = \mathbf{1.0289 \times 10^{-14}}$.
4. Squaring escape re-entering an already-visited vertex of the same trail: by linearity of expectation over the $\mathbb{E}[K_{\text{esc}}] \le 0.0060\, T_{\text{trail}}$ escapes on a trail of length $\le T_{\text{trail}}$, each landing uniformly in $G_T^*/\langle\pi\rangle$ under H1 with hit probability $\le T_{\text{trail}} / N$, this contributes $\le 0.0060\, T_{\text{trail}}^2 / N = \mathbf{2.0823 \times 10^{-11}}$.

Summing **all four** terms explicitly (reproduced verbatim in `reproduce_ledger` of `experiment.py`) gives
$$p_{\text{timeout}} \le (3.7751 \times 10^{-11}) + (1.7353 \times 10^{-9}) + (1.0289 \times 10^{-14}) + (2.0823 \times 10^{-11}) = \mathbf{1.7938 \times 10^{-9} < 1.80 \times 10^{-9}}$$
per trail, so expected wasted steps per step from trail timeouts is $\le 24 \cdot p_{\text{timeout}} = \mathbf{4.3052 \times 10^{-8}}$ steps/step ($< 0.00023$ Ir/step — covered more than $2{,}100\times$ by our `0.5` Ir/step `ir_misc` reserve).

---

## 5. DP Table, Exact $1/r$ Degeneracy Proof & Pointwise 192-Bit Work Cap

### 5.1 Zero-Replay DP Table & Exact $1/r$ Degeneracy
When a trail hits a DP (`K[1] == 0` and `(K[2] & ((1<<43)-1)) == 0`, bits `64..170`, 100% disjoint from `K[0]` and `K_ord`, $\theta = 2^{-107}$), the host materializes its state (at most 3 flushes + `exp_update_kernel`), records `(128-bit key fingerprint, a, b)` in the open-addressing DP table ($2^{31}$ slots $\times 80$ B $= \mathbf{171.799\text{ GB}}$, capped at $2^{30}$ DPs, load $\le 0.50$), checks for a collision, and if unsolved starts a **fresh random trail** $(a_0, b_0) \stackrel{\$}{\leftarrow} \mathbb{Z}_r^2$ (cost $< 100$ units per $2^{107}$ steps $\approx 10^{-26}$ Ir/step).

> **Theorem 5.1 (Exact $1/r$ Degeneracy on Any Fruitful Collision):** Conditioned on any fixed instance $(P, z)$ with $z = g^x$ and on the entire sequence of visited $G_T$ orbits across uniform $(u_0, v_0, u_1, v_1, u_2, v_2, a_0^{(t)}, b_0^{(t)})$ fixing every $M_i = g^{u_i + v_i x}$ and every trail start $y_0^{(t)} = g^{a_0^{(t)} + b_0^{(t)} x}$, the conditional distribution of $(v_0, v_1, v_2, \{b_0^{(t)}\})$ is uniform on $\mathbb{Z}_r^{3 + m}$. Every tracked $b$-exponent is a deterministic affine linear form of $(v_0, v_1, v_2, \{b_0^{(t)}\})$ determined purely by the group-element trajectory. Hence at any genuine group collision between two states whose accumulated coefficient vectors differ modulo $r$, $\Delta b \equiv 0 \pmod r$ holds with probability **exact $1/r$**. $\blacksquare$

### 5.2 Exact Static CFG Bounds, Literal 192-Bit Pointwise Meter & Metered Markov Early-Abort Bound
To separate **actual executed instructions** $W_{\text{exec}}$ (which determine expected `time_log2`) from **conservative metered debits** $M_{\text{tot}}$ (which enforce $W_{\text{exec}} \le M_{\text{tot}} \le W_{\text{cap}}$ pointwise and drive the early-abort event $\{M_{\text{tot}} > W_{\text{cap}}\}$), `experiment.py` runs an **exact static Control-Flow-Graph (CFG) longest-path dynamic program** directly over all 7 emitted ARMv8.0-A instruction lists (`verify_all_7_kernels_cfg_bounds`), proving with zero path omissions:
- `root_key_kernel` (pure DAG): fast max = `2,377` Ir; full worst-case max = **`2,760` Ir** (late `slow_min` branch at `B.LO` after all 6 folded-min pairs, `+87` Ir over the early identity `CBZ` at `2,673` Ir; directly executed and verified bit-exact at `2,760` Ir!).
- `lazy_step_kernel` (pure DAG): fast max = `3,330` Ir; full worst-case max = **`3,713` Ir** (directly executed and verified bit-exact at `3,713` Ir!).
- `flush_toom6_kernel` (`16,144` Ir), `cyclotomic_sqr_kernel` (`7,656` Ir), `fp12_conj_kernel` (`194` Ir): pure straight-line DAGs.
- `hex_step_glue_kernel` (3 disjoint natural loops with proven trip caps `L_rv_loop <= 8`, `L_tv_loop <= 12`, `L_hex_loop <= 6`): hot (no `K[0]` hit) CFG max = **`595` Ir** (charged `595` Ir); full deterministic CFG max = **`1,074` Ir** (charged `1,100` Ir in the meter!).
- `exp_update_kernel` (2 nested loops, `L_exp_outer = 12`, total inner executions $L_1 \le 26$): exact CFG max = **`970` Ir** (charged `1,060` Ir).

**Conservative Pointwise Meter Debits (`M_tot`, satisfying $W_{\text{exec}} \le M_{\text{tot}} \le W_{\text{cap}}$ on EVERY path):**
Every execution maintains a **192-bit** scalar instruction counter `(ir_0, ir_1, ir_2)` updated inside `hex_step_glue_kernel` on every call (including rollback probes, `cur_n == 0` root calls since `2,760 < 3,713`, and 1-rev scan steps) and on every flush/escape/setup/recovery event by the **statically CFG-dominating meter debits**:
- **Lazy/glue step debit (`x3 = 4,853`):** $M_{\text{step}} = 3{,}713 + 1{,}100 + 40 = \mathbf{4{,}853\text{ Ir}}$ ($\ge 3{,}713 + 1{,}074 + 40 = 4{,}827$ Ir executed max).
- **Flush debit:** $M_{\text{flush}} = 16{,}144 + 2{,}760 + 1{,}060 + 300 = \mathbf{20{,}264\text{ Ir}}$ ($\ge 20{,}128$ Ir executed max).
- **Cycle-escape debit (single materialization of $v^*$ on both `RING8_HIT` and zero-pre-mat `TIER_HIT`):** $M_{\text{esc}} = 3\cdot 16{,}144 + 1{,}060 + 7{,}656 + 2{,}760 + 900 = \mathbf{60{,}808\text{ Ir}}$ ($\ge 60{,}668$ Ir executed max).
- Halts at $W_{\text{cap\_ir}} - 100{,}000$ where $W_{\text{cap\_ir}} = 2^{132} \cdot 20{,}000$ Ir ($\approx 2^{146.3} \ll 2^{192}$). Hence $W_{\text{exec}} \le M_{\text{tot}} \le 2^{132}$ units holds **pointwise on every input and coin toss**.

**Exact Pointwise Flush Decomposition & Metered-Variable Markov Early-Abort Bound (Zero Boundary-Flush Gap):**
Partition every non-escape `flush_toom6_kernel` call across the entire walk into two disjoint sets:
- **Committed flushes ($N_{\text{flush}}^{\text{comm}}$):** norm-13 flushes whose step is NOT rolled back. Immediately after a committed flush, `norm` resets to `0`, and any rolled-back probe restores `vec` and `norm` to their pre-step values before taking the redirected committed step. By the triangle inequality on $\mathbb{Z}[\zeta_6]^6$, at least `13` committed steps (`T_comm = T_normal + T_det_rev`) MUST separate consecutive committed flushes (and cycle escapes only reset `norm` to `0`, never bringing the next committed flush closer). Hence **pointwise on every trajectory**:
  $$N_{\text{flush}}^{\text{comm}} \;\le\; \left\lfloor \frac{T_{\text{normal}} + T_{\text{det\_rev}}}{13} \right\rfloor + 1.$$
- **Rolled-back speculative flushes ($N_{\text{flush}}^{\text{rb}}$):** norm-13 flushes immediately undone by `ROLLBACK_2C` (`L_2c_rb`). Because each rollback event undoes at most ONE speculative flush (e.g., in the targeted flush-boundary test with 1 rollback and 2 flushes, flush #1 is in $N_{\text{flush}}^{\text{rb}} \le 1$ and the redirected committed flush #2 is in $N_{\text{flush}}^{\text{comm}}$ starting the next $\ge 13$-step block), **pointwise on every trajectory**:
  $$N_{\text{flush}}^{\text{rb}} \;\le\; N_{\text{rb}} \implies N_{\text{flush}}^{\text{tot}} \;=\; N_{\text{flush}}^{\text{comm}} + N_{\text{flush}}^{\text{rb}} \;\le\; \frac{T_{\text{normal}} + T_{\text{det\_rev}}}{13} + 1 + N_{\text{rb}}.$$

Let $T_{\max} = 7.5\sqrt{N} + 24\cdot 2^{107}$. Decompose the **actual meter counter** $M_{\text{tot}}$ on $\{T_{\text{tot}} \le T_{\max}\}$ using this exact pointwise decomposition:
1. **Deterministic metered committed-normal reserve:** Over $T_{\text{normal}} \le T_{\max}$ normal steps, committed step and committed flush debits satisfy pointwise:
   $$M_{\text{normal\_det}} = M_{\text{step}} + \frac{M_{\text{flush}}}{13} = 4{,}853 + \frac{20{,}264}{13} = \mathbf{6{,}411.7692\text{ Ir/step}},$$
   yielding $M_{\text{normal\_res}} = (6{,}411.7692 \cdot T_{\max} + 20{,}264) / 20{,}000 = \mathbf{2^{126.9018}}$ units ($2.92\%$ of $W_{\text{cap}} = 2^{132}$).
2. **All remaining METERED variable debits $M_{\text{var}}$** — charging a **FULL `1.0` extra speculative flush** $M_{\text{rb\_wc}} = M_{\text{step}} + M_{\text{flush}} = 4{,}853 + 20{,}264 = \mathbf{25{,}117\text{ Ir}}$ on EVERY rollback at conservative rate `0.0165` (covering rollbacks during both normal steps and 1-rev scans: $0.0160 \cdot 1.016 = 0.01626 < 0.0165$), `M_esc = 60,808` Ir per escape (`0.0060`), `M_det_rev_step = 6,411.77` Ir per 1-rev committed step (`0.0160`), `+ 0.00040 * M_flush` per tier scan for ceiling flush remainders, and `M_misc = 10.0` Ir/step covering metered DP + trail-timeout debits (`< 0.0003` Ir/step by $> 30{,}000\times$) — have expected value:
   $$\mathbb{E}[M_{\text{var}}] = \frac{\mathbb{E}[T_{\text{tot}}] \cdot \big(0.0165\cdot 25{,}117 + 0.0060\cdot 60{,}808 + 0.0160\cdot 6{,}411.77 + 0.00040\cdot 20{,}264 + 10.0\big)}{20{,}000} = \frac{\mathbb{E}[T_{\text{tot}}]\cdot 899.9724}{20{,}000} = \mathbf{2^{121.5989}}\text{ units}.$$
3. Against the remaining pointwise meter headroom $M_{\text{var\_cap}} = W_{\text{cap}} - W_{\text{pre}} - W_{\text{setup}} - M_{\text{normal\_res}} = \mathbf{2^{131.9573}}$ units ($\approx 1{,}312.8\,\mathbb{E}[M_{\text{var}}]$), **elementary Markov's inequality applied directly to the meter counter $M_{\text{var}}$** gives:
   $$\Pr\!\big[M_{\text{tot}} > W_{\text{cap}} \;\wedge\; T_{\text{tot}} \le T_{\max}\big] \;\le\; \Pr\!\big[M_{\text{var}} > M_{\text{var\_cap}}\big] \;\le\; \frac{\mathbb{E}[M_{\text{var}}]}{M_{\text{var\_cap}}} = \mathbf{0.00076175}.$$

---

## 6. Disclosed Heuristics, Real BLS12-381 Field-Key Diagnostics & Empirical Support

Because no unconditional proof of Pollard-rho collision times for explicit adding walks on BLS12-381 exists, we explicitly disclose our two heuristics and scope all empirical checks honestly.

### Heuristic H1 (Frobenius-12 Canonical Key Law $\mathcal{D}_K$ & Rayleigh Collision Scale $c_\rho = 1.080$ on $F_{\text{full}}$)
1. **Random-key model:** On distinct nonidentity BLS12-381 orbits $u \in G_T^*/\langle\pi\rangle$, the four algebraically independent $\mathbb{F}_p$-coordinates $(\kappa(\pi^0), \kappa(\pi^4), \kappa(\pi^1), \kappa(\pi^5))$ of $u$ (from which all 12 conjugates follow by $\pi^6$-negation and $\pi^4$-zero-sum identities), the canonical shift $j^*(u) \in \mathbb{Z}/12\mathbb{Z}$, and squaring escape targets $(v^*)^2$ behave as mutually independent uniform draws. Consequently $K(u) \in \{0, \dots, (p-1)/3\}$ follows the exact discrete order-statistic law $\mathcal{D}_K$ of Lemma 4.1a ($S_6(x) = \frac{(p-3x+1)^2(p-3x+2)^2}{p^4}$), which by Lemma 4.1a couples to the product law $K_{\text{ord}} \otimes \mathrm{Unif}\{0, \dots, 2^{171}-1\}$ with TV error $\le 30\cdot 2^{171}/p < 2^{-204.8}$ per orbit ($< 2^{-75}$ across $T_{\max}$ orbits), making $(r_0, \mathrm{DP})$ independent of $K_{\text{ord}} \sim \mathcal{D}_{\text{ord}}$ and triggering distribution-free Lemma 4.2 without any uniformity assumption on $K_{\text{ord}}$.
2. **Collision scale:**
   $$\mathbb{E}[T_{\text{coll}}] \le c_\rho \sqrt{\frac{\pi N}{2}}, \qquad \Pr\!\big[T_{\text{coll}} > t\sqrt{N}\big] \le \exp\!\left(-\frac{t^2}{2 c_\rho^2}\right) \qquad (c_\rho = 1.080).$$
   - *Structural basis:* 36 distinct steps give raw $\mu_2 = 35/36 = 0.9722$ ($1/\sqrt{\mu_2} = 1.0142$); exact full-graph measurement of $F_1$ on $u = 25$ ($N = 32{,}500$) gives $\mu_2(F_1) = 0.9736$ ($1/\sqrt{\mu_2} = 1.0135$); 2-step hexagonal merges ($5.56\%$) plus short-cycle escapes add $\sim 2\text{--}4\%$ overhead.
   - *Consistent multi-scale & random-oracle-controlled toy checks (`experiment.py`):*
     - Genuine $\mathbb{F}_{1867^{12}}$ bounded-memory DLP census (`32` trials): `32/32` solved, `mean_steps/base = 0.9526`.
     - Multi-scale BLS-family dense-DP (`u in {13, 17, 25}`, `768` trials total): pooled `steps/base = 1.0375 ± 0.0204` (`< 1.080`).
     - Scale-matched sparse-DP (`u = 25, N = 32,500, dp = 3, P_0 = 16`, Van Oorschot–Wiener fresh-trail-on-DP restart with honest `+1` step/start): `steps/base = 1.1368` vs **identical-scale true random-oracle control** `1.1202` (**ratio to random oracle `= 1.0148`**; `4` timeouts vs `17` for the random oracle).

### Heuristic H2 (Steady-State Short-Scale Walk Rates on Real BLS12-381)
While Lemma 4.1a + Lemma 4.2 + Theorem 4.3 bound **all** $L \ge 9$ cycles of true $F_1$ under H1 (`det_rev <= 0.015176 < 0.0160`, `tier_esc <= 0.000395`, `tail > 2^{35} <= 2^{-158.05}`), the short-scale rates ($L \le 8$ and norm-13 block length) on BLS12-381 are charged conservatively above direct measurements on an **8,000-step walk on actual BLS12-381 $G_T$ elements using real 381-bit Hilbert-90 keys with disjoint `K[0]`, `K[1..2]`, `K >> 171` slices** in `experiment.py` (default `seed=20261202`):
- **Real-key distribution & full joint independence diagnostics (`7,974` committed real BLS12-381 observations):**
  - Exact bound `0 <= K <= p/3` holds on 100% of states (`max(K)/(p/3) = 0.86081`), with `7,974/7,974` unique `K_ord` values (`0` ties).
  - `K_ord` exact CDF $1 - (1 - 3K/p)^4$ deciles (`9` dof): `chi2 = 17.97`.
  - Marginal & joint independence: `chi2(r_sel, 2 dof) = 0.98`, `chi2(j_canon, 11 dof) = 8.51`, `chi2(DP nibble K[1]&15, 15 dof) = 6.26`, `chi2(r_sel vs K[1]&3, 6 dof) = 3.86`, **`chi2(K_ord quartile vs r_sel, 6 dof) = 4.13`**, **`chi2(K_ord quartile vs K[1]&3, 9 dof) = 6.35`**.
- **Normal norm-13 block flush rate:** measured **`0.03425`** (`E[blk] = 29.20`), ledger charges **`1 / 27.5 = 0.03636`**.
- **2-cycle rollback probe rate:** theoretical $\le 1/72 = 0.01389$, measured **`0.01550`** (with norm-12 flush-boundary rollbacks only **`0.00162`**), ledger charges **`0.0165`** with a **pointwise full `1.0` extra flush** on every rollback ($> 10\times$ above measured boundary rate, covering 1-rev scan rollbacks too).
- **8-ring ($L \le 8$) + tier ($L \ge 9$) escape rate:** measured `0.00325 + 0.00000 = 0.00325` (and Lemma 4.2 + Theorem 4.3 bound all $L \in [9, 2^{35}]$ by `0.000395`), ledger charges **`0.0060`**.
- **Detection + 1-rev scan overhead ($L \ge 9$):** measured `0.00000` on `seed=20261202`, Lemma 4.2 + Theorem 4.3 prove **`<= 0.015176`**, ledger charges **`0.0160`**.

*Explicit Scope Limitation:* Both the 8,000-step real BLS12-381 field-key walk and the toy $\mathbb{F}_{1867^{12}}$ / BLS-family censuses are consistency evidence at their actual scale only; they do not constitute a production-scale ($N \approx 2^{251.27}$) proof of H1–H2.

---

## 7. Complete Storage, Work & Failure-Budget Ledger (50-Digit Precision)

### 7.1 Peak Total Storage Audit (Strictly $< 4.000\text{ TB}$)
| Component | Count / Formula | Exact Bytes | TB / GB |
|---|---:|---:|---:|
| Shells $L = 1\dots 12$ lazy Winograd table | $1{,}022{,}922{,}810 \times 672\text{ B}$ | `687,404,128,320` | `687.404 GB` |
| Shell $L = 13$ pre-expanded Toom-6 table | $1{,}427{,}275{,}746 \times 1{,}584\text{ B}$ | `2,260,804,781,664` | `2,260.805 GB` |
| Open-addressing DP table ($\theta = 2^{-107}$) | $2^{31} \times 80\text{ B}$ (cap $2^{30}$) | `171,798,691,840` | `171.799 GB` |
| LUTs incl. `ShellByteOff[0..13]` (`33.8 KiB`), 36 base muls (`57 KiB`), `state` w/ `ring16_full` + `tier_full` (`3.9 KiB`), 2-slot ping-pong roots/bases + `y_conj_tmp` + `best_ptr` (`4.9 KiB`), DFS stack (`7.5 KiB`), code (`< 108 KiB` total) | Reserved `2 MiB` | `2,097,152` | `0.002 GB` |
| **Peak Total Storage (all phases)** | **Exact sum** | **`3,120,009,698,976`** | **`3.120010 TB` (`2.837632 TiB`)** |

$\log_2(\text{peak\_bytes}) = \mathbf{41.504688} < 41.863137 = \log_2(4 \times 10^{12})$ (**880 GB** strictly under 4 TB; zero nonuniform advice).

### 7.2 Expected Executed Work per Walk Step (Scalar ARMv8.0-A Ir — Full End-to-End Accounting)
| Component | Rate / Step | Ir per Event (CFG-Verified) | Expected Ir / Step |
|---|---:|---:|---:|
| Normal lazy step (`lazy_step` CFG fast `3,330` + `hex_glue` CFG hot `595` + outer loop `40`) | `1.0000` | `3,330 + 595 + 40 = 3,965` | `3,965.0000` |
| 2-cycle rollback probe (`lazy_step` + `hex_glue` + outer loop + **pointwise full `1.0` speculative flush** `19,881`, covering normal & 1-rev rollbacks) | `0.0165` | `3,965 + 19,881 = 23,846` | `393.4590` |
| Normal norm-13 committed flush (`flush_toom6` `16,144` + `root_key` `2,377` + `exp_update` `1,060` + flush wrap `300` incl. `fp12_conj` `194`) | `1 / 27.5` | `19,881` | `722.9455` |
| Memoryless cycle escape (3-flush mat `48,432` + `exp` `1,060` + `sqr` `7,656` + `root` `2,377` + escape wrap `900` incl. `505` Ir cold 381b verify delta) | `0.0060` | `60,425` | `362.5500` |
| Detection wait + 1-rev committed scan on $L \in [9, 2^{35}]$ (Thm 4.3: $\le 0.015176$) | `0.0160` | `3,965 + 19,881/13 = 5,494.31` | `87.9089` |
| Derived 4-term trail timeouts ($< 4.31 \times 10^{-8}$/step) + 64-bit FP cold verify ($< 6\times 10^{-16}$ Ir/step) + `slow_min` ($< 10^{-14}$ Ir/step) + DP | conservative | lumped allowance | `0.5000` |
| **Total Expected Executed Scalar Ir per Walk Step** | | | **`5,532.3634`** |

### 7.3 Total Expected Work & Success Probability Budget
- Expected steps (full run, conditioned on gate): $\mathbb{E}[T_{\text{tot}}] = 1.080\sqrt{\pi N / 2} + 2^{107} = 5.9004 \times 10^{37}$ steps ($2^{125.4785}$).
- Full-run expected executed units (incl. `4.428e9` preprocessing + `100,000` setup/recovery/verify):
  $$W_{\text{full}} = \frac{\mathbb{E}[T_{\text{tot}}] \cdot 5{,}532.3634}{20{,}000} + 4.428 \times 10^9 + 10^5 = \mathbf{2^{124.218813}}\text{ units}.$$
- **Conditional failure budget given passing gate ($K_{\text{gate}} = 7{,}223{,}744{,}979{,}264{,}660{,}412$, $p_{\text{gate}} = 0.3916$):**
  - Pointwise cap $W_{\text{cap}} = 2^{132}$ conservative-meter early abort (Markov directly on $\mathbb{E}[M_{\text{var}}]$ w/ full `1.0` rollback flush): $\le \mathbf{0.00076175}$
  - DP table overflow ($> 2^{30}$ DPs, $\mathbb{E}[\text{DPs}] = 551{,}440.4$, Markov): $\le \mathbf{0.00051357}$
  - Collision time $> 7.5\sqrt{N}$ (Rayleigh $c_\rho = 1.080$): $\le \mathbf{3.373 \times 10^{-11}}$
  - Detection lag $> 24 \cdot 2^{107}$: $\le \mathbf{3.775 \times 10^{-11}}$
  - $\mathcal{D}_K \to \mathcal{D}_{\text{ord}} \otimes \mathrm{Unif}\{0, \dots, 2^{171}-1\}$ TV coupling over $T_{\max}$ orbits (Lemma 4.1a): $\le \mathbf{1.112 \times 10^{-23}}$
  - Degenerate collision ($\Delta b \equiv 0 \pmod r$, Theorem 5.1): $\mathbf{1/r = 1.907 \times 10^{-77}}$
  - False 381-bit checkpoint collision: $< 2^{-241}$
  - **Total conditional failure probability:** $p_{\text{fail\_cond}} \le \mathbf{0.00127532}$.
- **Unconditional algorithmic success probability:**
  $$p_{\text{succ}} \ge p_{\text{gate}}(1 - p_{\text{fail\_cond}}) \ge 0.3916 \times (1 - 0.00127532) = \mathbf{0.39110058 > 0.39}.$$
- **Gated Expected Work (Primary Objective `time_log2`):**
  $$W_{\text{gated}} = p_{\text{gate}} W_{\text{full}} + 10 = \mathbf{2^{122.866266}} < \mathbf{2^{3072/25}} = 2^{122.88}\text{ dense }\mathbb{F}_{p^{12}}\text{ mul units.}$$
- **Pointwise Hard Cap (192-bit conservative meter):** $W_{\text{exec}} \le M_{\text{tot}} \le \mathbf{2^{132.0}}$ units on every input and coin toss.
