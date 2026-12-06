# `flat64-decoupled-5w`: Zero-Heuristic Decoupled Flat 64-Bit 5-Window LDEC Attack on NIST P-256 ECDLP

## 1. Statement of Target, Accounting, & Main Theorem

**Target (`tracks/p256-ecdlp/target-profile.json`)**: NIST P-256 (`secp256r1`, SEC 2 v2.0 Sec. 2.4.2) over $\mathbb{F}_p$,
$$p = 2^{256} - 2^{224} + 2^{192} + 2^{96} - 1, \qquad E/\mathbb{F}_p:\; y^2 = x^3 - 3x + b,$$
prime group order $r = |E(\mathbb{F}_p)| = \texttt{0xffffffff00000000ffffffffffffffffbce6faada7179e84f3b9cac2fc632551}$, cofactor $1$, fixed generator $P = (G_x, G_y)$. Given only $Q = [x]P$ for uniform $x \in \{0, \dots, r-1\}$ (including $Q = \mathcal{O} \mapsto x = 0$) and fresh independent algorithm coins, output $x$.

**Accounting (`tracks/classical-group-work-v2.json`)**: Every retired scalar AArch64 instruction across all $N_{\text{tot}} = N_H + N_G = 2^{72} + 2^{63}$ processors (preprocessing, Phase-0 mining/sort/scan/collect/Sidon, 5-window table builds on `G`, `15.0 EiB` `DC ZVA` on `H`, batched arithmetic, 8-`Y` cohort pipelining, 2-hop routing, bounded-FIFO polls/`wfe`, linear probing, partial drains, distributed quiescence/global-stop barriers, resolution, $[x]P = Q$, rejection sampling, failure continuations) is charged once in full and divided by $C = 1{,}000$ insts/unit, with zero nonuniform advice and zero multi-target amortization.

**Main Theorem (Exact Certified Bound)**: On the decoupled flat 64-bit cluster of `machine.md` ($N_G = 2^{63}$ generator nodes + $N_H = 2^{72}$ home/relay nodes; scalar ARMv8.7-A `+ls64+lse+rng`, 256B `DC ZVA`, idealized uniform 64-bit `mrs Xd, rndr` coin oracle, local-port transition-only `WFE` wakeups with zero external barrier hardware, private flat 64-bit RAM $\le 2^{63.859604}\text{ B}$/`G`-node and $\le 2^{63.907149}\text{ B}$/`H`-node [both $< 2^{64}\text{ B}$] incl. `23,040 B` 1-pkt FIFOs across 5 channels, zero custom bridge/remote atomics), `flat64-decoupled-5w` satisfies:

1. **Algorithmic Success (Zero Heuristics)**: Over uniform $Q = [x]P$ and fresh independent coins,
   $$\Pr[\text{output} = x] \;\ge\; p_{\text{gate}} \cdot \mathrm{lo}_{\text{run}} \;\ge\; 0.39,$$
   with `6`-inst constant-time gate $p_{\text{gate}} = K_{\text{gate}}/2^{128} \le 0.390007024146768$ ($K_{\text{gate}} = 132712513292453553252056832384554982197$) and $\mathrm{lo}_{\text{run}} \ge 0.999981989691640$.
2. **Expected Classical Work (Exact Pure-`Fraction` Certificate in `ledger.py`)**:
   $$W_{\text{total}} \;\le\; 2^{124.582562523732831} \quad \Bigl(\text{exact reduced rational } \frac{124582562523732831}{1000000000000000}\Bigr)$$
   target-group-operation equivalents (`E_total_insts <= 2^{134.548347}`, `E_run <= 2^{135.906775}` insts = `540.4032` effective insts/inc; preprocessing $\le 2^{119.087816}$ units included; cluster RAM $\le 2^{135.909873}\text{ B}$; every-run deterministic worst case $\le 2^{132.455038}$ units; `no-LS64` sensitivity `124.771919610502939`, `+75.17` insts/inc).

**Why Decoupled `G`+`H` + 5-Window + `F_448` + Batched `fwd`/`bwd` Saves `66.84 mbit` Below `flat64-cohort-v11-ca2` (`124.649404`) on the Exact Same Flat-64 Machine Model**:
1. **Decoupling `G` ($2^{63}$) from `H` ($2^{72}$)** gives each `G`-node `14.50 EiB` exclusively for **5-window** `(52,51,51,51,51)`/`(52,51,51,51,52)` tables ($P_X = 4$ pairs = $M_X = 8$ points) while each `H`-node gets `15.00 EiB` (`15 * 2^{54}` buckets) exclusively for `HH_TABLE`. Table construction runs on $512\times$ fewer nodes (`tbl_build` drops from `3.165` to `0.275` insts/inc), Hop-1 partial drain runs on $512\times$ fewer nodes, `P_GLOBAL` drops $3.5\times$ (`16.78M` vs `58.72M` pairs → `phase0` drops to `0.111` insts/inc), and `G` has zero incoming data RX ports (`tx_col_sched_p256` shrinks from `20` to `4` insns).
2. **2-pair-packed 5-window `tau0`** packs two pairs `(qA, qB)` into one 64B `ld64b` row (`1.50 EiB` total on `G`), cutting `fwd_pair_p256` from `86.4` to `73.38` insts/inc.
3. **5-window `c1`/`comb` + Single-`LD64B` `F_448` Exact 192-Bit `TP`** replaces 6-window lookups and 2-`LD64B` 8-word `alpha` tables with 5 windows + one 7-limb `F_448(2*yY_std)` `ld64b`, tightening the deterministic LDEC error envelope from `[-21, +9]` (`30` residues) to **`[-19, +9]` (`28` residues, $\eta_{\text{guard}} \le 0.000213624$)**, shrinking `YPrep` from `640 B` to `384 B` (pipelined 8 `Y`s per `48`-line `PORT_YPIPE` packet), and cutting `bwd_pair_p256` to `416.28` insts/inc.
4. **Batched `n_Y = B_Y = 16,384` outer loops inside `fwd_pair_p256` and `bwd_pair_p256`** amortize prologues, epilogues, and host dispatch over `131,072` incidences (`per_Y_per_inc = 4.12` insts/inc).

---

## 2. Algorithm Architecture, Phase-0 Mining, & Deadlock-Free Distributed Protocol

### 2.1 Zero-Failure Identity Check & Constant-Time Ideal-`RNDR` Gate (`gate_p256`)

1. Decode $Q$ (`<= 250` insts). If $Q = \mathcal{O}$, output $x = 0$ immediately (probability $1$).
2. For $Q \neq \mathcal{O}$, run the `6`-instruction constant-time gate `gate_p256(K_lo, K_hi)` drawing two fresh uniform 64-bit words via `mrs Xd, rndr` (`machine.md` Sec. 2): open iff $U_{128} < K_{\text{gate}}$ ($p_{\text{gate}} = K_{\text{gate}}/2^{128}$ exact). Otherwise halt (`<= 256` insts total).

### 2.2 Cluster Geometry, Full 129-Bit Lossless Metadata + 174-Bit Key, & Disjoint Pools

- **Cluster**: $N_G = 2^{63}$ (`2^{27} x 2^{36}`) `G`-nodes and $N_H = 2^{72}$ (`2^{36} x 2^{36}`) `H`-nodes sharing $2^{36}$ columns.
- **Cohorts & Pools**: $K_{\text{coh}} = 2{,}048$ `G`-nodes/cohort $\Rightarrow N_{\text{coh}} = 2^{52}$ independent `Y`-cohorts partitioned into $N_{\text{pools}} = 2{,}048$ disjoint `X`-pools ($2^{41}$ cohorts/pool). Each `G`-node owns $P_X = 4$ mined-delta pairs ($M_X = 8$ points) $\Rightarrow P_{\text{pool}} = 8{,}192$ pairs/pool, $P_{\text{global}} = 16{,}777{,}216$ globally distinct endpoint-disjoint pairs ($33{,}554{,}432$ points).
- **Exact 32-Byte Record Packing (Zero Missing Leaf-ID Bits & Full 174-Bit Key)**:
  - *Hop 1 (`G(g_row, g_col) -> H(d0, g_col)`)*: `d0 = L[191:156]` (36b) is implicit in the `H`-row destination; `g_row` (27b) is carried in `PORT_COL.RX_PEER`. The 32B packet stores `w0 = L1` (`L[127:64]`, 64b), `w1 = (d1 << 28) | (L0_tag << 18) | meta_lo` (36b `d1` + 10b `L0_tag` + 18b `meta_lo` containing `(x_idx << 1) | sign` in bits `[3:0]`), `w2 = (y_step[35:0] << 28) | L2_lo` (36b `y_step_lo` + 28b `L[155:128]`), `w3 = (1 << 63) | (y_step[62:36] << 36) | g_col` (1b occupied sentinel + 27b `y_step_hi` + 36b `g_col`).
  - *Relay (`H(d0, g_col) -> H(d0, d1)`)*: `relay1_block_p256` extracts `d1 = w1 >> 28` to select the Hop-2 staging buffer and swaps `d1` (now implicit in the home column!) with `g_row` (`RX_PEER`) via `bfi x9, x21, #28, #36`.
  - *At Home `H(d0, d1)` in `HH_TABLE`*: Every 32B slot carries the complete `102`-bit stored key (`+ 36b d0 + 36b d1 = 174`-bit exact key) AND the complete **129-bit lossless leaf ID** (`g_col[36b]`, `g_row[27b]`, `x_idx[3b]`, `sign[1b]`, `y_step[63b]`, with $Y_{\text{tot,full}} = 7.645 \times 10^{18} < 2^{63}$!) plus occupied sentinel `w3[63] = 1`.

### 2.3 Phase-0 Mining on the $2^{72}$ `H`-Mesh & Deterministic Sidon Filter

Phase-0 executes on the $N_H = 2^{72}$ `H`-nodes to find $P_{\text{global}} = 16{,}777{,}216$ globally endpoint-disjoint Sidon-clean mined pairs $(X_1, X_2)$ with $0 < d^* := ((x(X_2) - x(X_1)) \cdot 2^{64}) \bmod p < 2^{58}$:

1. **Pairwise-independent chains**: Each `H`-node runs $2^{21} = 1{,}024 \times 2{,}048$ chains of length $L_0 = 2^{20}$ (`P0_BY = 2,048` batched `ychain_batch_p256`, `L_0 - 1` calls; $N_{\text{pts}} = 2^{113}$ points across $C_0 = 2^{93}$ chains). Per-chain init (`2*256*(2,100+2,400) + 5,000 = 2,309,000` insts) covers `[a_c]P, [s_c]P` + batched affine conversion + rejection ($T_{\text{rej}} = 16$).
2. **2-hop routing, partial drain, & quiescence**: Compute canonical $z = \mathrm{MontMul}(x_{\text{mont}}, 2^{64} \bmod p) \in [0, p)$ (`gfp_mul_p256`, `115` insts), pack 64B `(z[183:0], chain_id[93b], step_t[20b])`, route on `z[255:184]` into `PHASE0_BUF` (`P0_RECV_CAP = 2^{45}` 64B recs = $16\times$ mean $2^{41}$; excess dropped).
3. **8-pass bin-ID radix sort + strictly linear exact-size-2 local-swap scan ($\le 450 \cdot n_{\text{recv}}$ on EVERY path)**: Sort on `bin_id := z[183:58]` only (`<= 400 n_recv`), then make one linear pass (`<= 50 n_recv`): emit `0` pairs from any bin with `run_len != 2`; for `run_len == 2`, compare `z[57:0]`, skip equal-`x` or same-chain pairs, else order `lo0 < lo1` so $d^* = \mathrm{lo}_1 - \mathrm{lo}_0 \in (0, 2^{58})$.
4. **Bounded $P_{\text{take}}$-tree collect, deterministic 2-pass radix-sort Sidon filter (`<= 2^{70}` WC), & broadcast**: Collect the first $P_{\text{take}} = P_{\text{global}} + 2^{20} = 17{,}825{,}792$ chain-disjoint pairs, resolve their discrete logs $a_u \in \mathbb{F}_r$, run the deterministic 2-pass radix-sort Sidon filter removing every pair participating in any relation $a_i \pm a_j \equiv \pm a_k \pm a_\ell \pmod r$ (incl. $3 a_u \equiv \pm a_v$ and $a_u \equiv 0$), take the first $P_{\text{global}}$ survivors, and broadcast to all `G`-nodes.

**Lemma 1 (Exact Unconditional Phase-0 Success Bound)**: With $B_0 = \lceil p/2^{58}\rceil$, $q_{0,\text{lb}} = \frac{1}{B_0} - \frac{2}{r B_0} - \frac{2}{r}$, $q_{0,\text{ub}} = 2 \cdot 2^{58}/r$, and $M_0 = \binom{C_0}{2} L_0^2$:
- $\mu_{0,\text{lb}} = M_0 q_{0,\text{lb}} \approx 1.342 \times 10^8 > P_{\text{take}} + 2^{18} + 2 = 18{,}087{,}938$ ($7.4\times$ surplus); Chebyshev gives $\delta_{\text{p0,count}} \le 1.9905 \times 10^{-8}$.
- Chain-reuse event $\{W_{\text{reuse}} \ge 1\}$: $\delta_{\text{p0,reuse}} \le 2.9104 \times 10^{-11}$.
- `P0_RECV_CAP = 2^{45}` overflow: $\delta_{\text{p0,recv}} \le 4.7516 \times 10^{-12}$.
- Heavy-bin $\ge 3$ exclusion $\{T_{\text{bin}\ge 3} \ge 1\}$: $\delta_{\text{p0,bin3}} \le 4.6530 \times 10^{-18}$.
- Unconditional pre-selection Sidon filter across all 8 $(m, k)$ topologies (masked 2nd moment $\tilde{N}_{\text{bad,C}} = N_{\text{bad,C}} \mathbf{1}_{W_{\text{reuse}}=0}$ + Markov on the 7 remaining topologies, identical to `flat64-cohort-v11` Lemma 1(5)): $\delta_{\text{p0,sidon}} \le 1.0942 \times 10^{-11}$.
- Bounded rejection ($T_{\text{rej}} = 16$): $\delta_{\text{p0,rej}} < 10^{-100}$.
- Union bound: $\delta_{\text{phase0}} \le 1.9949 \times 10^{-8}$. $\square$

### 2.4 Startup Zeroing, 5-Window Table Build on `G`, & Main Execution Loop

1. **Zero `HH_TABLE` on `H` (`zero_zva_256`)**: Every `H`-node zeroes `15.0 EiB` (`15 * 2^{54}` buckets) via 64x-unrolled 256B `DC ZVA` (`130` insts/`16 KiB`) and initializes `HOP2_PTRS`; every `G`-node initializes `HOP1_PTRS`.
2. **5-Window Flat Tables on `G` (`tbld_tau0_2pair_p256`, `tbld_c1_p256`, `tbld_comb_p256`)**: Each of the $N_G = 2^{63}$ `G`-nodes builds `2` 2-pair-packed `tau0` tables (`32` insts/row) + `8` `c1` tables (`8` insts/row) of `(52,51,51,51,51)` ($3\cdot 2^{52}$ rows) + `8` `comb` tables (`22` insts/row) of `(52,51,51,51,52)` ($7\cdot 2^{51}$ rows, 52-bit Win 4 absorbing `MontSqr` carry), totaling `14.50 EiB` (`tbl_build = 0.2749` insts/inc).
3. **Sequential Group Stopping ($G_{\text{grp}} = 1{,}024$) & Single-Segment Strided-Lane $Y$-Chain Schedule ($B_Y = 16{,}384$, $L_{\text{seg}} = 2^{22} = 256 B_Y$)**:
   Each `G`-cohort runs $N_{\text{seg,grp}} = 1{,}780{,}000{,}000$ independent re-seeded segments of length $L_{\text{seg}} = 2^{22} = 256 B_Y$ (**strictly segment-local batching**, preserving Sec. 5.4 $S_c$-independence). Using complete RCB Alg 4/6 (`rcb_dbl_wc = 2,100`, `rcb_add_wc = 2,400`), the cohort leader generates all $L_{\text{seg}} = 2^{22}$ points inside `SCRATCH_CODE` (`lanes`: `1 MiB`, `steps`: `1 MiB`, `ychain scr`: `64*16,384 + 128 = 1 MiB + 128 B`, `yprep` batch: `6 MiB`, `PQ_buf`: `4 MiB`, total `13.02 MiB << 256 MiB`) in 4 costed steps (`seg_init_wc = 18,086,225` insts, zero `LS64`):
   - *Step 1*: Fresh $(b_c, c_c, s_c)$ ($T_{\text{rej}} = 16$, archive to `SEED_ARCHIVE`), 3 RCB scalar mults + 1 add (`3,460,400` insts).
   - *Step 2*: 14 RCB doublings $S_1, \dots, S_{14}$ + 16-pt Montgomery batch affine conversion (`71,270` insts).
   - *Step 3*: 14-round binary-tree expansion of Batch 0 via assembled `ychain_batch_p256` (`m_k = 2^k`, $\sum m_k = 16{,}383$; `14,456,219` insts).
   - *Step 4*: Fill `steps[0..16383] = S_{14}` (`98,336` insts); emit Batch 0 directly and invoke `ychain_batch_p256(B_Y = 16,384)` `255` times (`BATCHES_PER_SEG - 1`). Leader runs `yprep_p256` (`<= 2,937` WC, `384 B`/Y) and injects `2,048` 8-`Y` (`48`-line) packets per batch via `ypipe_tx_batch_p256` $\to$ `y_pipe_batch_p256`.
   - For each batch of $B_Y = 16{,}384$ `Y`s, every `G`-node draws fresh blind $r_{1,c,b} \in \mathbb{F}_p^*$ ($T_{\text{rej}} = 16$) and invokes **batched** `fwd_pair_p256(n_Y = B_Y)`, one `gfp_inv_p256`, and **batched** `bwd_pair_p256(n_Y = B_Y)` ($262{,}144$ leaves), flushing 128-rec Hop-1 blocks via `tx_col_sched_p256` (`4`-inst wrapper on `G`!).
4. **End-of-Group Decoupled Distributed Quiescence, Partial Drain, & 2D Global Stop**:
   - While `G`-nodes generate group `g`, every `H`-node executes `bar_quiesce_axis_p256(ctx, 0, col_tree)` (its Pass-1 `bar_recv`/`bar_send` continuously services `PORT_ROW.RX` via `home_block_p256` and `PORT_COL.RX` via `relay1_block_p256`, sleeping in `wfe` when idle!). When `G`-nodes finish group `g`, they call `bar_quiesce_axis_p256(ctx, 5, col_tree)` (`bar_drain_tx_g_p256` + Pass 1 + Pass 2 on `col_tree`), completing Sub-barrier 1.
   - *Sub-phase 1 (Hop-1 Drain)*: `G`-nodes drain their $2^{36}$ `HOP1_STAGE` buffers via `drain_tx_col_sched_p256` $\to$ `drain_tx_var_p256` (`<= 475` WC, zero stale tail) then call `bar_quiesce_axis_p256(ctx, 5, col_tree)`; `H`-nodes run `bar_quiesce_axis_p256(ctx, 1, col_tree)` servicing `drain_relay1_var_p256` (`<= 1,238` WC) and `home_block_p256`.
   - *Sub-barrier 2B, Sub-phase 2 (Hop-2 Drain), & Sub-barrier 3A (`H`-nodes only)*: `bar_quiesce_axis(2, row_tree)` $\to$ `drain_tx_row_sched_p256` (`drain_home_var_p256`, `<= 1,113` hot WC) $\to$ `bar_quiesce_axis(3, row_tree)`.
   - *Sub-barrier 3B (Resolution & 2D Global Stop)*: Resolve `CAND_BUF` (`CAND_CAP = 2^{42}` on `H`, `REQ_CAP_G = 2^{48}` on `G`), check $[x]P \stackrel{?}{=} Q$, run `row_found = bar_tree_pass(4, row_tree, local_found)` on `H` then `global_stop = bar_tree_pass(4, col_tree, row_found_or_0)` across all `H`+`G` in each column, and halt if `global_stop == 1`.

### 2.5 Five-Level Deadlock-Free Schedule, Call-Stack Depth, & Packet-Event Charging

**Theorem 0B (Deadlock-Freedom, Quiescence, Stack Depth, & Packet-Event Charging)**:
1. **Strict Acyclic 5-Level Hierarchy**: `L0 (Home/Sink on H) < L1 (PORT_ROW on H) < L2 (PORT_COL G->H) < L3 (PORT_YPIPE G->G) < L4 (PORT_BAR_COL / PORT_BAR_ROW)`. Every waiting kernel drains all active lower-level RX ports before `wfe`. Since `G` has zero incoming data RX ports and `H` never injects on `PORT_COL.TX` during the main search, the dependency graph is strictly acyclic across all $2^{72} + 2^{63}$ nodes.
2. **Exact Distributed 2-Pass Axis Quiescence (`bar_quiesce_axis_p256`)**: Identical 4-step proof (TX drain $\to$ Pass 1 $\to$ 1-shot RX drain on `H` $\to$ Pass 2 ignoring quiesced channel) prevents all fixed/variable frame mixing.
3. **Finite Call-Stack Depth**: Max `G`-node stack is **`416 B`** (`ychain_batch` `80` $\to$ `gfp_inv` `288` $\to$ `gfp_sqr` `48`; main emit chain `bwd_pair` `320` $\to$ `tx_col_sched` `0` $\to$ `block_tx_128` `0` = `320 B`). Max `H`-node stack is **`512 B`** (`bar_quiesce_axis` `48` $\to$ `bar_tree_pass` `80` $\to$ `bar_send` `64` $\to$ `drain_relay1_var` `112+48=160` $\to$ `tx_row_sched` `48` $\to$ `home_block` `112`). Both are `< 1 KiB`, audited statically in `experiment.py`.
4. **ARMv8 Event-Register Invariant & Exact Charging**: $W(t) + E(t) \le T(t)$ identically. Every poll/WFE/dispatch is charged via parsed worst-case constants: `wfe_iter_wc = 9`, `rx_row_disp_wc = 7`, `rx_col_disp_wc = 9`, `txc_wrap = 4`, `txr_wrap = 18`, `ypipe_tx_pkt_wc = 163`, `ypipe_pkt_wc = 217` (per 8 `Y`s), `bar_grp_per_h = 3,176` (`+180` in `no-LS64`), `bar_grp_per_g = 1,504` (`+90` in `no-LS64`). $\square$

---

## 3. Exact Arithmetic, 5-Window Affine-Hashed LDEC, & Single-`LD64B` `F_448`

### 3.1 Lemma 0 (Canonicalization & Closed Lazy `[0, R)` Range Invariants)

Let $R = 2^{256} = p + \epsilon$ ($\epsilon = 2^{224} - 2^{192} - 2^{96} + 1 < 2^{224}$).
1. `gfp_mul_p256` (`115` insts), `gfp_sqr_p256` (`93` insts), `gfp_inv_p256` (entry-canonicalizing `[0, R) -> [0, p)`), `gfp_sub_mod_p`, `gfp_add_mod_p_canon`, `gfp_shl64_mod_p`, `ychain_batch_p256`, `yprep_p256`, `tbld_tau0_2pair_p256`, and `tbld_comb_p256` are strictly canonical `[0, p)`.
2. `fwd_pair_p256` sums 6 canonical `[0, p)` values per pair (`sigma_1*t^2` + 5 `tau0` windows $\Rightarrow c \le 5$, $S_{\text{fold}} < R + 5\epsilon < 2p$), closing `[0, R)` via 1-shot `b.cc` `sub p`. In `bwd_pair_p256`, branchless `MontSqr` produces $w_{\text{raw}} = w_{\text{lo}} + c\cdot 2^{256}$ ($c \in \{0, 1\}$), absorbed cleanly into 52-bit `comb` Win 4 via `extr x15, x30, x27, #13`. All 5-window splits and `[-19, +9]` LDEC bounds hold deterministically on `[0, R)`.

### 3.2 Single-`LD64B` `F_448` Exact 192-Bit Truncated Product & `[-19, +9]` Error Envelope

For $c = (2 y_{Y,\text{std}}) \bmod p \in [0, p)$, `yprep_p256` computes the exact 448-bit reciprocal
$$F_{448}(c) \;:=\; \Bigl\lfloor \frac{c \cdot 2^{448}}{p} \Bigr\rfloor \;=\; \sum_{j=0}^{6} f_j 2^{64j}, \qquad f_j \in [0, 2^{64}),$$
from two calls to `yprep_frac256_p256`: $q_{\text{hi}} = \lfloor c \cdot 2^{256}/p\rfloor$ gives $(f_3, f_4, f_5, f_6)$ and $q_{\text{lo}} = \lfloor ((c \cdot 2^{256}) \bmod p) \cdot 2^{256}/p\rfloor$ gives $(f_0, f_1, f_2) = q_{\text{lo}}[255:64]$ (which simultaneously equals `carry_fold[1]`!). Because $F_{448}$ fits in `7` 64-bit limbs (`(f_0..f_6, 0)`), `bwd_pair_p256` loads the entire reciprocal in **one `ld64b x0, [x19]`**.

For any $u = \sum_{k=0}^{3} u_k 2^{64k} + c_{\text{in}} 2^{256}$ ($c_{\text{in}} \in \{0..4\}$ from summing 5 `comb` windows in $[0, p)$):
$$T_{\text{real}} \;\equiv\; \frac{2^{192} (c u \bmod p)}{p} \;\equiv\; \frac{c_{\text{in}} (c 2^{256} \bmod p) 2^{192}}{p} + \sum_{k=0}^{3} u_k \cdot \frac{c \cdot 2^{192 + 64k}}{p} \pmod{2^{192}}.$$
Since $c \cdot 2^{192 + 64k} / p = F_{448}(c) \cdot 2^{64k - 256} + \rho_k$ with $\rho_k \in [0, 2^{64k - 256})$:
- For each limb $u_k$ ($k \in \{0..3\}$), `bwd_pair_p256` computes the exact 192-bit sum $\sum_{m=0}^{2} \lfloor u_k f_{3-k+m} / 2^{64} \rfloor 2^{64m} + (u_k f_{4-k+m} \bmod 2^{64}) 2^{64m} \pmod{2^{192}}$ (`12` insts/limb). Relative to $u_k \cdot (c \cdot 2^{192+64k}/p) \bmod 2^{192}$, each limb drops:
  1. The sub-unit fractional tail of `umulh(u_k, f_{3-k})` ($< 1$), plus
  2. The lower limbs $u_k \sum_{j < 3-k} f_j 2^{64j - 64(4-k)} < 2^{64} \cdot 2^{-64} = 1$ (including $u_k \rho_k$),
  strictly $< 2$ per limb! Adding `carry_fold[c_in]` (which drops $< 1$), we obtain $B \equiv T_{\text{real}} - \Delta_B \pmod{2^{192}}$ with **$\Delta_B \in [0, 9)$ strictly**.
- Summing 5 `c1` windows + 5 `comb` windows ($10$ windows, each dropping $< 1 + 2^{-12}$ from $w_j < 2^{52}$): $A \equiv C_{\text{real}} - \Delta_A \pmod{2^{192}}$ with **$\Delta_A \in [0, 10 + 10\cdot 2^{-12}) \subset [0, 10.0025)$**.
- Direct integer error $\delta_{\pm} := (\widehat{L}(X \pm Y) - L_{\text{exact}}(X \pm Y)) \bmod 2^{192}$:
  - $X + Y$: $\delta_+ \equiv -\Delta_A + \Delta_B + \{R_{\text{real}}^+\} \in (-10.0025, +10) \implies \delta_+ \in [-10, +9]$.
  - $X - Y$: $\delta_- \equiv -\Delta_A - \Delta_B + \{R_{\text{real}}^-\} \in (-19.0025, +1) \implies \delta_- \in [-19, 0]$.
  - Union: **$\delta(Z) \in [-19, +9]$ deterministically for every $Z \in E(\mathbb{F}_p)\setminus\{\mathcal{O}\}$**, giving **28** forbidden residues mod $2^{18}$ and
    $$|E_{\text{bad}}(f)| \;\le\; 2 \cdot 28 \cdot 2^{174} \cdot \lceil p / 2^{192} \rceil + 1, \qquad E_{\text{good,lb}} := r - |E_{\text{bad}}|, \qquad \eta_{\text{guard}} := |E_{\text{bad}}|/r \le 0.000213624.$$

### 3.3 Exact Branch Probabilities (Theorem 1 & Deterministic Counting)

By **Theorem 1 (Exact Montgomery Sign-Pairing)**: for all $a, b \in \{1, \dots, p-1\}$, $S(a, b) + S(p-a, b) \in \{p, 2p\} < 2R$, so over uniform $\sigma_1 \in \{\pm 1\}$ (and fresh blind $r_1$), $\Pr[S \ge R] \le \frac{1}{2}$ on canonical operands and $\le \frac{1}{2} + 16\epsilon/r$ on lazy `[0, R)` operands. In `fwd_pair_p256`, 5-window `tau0` + $\sigma_1 t^2$ has $c \le 5 \implies p_{\text{efold}} \le 20\epsilon/r$; in `bwd_pair_p256`, $p_{i_2,\text{f1}} \le \frac{1}{2} + 4 \cdot 2^{58}/2^{64} + 16\epsilon/r$ and $p_{i_2,\text{f2}} \le 2\cdot 2^{250}/r + 4\epsilon/r$; $t - x_2$ charges $6$ deterministic WC insts.

---

## 4. Exact Collision Law & Zero-Heuristic Chen–Stein Survival Bound

Fix any Sidon-clean pool assignment from Phase 0, any challenge $Q = [x]P$ ($Q \neq \mathcal{O}$), and any hash $f$.

- **Lemma 2 (Exact $|E_{\text{good}}| - 8$ Conditional Collision Law)**: For any cross-pool incidence pair $e = ((c_1, \ell_1), (c_2, \ell_2))$ on distinct segments $c_1 \neq c_2$, conditioned on $I_e = 1$ (valid cross-pool collision $Z^* \in E_{\text{good}}(f)$ with $c_{c_1} \neq \pm c_{c_2}$), $Z^*$ is uniform on $E_{\text{good}}(f) \setminus \mathcal{F}(X_1, X_2)$ ($|\mathcal{F}| \le 8$), giving $|E_{\text{good}}(f) \setminus \mathcal{F}| \ge E_{\text{good,cond,lb}} := E_{\text{good,lb}} - 8$ and unconditional collision rate $p_{\text{pair}} \ge p_{\text{pair,lb}} := \frac{2 E_{\text{good,cond,lb}}}{r^2}\cdot\frac{r-3}{r-1}$, $p_{\text{pair}} \le p_{\text{pair,ub}} := 2/r$.
- **Lemma 3 (Intra-Segment Pairwise Uniformity)**: Within any segment $c$, distinct steps $(u_1 \neq u_2)$ are 2-wise uniform on ordered distinct pairs of $E(\mathbb{F}_p)$; same-step cross-`X` incidences are Sidon-disjoint ($X_1 \pm Y \neq \pm(X_2 \pm Y)$ except on a $\le 2/r$ point set).
- **Chen–Stein Survival Bound (`ps[g]`, $g = 0 \dots 1{,}024$)**: With $\Gamma_{\text{unit}} = \binom{N_{\text{pools}}}{2} (\text{COHS\_PER\_POOL})^2 L_{\text{coh,grp}}^2$, $\mu_{g,\text{lb}} = \Gamma_g p_{\text{pair,lb}}$ ($\mu_{1024,\text{lb}} \ge 10.984881121$), and $b_1(g), b_{2,1\text{seg}}(g), b_{2,2\text{seg}}(g)$ from Arratia–Goldstein–Gordon:
  $$p_{\text{no-coll,full}} = \mathrm{ps}[1024] \le 1.6956 \times 10^{-5}, \qquad E_{\text{factor}} = \frac{1}{G_{\text{grp}}} \sum_{g=0}^{G_{\text{grp}}-1} \mathrm{ps}[g] \le 0.267878825.$$

---

## 5. Selection-Bias-Free Capacity, Linear Probing, & Stopping-Time Conditional Cost

### 5.1 Lemma 4A (Expanded-Cell Preimage Bounds on $15.0\text{ EiB}$ `HH_TABLE`)

For $15.0\text{ EiB}$ (`HH_BKTS = 15 * 2^{54}` buckets), bucket index is $\lfloor L_1 \cdot 15 \cdot 2^{54} / 2^{64} \rfloor = \lfloor 15 L_1 / 1024 \rfloor$, so $L$ consecutive buckets span at most $\lceil 1024 L / 15 \rceil$ values of $L_1$. Expanding every 192-bit interval by $[-19, +9]$ (`BAD_RESIDUES = 28`) covers **100%** of all approximate LDEC records (including $E_{\text{bad}}$):
- $w_{174,\text{exp}} = \lceil ((2^{18}+28)p)/2^{192}\rceil + 2$, $w_{164,\text{exp}} = \lceil ((2^{28}+28)p)/2^{192}\rceil + 2$, $w_{136,\text{exp}} = 2^{28} w_{164,\text{exp}}$, $w_{\text{node,exp}} = 2^{92} w_{164,\text{exp}}$, $v_{\text{exp}}(L) = 2^{28} \lceil 1024 L / 15 \rceil w_{164,\text{exp}}$.
- Asymptotic slot load at $S_{\max}$: $\lambda_{\text{slot}} = \frac{S_{\max}}{2} q_{L,\text{eff}}(2^{20})/2^{20} \le 0.442069 < \frac{1}{2}$.

### 5.2 Theorem 0 & Lemma 5 (Fixed-Pair Conditional Capacity Bounds — Explicit $S_{-e}$ & Full Case-by-Case Derivation)

Let $e = ((c_1, \ell_1), (c_2, \ell_2))$ be any fixed cross-pool incidence pair with $c_1 \neq c_2$, colliding at $Z^* \in E_{\text{good}}(f)$ (event $\{I_e = 1\}$). **Crucial conditioning definition**: Define the background segment collection
$$S_{-e} \;:=\; \{ S_c : c \notin \{c_1, c_2\} \}$$
excluding **both** colliding segments $c_1$ and $c_2$. Because all segments $\{S_c\}$ are mutually independent and independent of $(f, \sigma_1)$, the colliding pair $(S_{c_1}, S_{c_2})$ is completely independent of $S_{-e}$ given $(f, \sigma_1)$. Therefore, conditioned on $(I_e = 1, f, S_{-e})$:
- $S_{-e}$ is deterministic (every leaf in any $c \notin \{c_1, c_2\}$ fixes one deterministic expanded cell!), AND
- By Lemma 2, $Z^*$ retains its exact uniform conditional law on $E_{\text{good}}(f) \setminus \mathcal{F}(X_1, X_2)$ of size $\ge E_{\text{good,cond,lb}} = E_{\text{good,lb}} - 8$!

Using this exact $(I_e = 1, f, S_{-e})$ conditioning:

1. **Fixed-pair linear-probing drop (`PROBE_CAP = 128`)**: Covering $L \in [128, 15\cdot 2^{54}]$ across `248` scales with the fixed-bucket 2-wise hash heavy-event guard + Bernoulli Chernoff / Chebyshev minimum and the exact $(c_1, c_2)$ extra-leaf bound (`p_win_extra` vs deterministic subtraction `2 L_seg_leaves`) yields $\delta_{\text{probe,fixed}} \le 7.0996 \times 10^{-9}$.

2. **Fixed-pair `CAND_CAP = 2^{42}` at $e$'s home `H`-node $H(Z^*)$ — Complete 5-Case Conditional Derivation**:
   Let $N_{\text{cand}}(H(Z^*))$ be the number of unordered distinct leaf pairs $\{\ell_a, \ell_b\} \neq e$ across the full run ($S_{\max}$ leaves) that BOTH route to $H(Z^*)$ and share an expanded 174-bit key cell. Partition all unordered distinct pairs $\{\ell_a, \ell_b\}$ by their membership in $\{c_1, c_2\}$ versus $S_{-e}$:
   - **Case 1 (Both $\ell_a, \ell_b \in S_{-e}$ on distinct segments, or distinct steps of the same segment $c \notin \{c_1, c_2\}$)**: There are at most $\frac{1}{2} S_{\max}^2$ such pairs. Conditioned on $(I_e = 1, f, S_{-e})$, the home node $H(\ell_a)$ is fixed by $S_{-e}$, so $\Pr_{Z^*}[H(Z^*) = H(\ell_a) \mid I_e=1, f, S_{-e}] \le q_{\text{node,cond,det}} := 2 w_{\text{node,exp}} / E_{\text{good,cond,lb}}$. Taking expectation over $S_{-e}$ (where $\ell_a, \ell_b$ are either independent or 2-wise uniform on distinct steps of one segment, factor $r_{\text{adj}} = (r/(r-1))^2$), their 174-bit expanded-cell match probability is $\le q_{174,\text{det}} \cdot r_{\text{adj}}$, contributing:
     $$\text{Term 1} \;=\; \frac{S_{\max}^2}{2} \cdot q_{174,\text{det}} \cdot r_{\text{adj}} \cdot q_{\text{node,cond,det}}.$$
   - **Case 2 (Both $\ell_a, \ell_b \in S_{-e}$ on the SAME $Y$-step of the same segment $c \notin \{c_1, c_2\}$)**: There are at most $\frac{1}{2} S_{\max} M_{\text{coh,leaves}}$ such pairs. Given $(I_e = 1, f, S_{-e})$, $H(Z^*) = H(\ell_a)$ has probability $\le q_{\text{node,cond,det}}$; averaging over the 2-wise hash $f$ (same-`Y` siblings have distinct $x$-coordinates except with probability $\le 2/r$):
     $$\text{Term 2} \;=\; \frac{S_{\max} M_{\text{coh,leaves}}}{2} \cdot q_{\text{node,cond,det}} \cdot \Bigl(q_{174,f} + \frac{2}{r}\Bigr).$$
   - **Case 3 (One leaf in $\{c_1, c_2\}$, one leaf in $S_{-e}$)**: There are at most $2 L_{\text{seg,leaves}} S_{\max}$ such pairs. Drop the home-node condition (upper bound $\le 1$) and condition on $(I_e = 1, f, S_{c_1}, S_{c_2})$: the independent leaf in $S_{-e}$ is uniform on $E(\mathbb{F}_p)$ and hits the fixed expanded 174-bit cell of the $\{c_1, c_2\}$ leaf with probability $\le q_{174,\text{det}}$:
     $$\text{Term 3} \;=\; 2 L_{\text{seg,leaves}} S_{\max} \cdot q_{174,\text{det}}.$$
   - **Case 4 (Both $\ell_a, \ell_b \in \{c_1, c_2\}$ on distinct $Y$-steps or opposite segments)**: There are at most $L_{\text{seg,leaves}}^2$ pairs (plus cross-$c_1/c_2$ pairs; note $\binom{2 L_{\text{seg,leaves}}}{2} \le 2 L_{\text{seg,leaves}}^2$, and after excluding the colliding step pair, every other step pair in $c_1 \cup c_2$ retains marginal/2-wise uniformity given $Z^*$ because $(b_{c_i}, c_{c_i}, s_{c_i})$ has 3 independent degrees of freedom while $I_e = 1$ fixes only 1 point $Y_{c_i}(u_i^*)$, leaving the step stride $s_{c_i} \in \mathbb{F}_r^*$ 100% uniform and independent of $Z^*$!). Dropping the home-node check, each pair matches in 174-bit expanded cell with probability $\le q_{174,\text{det}} \cdot r_{\text{adj}}$:
     $$\text{Term 4} \;=\; L_{\text{seg,leaves}}^2 \cdot q_{174,\text{det}} \cdot r_{\text{adj}}$$
     (note: in `ledger.py`, even doubling Term 4 changes `delta_cand_fixed` by $< 10^{-40}$ because Term 1 dominates by $> 10^{20}\times$!).
   - **Case 5 (Both $\ell_a, \ell_b \in \{c_1, c_2\}$ on the SAME $Y$-step)**: At most $M_{\text{coh,leaves}}^2$ pairs across $c_1, c_2$ (same-`Y` siblings on the colliding steps $u_1^*, u_2^*$, averaged over 2-wise $f$):
     $$\text{Term 5} \;=\; M_{\text{coh,leaves}}^2 \cdot \Bigl(q_{174,f} + \frac{2}{r}\Bigr).$$
   Summing Terms 1–5 gives exact `E_cand_h_fixed` in `ledger.py` and by Markov's inequality on `CAND_CAP - 1 = 2^{42} - 1`:
   $$\delta_{\text{cand,fixed}} \;=\; \frac{E_{\text{cand,h,fixed}}}{2^{42} - 1} \;\le\; 5.1205 \times 10^{-9}.$$

3. **Fixed-pair `REQ_CAP_G = 2^{48}` at $e$'s Two Source `G`-Nodes — Complete 3-Case Conditional Derivation**:
   Fix either source `G`-node $v \in \{v_1, v_2\}$ of $e$. Node $v$ emits $L_G := \text{LEAVES\_PER\_G\_FULL}$ leaves across the full run, receiving one resolution request for every other leaf $\ell' \neq \ell$ across the cluster whose expanded 174-bit cell matches a leaf $\ell$ emitted by $v$. Partition all pairs $(\ell \in v, \ell' \neq \ell)$ into 3 exhaustive cases:
   - **Case 1 ($\ell'$ on a different segment from $\ell$)**: At most $L_G \cdot S_{\max}$ pairs; the independent leaf $\ell'$ hits $\ell$'s fixed expanded 174-bit cell with probability $\le q_{174,\text{det}}$ (Term 1 $= L_G S_{\max} q_{174,\text{det}}$).
   - **Case 2 ($\ell, \ell'$ on the same segment, distinct $Y$-steps)**: At most $L_G^2$ pairs on node $v$ (and even counting all same-cohort segments, bounded by $L_G^2$ since $v$'s own leaves across $L_{\text{seg}}$ steps are 2-wise uniform with stride $s_c$ independent of $Z^*$): probability $\le q_{174,\text{det}} \cdot r_{\text{adj}}$ (Term 2 $= L_G^2 q_{174,\text{det}} r_{\text{adj}}$).
   - **Case 3 ($\ell, \ell'$ on the same $Y$-step of the same segment)**: At most $L_G M_{\text{coh,leaves}}$ pairs; averaged over 2-wise $f$, probability $\le q_{174,f} + 2/r$ (Term 3 $= L_G M_{\text{coh,leaves}} (q_{174,f} + 2/r)$).
   Summing Terms 1–3 gives exact `E_req_node_fixed` in `ledger.py`; union bound over both source `G`-nodes $v_1, v_2$ and Markov on `REQ_CAP_G - 1 = 2^{48} - 1` yields:
   $$\delta_{\text{req,fixed}} \;=\; \frac{2 \, E_{\text{req,node,fixed}}}{2^{48} - 1} \;\le\; 8.1910 \times 10^{-8}.$$

4. **Selection-Bias-Free Union Bound (Theorem 0)**: $\delta_{\text{cap,tot}} = \mu_{\text{ub}} (\delta_{\text{probe,fixed}} + \delta_{\text{cand,fixed}} + \delta_{\text{req,fixed}}) \le 1.0342 \times 10^{-6}$. Adding $\delta_{\text{phase0}} \le 1.9949 \times 10^{-8}$, $\delta_{\text{rej,main}} \le 3.21 \times 10^{-121}$, and $\delta_{\text{zero-batch}} = 2 S_{\max}/r \le 1.95 \times 10^{-38}$ yields $\delta_{\text{fail,det}} \le 1.0542 \times 10^{-6}$ and **$\mathrm{lo}_{\text{run}} = 1 - (p_{\text{no-coll,full}} + \delta_{\text{fail,det}}) \ge 0.999981989691640$**. $\square$

### 5.3 Stopping-Time Conditional Probing Cost ($C_g^{\text{probe}}$)

Because $L_{\text{seg}} = 2^{22} = 256 B_Y$ is strictly segment-local, every emitted record of segment $c$ is a deterministic function of $(S_c, f, \sigma_1)$. Applying the exact order-invariance, monotonicity, leave-one-segment-out, and $(f, \sigma_1)$-conditioned Efron–Stein + Cauchy–Schwarz + $f$-free Bernoulli Chernoff argument (with Slot-0 overflow and global zero-batch guard) in `ledger.py` yields `home_cold = 3.6278` insts/inc (including total ES/LOO/bad slack `0.013213` insts/inc).

---

## 6. Complete Exact Expected-Work Budget (`ledger.py`)

Every row is computed in exact Python `fractions.Fraction` arithmetic directly from the parsed static blocks of `field_fwd_p256.s`, `bwd_emit_p256.s`, and `route_home_p256.s` (`3,668` static insns, `clang -Werror` rc=0):

| Cost Component | Expected Insts / Inc | Share of $E_{\text{run}}$ | Exact Source |
| --- | ---: | ---: | --- |
| `leaf_hot` | `493.7738` | `91.371%` | Batched 2-pair 5-win `fwd` (`73.3752`) + batched 5-win/`F_448` `bwd` (`416.2814`) + 8-`Y` `YPIPE`/inv/leader (`4.1171`) |
| `xport_hot` | `37.3125` | `6.905%` | 2-hop 128-rec block TX + decoupled `txc` (`4`)/`txr` (`18`)/`wfe` (`9`) + `relay1` (`992`) + `home_block` (`871`) |
| `zero_init` | `4.2882` | `0.794%` | `15.0 EiB` `DC ZVA` (`130` insts/`16 KiB`) on $N_H = 2^{72}$ + `HOP1/2_PTRS` init |
| `home_cold` | `3.6278` | `0.671%` | Stopping-time conditional 2-slot probing (`8`/`4`/`15`) + ES/LOO slack (`0.0132`) + 64-bit `L1` verify (`17`) |
| `grp_drain` | `0.9628` | `0.178%` | Decoupled count-aware partial drain (`N_G` Hop-1 + `N_H` Hop-2 across $G_{\text{grp}} = 1{,}024$ groups) |
| `tbl_build` | `0.2749` | `0.051%` | 5-window flat tables (`2` packed `tau0` + `8` `c1` + `8` `comb`) on $N_G = 2^{63}$ `G`-nodes ONLY |
| `phase0` | `0.1111` | `0.021%` | Phase-0 mining ($2^{113}$ pts on `H`, bin-ID sort + linear size-2 swap scan, $P_{\text{take}}$-tree, `2^{70}` Sidon) |
| `cap_tail` | `0.0521` | `0.010%` | Continuation tail $\delta_{\text{fail,det}} \cdot W_{\text{opened,wc}}$ (`CAND_CAP=2^{42}`, `REQ_CAP_G=2^{48}`) |
| `sync_res` | `0.0000` | `0.000%` | Distributed quiescence & 2D global-stop (`3,176`/`H`, `1,504`/`G` per grp) + $O(1)$ resolution + $[x]P=Q$ |
| **Total $E_{\text{run}}$** | **`540.4032`** | **`100.000%`** | $\log_2(E_{\text{run}}) \le 135.906775$ insts ($\le 125.940991$ units) |

Multiplying by $p_{\text{gate}} \le 0.390007024146768$, adding the strict `256`-inst gate + decode worst case, and dividing by $C = 1{,}000$:
$$W_{\text{total}} = \frac{256 + p_{\text{gate}} \cdot E_{\text{run}}}{1{,}000}, \qquad \log_2(W_{\text{total}}) \le \frac{124582562523732831}{1000000000000000} = 124.582562523732831.$$
Exact `no-LS64` sensitivity (charging `+3` insts per `ld64b`/`st64b` everywhere): **`124.771919610502939`** (`+75.17` insts/inc).
