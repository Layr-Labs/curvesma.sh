# `flat64-cohort-v7`: Zero-Heuristic Flat 64-Bit `grid72` Classical ECDLP Upper Bound for NIST P-256

## 1. Executive Summary & Main Theorem

**Target (`tracks/p256-ecdlp/target-profile.json`)**: NIST P-256 (`secp256r1`, SEC 2 v2.0 Sec. 2.4.2) over $\mathbb{F}_p$,
$$p = 2^{256} - 2^{224} + 2^{192} + 2^{96} - 1, \qquad E/\mathbb{F}_p:\; y^2 = x^3 - 3x + b,$$
prime group order $r = |E(\mathbb{F}_p)| = \texttt{0xffffffff00000000ffffffffffffffffbce6faada7179e84f3b9cac2fc632551}$, cofactor $1$, fixed generator $P = (G_x, G_y)$. Given only $Q = [x]P$ for uniform $x \in \{0, \dots, r-1\}$ (including $Q = \mathcal{O} \mapsto x = 0$) and fresh independent algorithm coins, output $x$.

**Accounting (`tracks/classical-group-work-v2.json`)**: Every retired scalar AArch64 instruction across all $N = 2^{72}$ processors (including all preprocessing, Phase-0 mining, linear exact-size-2 bin scanning, bounded tree collection, deterministic Sidon filtering, table builds, `DC ZVA` zeroing, arithmetic, 2-hop routing, bounded-FIFO scheduling polls, `wfe` wakeups, linear probing, cold paths, count-aware partial drains, distributed binary-tree quiescence and global-stop barriers, resolution, $[x]P = Q$ check, rejection sampling, and failure continuations) is charged once in full and divided by $C = 1{,}000$ scalar AArch64 insts/unit, with zero nonuniform advice and zero multi-target amortization.

**Main Theorem (Exact Certified Bound)**: On the flat 64-bit `grid72` cluster specified in `machine.md` ($N = 2^{72}$ scalar ARMv8.7-A `+ls64+lse+rng` nodes with 256B `DC ZVA`, idealized always-available 64-bit random-word `mrs Xd, rndr` oracle matching `classical-group-work-v2.json`, local-port transition-only ARMv8 `WFE` wakeups with zero external barrier hardware, private flat 64-bit RAM $\le 2^{63.844021}\text{ B} < 2^{64}\text{ B}$ per node including `18,176 B` bounded 1-packet hardware FIFOs across 5 physically separate channels `PORT_COL`/`PORT_ROW`/`PORT_YPIPE`/`PORT_BAR_COL`/`PORT_BAR_ROW`, zero custom bridge or remote atomics), `flat64-cohort-v7` satisfies:

1. **Algorithmic Success (Zero Heuristics)**: Over uniform $Q = [x]P$ and fresh independent coins,
   $$\Pr[\text{output} = x] \;\ge\; p_{\text{gate}} \cdot \mathrm{lo}_{\text{run}} \;\ge\; \frac{39}{100} = 0.39,$$
   with $K_{\text{gate}} = 132713025582853022596657206143936793824$, $p_{\text{gate}} = K_{\text{gate}}/2^{128} \le 0.390008529632944$, and $\mathrm{lo}_{\text{run}} \ge 0.999978129624622$.
2. **Total Expected Work (Exact Pure-Fraction Certificate)**:
   $$W_{\text{total}} = \frac{\mathbb{E}[\text{total scalar AArch64 insts}]}{1{,}000}, \qquad \log_2(W_{\text{total}}) \in [124.649399727767118437,\; 124.649399727767118438],$$
   certifying the exact reduced rational claim
   $$\mathrm{time\_log2} \;=\; \frac{124649399727767119}{1000000000000000} \;=\; 124.649399727767119.$$
3. **Strict Finite All-Path Worst Case**: Every execution path (including modular rejection exhaustion under $T_{\text{rej}} = 16$, heavy-bin linear exact-size-2 Phase-0 scan and $P_{\text{take}}$-bounded tree collect, deterministic Sidon filter, bounded-FIFO scheduling/wakeups, distributed binary-tree quiescence barriers, count-aware partial drains, and $\mathrm{PROBE\_CAP} = 128$ linear probing) terminates with work $\le 2^{132.448210}$ target-group-operation equivalents.
4. **Memory, Preprocessing, Advice, and `no-LS64` Sensitivity**:
   - Peak cluster storage: `78,185,280,214,133,441,601,999,525,702,990,970,224,640` bytes ($\le 2^{135.844021}\text{ B}$; per-node `16,556,377,082,920,195,840` B $\le 2^{63.844021}\text{ B} < 2^{64}\text{ B}$, including `18,176 B` `HW_FIFOS`).
   - Preprocessing (Phase-0 mining + linear scan + bounded collect + Sidon filter + `14.0 EiB` `DC ZVA` + 6-window table builds): $\le 2^{119.748060}$ units, charged in full inside $W_{\text{total}}$. Nonuniform advice: `0` bytes ($2^0\text{ B}$).
   - Exact `no-LS64` sensitivity (replacing every RAM and FIFO `ld64b`/`st64b` with 4 scalar `ldp`/`stp` via the sequential 8-word scalar FIFO subaccess protocol of `machine.md` Secs. 2 & 4, $+3$ insts each): **`124.852453475809273`** ($+84.32$ insts/inc).

**Disclosures**: Every probability bound is elementary and self-contained (zero $H_T$ heuristic, Weil sums, resultant lemma, post-selection Sidon independence, stopping-time factorization, unexpanded $E_{\text{bad}}$ cells, stale-tail retransmission, or out-of-band quiescence oracle). This is an analytical classical complexity bound, not a practical break of P-256; `experiment.py` verifies finite kernels, concurrent distributed quiescence over strict 1-packet FIFOs, scalar FIFO subaccess, and mathematical properties only.

---

## 2. Algorithm Architecture, End-to-End Protocol, & Deadlock-Free Distributed Schedule

### 2.1 Identity Check & Randomized Gate (`gate_p256`)

1. **Identity ($Q = \mathcal{O}$)**: Node $(0,0)$ decodes $Q$ and checks $Q = \mathcal{O}$; if so, it outputs $x = 0$ in $\le 122$ insts (success $1 \ge 0.39$ on $x = 0$).
2. **Randomized Gate (`gate_p256`)**: Under the ideal always-available random-word premise of `machine.md` Sec. 2 (modeling `classical-group-work-v2.json`'s coin tape, `Z = 0`, distinct from physical TRNG depletion), node $(0,0)$ runs `gate_p256` (`6` constant-time insts: two `mrs rndr`, 128-bit `subs/sbcs`, `cset lo`, `ret`; total decode + identity + gate charged at `256` insts), drawing uniform $U \in [0, 2^{128})$. If $U \ge K_{\text{gate}}$, halt and output `0`; else (exact prob $p_{\text{gate}} = K_{\text{gate}}/2^{128}$) open the attack. Non-power-of-two draws in $\mathbb{F}_p, \mathbb{F}_p^*, \mathbb{F}_r, \mathbb{F}_r^*$ use bounded modular rejection ($T_{\text{rej}} = 16$), charged in `delta_p0_rej` and `delta_rej_main`.

### 2.2 Startup Coins: 2-Wise Affine Hash $f(x)$ & Sign-Pairing Coin $\sigma_1$

Upon opening, node $(0,0)$ draws fresh independent startup coins ($T_{\text{rej}} = 16$ modular rejection, single-try reject $\le (\epsilon + 1)/2^{256}$ where $\epsilon = 2^{256} - p < 2^{224}$):
- **2-wise affine hash** $f(x) := (M_{\text{hash}} x + A_{\text{hash}}) \bmod p$ with uniform $(M_{\text{hash}}, A_{\text{hash}}) \in \mathbb{F}_p^* \times \mathbb{F}_p$: for any $x_1 \neq x_2 \in \mathbb{F}_p$, $(f(x_1), f(x_2))$ is uniform on ordered distinct pairs of $\mathbb{F}_p$. Folded into `c1` and `comb` table builds at zero runtime cost.
- **Sign-pairing coin** $\sigma_1 \in \{+1, -1\}$: folded into `tau0`, `c1`, and `yprep_p256`'s sign of $\sigma_1 t^2$ at zero hot-loop cost.

### 2.3 Phase 0: Pairwise-Independent Mining, Strictly Linear Heavy-Bin-Safe Scan, & Deterministic Sidon Filter

Partition $N = 2^{72}$ nodes into $N_{\text{coh}} = 2^{62}$ contiguous row cohorts of $K_{\text{coh}} = 1{,}024$ nodes, grouped into $N_{\text{pools}} = 2{,}048$ disjoint $X$-pools ($2^{51}$ cohorts/pool). Each node owns $P_X = 28$ mined 1-word Montgomery-delta pairs ($M_X = 56$ permanent $X_i$), requiring $P_{\text{global}} = N_{\text{pools}} P_X K_{\text{coh}} = 58{,}720{,}256$ globally distinct endpoint-disjoint pairs $(X_1, X_2)$ with
$$0 \;<\; d^* \;:=\; ((x(X_2) - x(X_1)) \cdot 2^{64}) \bmod p \;<\; 2^{58}.$$

**Protocol (Strictly Linear Every-Path Work Bound, Zero Quadratic Heavy-Bin Blowup, Zero Post-Selection Premise)**:
1. **Pairwise-independent chains**: Each node runs $2^{22}$ chains of length $L_0 = 2^{20}$ (`ychain_batch_p256`, per-lane `steps_ptr`, $B_Y = 2{,}048$) with fresh i.i.d. uniform $(a_c, s_c) \in \mathbb{Z}_r \times \mathbb{Z}_r^*$ ($T_{\text{rej}} = 16$; $[a_c]P, [s_c]P$ via RCB Alg 4/6, `2.8M` insts/chain), $X_{c,t} = [a_c + t s_c]P$. Total: $N_{\text{pts}} = 2^{114}$ points across $C_0 = 2^{94}$ chains. Each chain is 2-wise uniform on distinct pairs in $\mathbb{Z}_r^2$; tuples from distinct chains are i.i.d. uniform.
2. **Scheduled 2-hop routing, partial drain, & distributed quiescence**: Compute canonical $z = (x \cdot 2^{64}) \bmod p = \mathrm{MontMul}(x_{\text{mont}}, 2^{64}\bmod p) \in [0, p)$ (`gfp_mul_p256`, `115` insts), route on top 72 bits via the deadlock-free schedulers, end-of-Phase-0 partial drain, and distributed quiescence barriers of Sec. 2.5 into `PHASE0_BUF` (`P0_RECV_CAP = 2^{46}` 64B recs = $16\times$ mean; excess dropped).
3. **8-pass radix sort + Strictly Linear Exact-Size-2 Bin Scan (Every-Path Work $\le 450 \cdot n_{\text{recv}}$)**:
   - Run an 8-pass 16-bit radix sort on `z[183:58]` (double buffer in unused `HH_TABLE`, strictly $\le 400 \cdot n_{\text{recv}}$ insts on every path), grouping all points of each $2^{58}$-bin contiguously and sorting by `z`.
   - Execute **one single linear pass** (`i = 0, \dots, n_{\text{recv}} - 1`, zero nested loops, $\le 50 \cdot n_{\text{recv}}$ insts on **every** path) maintaining `(run_start, run_len)` of the current $2^{58}$-bin:
     - Whenever a bin has **size $\ge 3$** (`run_len >= 3`), **skip the entire bin** (emit `0` pairs from any heavy bin!).
     - Whenever a bin has **exact size $2$** (`run_len == 2`), if `chain[i] != chain[i+1]`, `x[i] != x[i+1]`, `0 < z[i+1] - z[i] < 2^{58}`, and local emitted count $< P_{\text{take}} := P_{\text{global}} + K_{\text{sid}} = 59{,}768{,}832$ ($K_{\text{sid}} = 2^{20}$), append the single pair `(rec[i], rec[i+1])` to the local emit list.
   - **Every-path determinism**: Even if all $n_{\text{recv}} = \mathrm{P0\_RECV\_CAP}$ records fall in one bin, the scan takes $\le 50 \cdot \mathrm{P0\_RECV\_CAP}$ insts and emits at most $\min(\lfloor n_{\text{recv}}/2 \rfloor, P_{\text{take}})$ pairs!
4. **$P_{\text{take}}$-Bounded 2D Binary-Tree Collect & Chain-Disjointness Check**:
   - Using the 2D binary tree of Sec. 2.5 (first along each row $r$ to `(r, 0)`, then along column $0$ to `(0, 0)`), each tree node concatenates its left child's list ($\le P_{\text{take}}$), its right child's list ($\le P_{\text{take}}$), and its own list ($\le P_{\text{take}}$), immediately **truncating** to the first $\min(\text{len}, P_{\text{take}})$ pairs before forwarding to its parent. Every node touches $\le 3 P_{\text{take}} < 1.8 \times 10^8$ pairs (`< 2^{30} \ll 2^{32}` insts on **every** path; `no-LS64` `+6 * P0_TAKE` explicitly charged in `nols64_p0`).
   - Node `(0, 0)` receives $m \le P_{\text{take}}$ pairs. If $m < P_{\text{take}}$, Phase 0 aborts; otherwise node `(0, 0)` sorts the $2 P_{\text{take}}$ `chain_id`s in 1 linear radix pass (`< 2^{30}` insts) and aborts if any chain repeats (confirming the $P_{\text{take}}$ pairs form a strictly chain-disjoint subset of $\mathcal{M}_{\text{disj}}$!).
5. **Charged 100% deterministic 2-pass Sidon filter** (`<= P0_SID_FILTER_WC = 2^{70}` insts on every path):
   - *Pass 1 ($< 2^{30}$ insts)*: Sort $M_{\text{take}} = 2 P_{\text{take}}$ scalars on $\mathrm{canon}(a_u) := \min(a_u \bmod r, (-a_u)\bmod r)$ and delete every pair with $\mathrm{canon}(a_u) = 0$ or duplicate $\mathrm{canon}(a_u) = \mathrm{canon}(a_v)$.
   - *Pass 2*: Broadcast survivors ($\le 3.83\text{ GiB}$) to $2^{16}$ helpers; generate $\le 2\binom{M_{\text{take}}}{2} + 2 M_{\text{take}} \approx 2^{53.67}$ canonical 256-bit keys $\mathrm{canon}(a_u), \mathrm{canon}(a_u + a_v)$ ($u \le v$), $\mathrm{canon}(a_u - a_v)$ ($u < v$). Route 48B recs by `key_256 >> 240` into `1.0 EiB` slices of unused `HH_TABLE` (global $< 0.7\text{ EiB}$, zero overflow), run 16-pass radix sort + linear scan marking `bad[pair_id] = 1` on `key_256 == 0` or any duplicate key, deleting **all** non-trivial 1-, 2-, 3-, and 4-term linear relations mod $r$ deterministically.
6. Assign the first $P_{\text{global}}$ surviving pairs to the $2{,}048$ pools and broadcast with $(M_{\text{hash}}, A_{\text{hash}}, \sigma_1)$. Conditioned on Phase-0 success, $E_{\text{sidon}}$ holds deterministically.

**Lemma 1 (Zero-Weil Phase-0 Yield, Exact-Size-2 Scan Compatibility, & Unconditional Sidon-Filter Bound)**:
Let $B_0 = \lceil p/2^{58}\rceil$ and $n_b = |\{X \in E(\mathbb{F}_p)\setminus\{\mathcal{O}\} : \lfloor z(X)/2^{58}\rfloor = b\}|$ ($\sum_b n_b = r - 1$, $0 \le n_b \le 2\cdot 2^{58}$).
1. *Cauchy-Schwarz*: For distinct chains, $q_{0,\text{lb}} := \frac{1}{B_0} - \frac{2}{r B_0} - \frac{2}{r} \le \Pr[\text{same bin}, x \neq x', X, X' \neq \mathcal{O}] \le \frac{2\cdot 2^{58}}{r} =: q_{0,\text{ub}}$, giving $\mu_{0,\text{lb}} = \binom{C_0}{2} L_0^2 q_{0,\text{lb}} > 5.36 \times 10^8 \gg P_{\text{take}} + 2^{18} + 2$.
2. *Pairwise-independent variance & chain reuse*: On 2 shared chains $\{c_1, c_2\}$, conditioning on $c_1$ yields $\le \frac{r}{r-1} q_{0,\text{ub}}^2$ per distinct step pair; 4-chain pairs have zero covariance; 3-chain wedges contribute $\le C_0 L_0^2 N_{\text{pts}}^2 q_{0,\text{ub}}^2$. Thus $\mathrm{Var}(Z_{\text{mine}}) \le \mu_{0,\text{ub}} + C_0 L_0^2 N_{\text{pts}}^2 q_{0,\text{ub}}^2 + \frac{C_0^2 L_0^4}{2}\frac{r}{r-1} q_{0,\text{ub}}^2$, giving $\delta_{\text{p0,count}} \le 4.7223 \times 10^{-9}$ and $\delta_{\text{p0,reuse}} = \Pr[W_{\text{reuse}} \ge 1] \le 2.3283 \times 10^{-10}$.
3. *Receive-cap overflow*: Conditioned on a fixed cross-chain pair colliding in node $h$, the remaining $C_0 - 2$ chains are independent of it and chains $c_1, c_2$ add $\le 2 L_0$ points. Chebyshev + Markov gives $\delta_{\text{p0,recv}} = \Pr[L_{\text{ovf}} \ge 2^{18}] \le 9.5033 \times 10^{-12}$.
4. *Exact-Size-2 Linear Scan Compatibility ($\delta_{\text{p0,bin3}}$)*: Let $T_{\text{bin}\ge 3}$ count unordered triples of distinct Phase-0 points falling into the same $2^{58}$-bin. Any triple has either 3 distinct chains ($\le \binom{N_{\text{pts}}}{3} q_{0,\text{ub}}^2$), 2 chains with 2 steps on $c_1$ and 1 on $c_2$ (by 2-wise uniformity of $c_1$, $\le C_0 \binom{L_0}{2} N_{\text{pts}} \frac{r}{r-1} q_{0,\text{ub}}^2$), or all 3 steps on 1 chain (bounded by requiring just 2 distinct steps on the same chain to share a bin: $\le C_0 \binom{L_0}{2} q_{0,\text{ub}}$). By Markov,
   $$\delta_{\text{p0,bin3}} \;:=\; \Pr[T_{\text{bin}\ge 3} \ge 1] \;\le\; \binom{N_{\text{pts}}}{3} q_{0,\text{ub}}^2 + C_0 \binom{L_0}{2} N_{\text{pts}} \frac{r}{r-1} q_{0,\text{ub}}^2 + C_0 \binom{L_0}{2} q_{0,\text{ub}} \;\le\; 3.7062 \times 10^{-17}.$$
   On $\{T_{\text{bin}\ge 3} = 0\} \cap \{W_{\text{reuse}} = 0\} \cap \{L_{\text{ovf}} < 2^{18}\} \cap \{Z_{\text{mine}} \ge P_{\text{take}} + 2^{18} + 2\}$: **every** bin of size $\ge 2$ has exact size $2$ (zero pairs skipped by the linear scan!), **zero** pairs anywhere share a chain (so every emitted pair lies in the chain-disjoint matching $\mathcal{M}_{\text{disj}}$ and passes `(0, 0)`'s chain-disjointness sort!), and $\ge Z_{\text{mine}} - L_{\text{ovf}} \ge P_{\text{take}}$ pairs are emitted, so the $P_{\text{take}}$-bounded tree collect delivers **exactly $P_{\text{take}}$ pairs** to the Sidon filter!
5. *Unconditional Sidon-filter bound on $\mathcal{M}_{\text{disj}}$*: Classify all non-trivial 1–4-point relations across $\mathcal{M}_{\text{disj}}$ without conditioning on selection:
   - *Topology C (4-point across 2 pairs, 4 distinct chains)*: $\mathbb{E}[N_{\text{bad,C}}] \le N_{\text{pts}}^4 q_{0,\text{ub}}/r \le 8.000001$; because $\mathcal{M}_{\text{disj}}$ is a matching, $\mathbb{E}[N_{\text{bad,C}}^2] \le 72.000002$ and $\Pr[N_{\text{bad,C}} \ge 2^{18}] \le 1.0478 \times 10^{-9}$.
   - *All other topologies ($N_{\text{bad,other}}$)*: Topologies A, B, 3a, 3b, 2a, 2b, 1 sum to $\mathbb{E}[N_{\text{bad,other}}] \le 1.12 \times 10^{-8}$, giving $\Pr[N_{\text{bad,other}} \ge 2^{17}] \le 8.53 \times 10^{-14}$.
   - Removing $\le 2 N_{\text{bad,C}} + 4 N_{\text{bad,other}}$ pairs leaves $< P_{\text{global}}$ only if $N_{\text{bad,C}} \ge 2^{18}$ or $N_{\text{bad,other}} \ge 2^{17}$ ($2\cdot 2^{18}+4\cdot 2^{17} = K_{\text{sid}}$), so $\delta_{\text{p0,sidon}} \le 1.0478 \times 10^{-9}$.
6. *Bounded rejection ($T_{\text{rej}} = 16$)*: $\delta_{\text{p0,rej}} = 3 C_0 ((2^{256}-r+1)/2^{256})^{16} < 10^{-100}$. Total: $\delta_{\text{phase0}} \le 6.0124 \times 10^{-9}$.

### 2.4 Startup Zeroing, Table Build, and Main Execution Loop

1. **Zero `HH_TABLE` (`zero_zva_256`)**: Every node zeroes `14.0 EiB` (`7 * 2^{55}` 64B buckets) via 64x-unrolled 256B `DC ZVA` (`130` insts/`16 KiB`) and initializes `HOP1/2_PTRS`, `NodeCtx`, and static `col_tree_cfg`/`row_tree_cfg`.
2. **6-Window Flat Tables (`tbld_tau0_p256`, `tbld_c1_p256`, `tbld_comb_p256`)**: $28$ `tau0` + $56$ `c1` (`(43,43,42,43,43,42)`, $5\cdot 2^{43}$ rows) + $56$ `comb` (`(43,43,42,43,43,43)`, $11\cdot 2^{42}$ rows, 43-bit Win 5 absorbing `MontSqr` carry), `64B`/row.
3. **Sequential Group Stopping ($G_{\text{grp}} = 512$ groups)**: Each cohort runs $N_{\text{seg,grp}} = 3{,}980{,}000$ independent re-seeded segments of length $L_{\text{seg}} = 2^{20} = 512 \cdot B_Y$ $Y$-steps (**strictly segment-local batching**: `BATCHES_PER_SEG = 512` exact integer batches per segment, zero cross-segment batching).
   - Segment $c$ draws fresh $(b_c, c_c, s_c) \in \mathbb{F}_r \times \mathbb{F}_r^* \times \mathbb{F}_r^*$ ($T_{\text{rej}} = 16$), archives it in `SEED_ARCHIVE`, and computes $Y_c(u) = (b_c + u s_c)P + c_c Q$ via `ychain_batch_p256` on the cohort leader (initial points via RCB Alg 4/6). Distinct steps $(u_1 \neq u_2)$ within $c$ are 2-wise uniform on ordered distinct pairs of $E(\mathbb{F}_p)$; across $c_1 \neq c_2$, $\Pr[c_{c_1} \neq \pm c_{c_2}] = (r-3)/(r-1)$.
   - Cohort leader runs `yprep_p256` (`640 B`/step, internal `yY_mont -> yY_std`) and injects batches of $B_Y = 2{,}048$ entries via `ypipe_tx_entry_p256` into the cohort chain (`y_pipe_step_p256`).
   - For each batch $b \in \{0, \dots, 511\}$ inside segment $c$, each node draws a fresh independent Montgomery blind $r_{1,c,b} \in \mathbb{F}_p^*$ ($T_{\text{rej}} = 16$), runs `fwd_pair_p256`, one `gfp_inv_p256`, and `bwd_pair_p256` ($229{,}376$ emitted records `X +- Y`), flushing every 128 records via `tx_col_sched_p256`.
   - **End-of-Group Distributed Quiescence, Count-Aware Partial Drain, & 2D Global Stop (Sec. 2.5)**:
     1. *Sub-barrier 1*: `bar_quiesce_axis_p256(ctx, mode=0, col_tree)` quiesces all normal 64-line `PORT_COL` traffic along each column $c$.
     2. *Sub-phase 1 (Hop-1 Variable Drain)*: Every node runs `drain_tx_col_sched_p256` $\to$ `drain_tx_var_p256` (`<= 475` WC; writes `(n_lines << 48) | peer` to `PORT_COL.TX_PEER`, resets `HOP1_PTRS[d0]`, sends 1-line count $k \in [0, 128]$ + $\lceil k/2\rceil$ lines zeroing unused odd tail) across all $2^{36}$ Hop-1 buffers while servicing `PORT_ROW.RX` via `home_block_p256` and `PORT_COL.RX` via `drain_relay1_var_p256` (`<= 1,238` WC, flushing completed 128-record Hop-2 blocks via `tx_row_sched_p256`).
     3. *Sub-barrier 2A*: `bar_quiesce_axis_p256(ctx, mode=1, col_tree)` quiesces all variable `PORT_COL` drain packets along each column $c$.
     4. *Sub-barrier 2B*: `bar_quiesce_axis_p256(ctx, mode=2, row_tree)` quiesces all fixed 64-line `PORT_ROW` traffic along each row $r$.
     5. *Sub-phase 2 (Hop-2 Variable Drain)*: Every node runs `drain_tx_row_sched_p256` $\to$ `drain_tx_var_p256` across all $2^{36}$ Hop-2 buffers while servicing `PORT_ROW.RX` via `drain_home_var_p256` (`<= 1,113` hot WC, inserting only the $k$ valid records).
     6. *Sub-barrier 3A*: `bar_quiesce_axis_p256(ctx, mode=3, row_tree)` quiesces all variable `PORT_ROW` drain packets along each row $r$.
     7. *Resolution & Sub-barrier 3B (2D Global Stop)*: Resolve `CAND_BUF` via $O(1)$ 2-hop lookups (`CAND_CAP = REQ_CAP_NODE = 2^{37}`), check $[x]P \stackrel{?}{=} Q$ via RCB Alg 4/6 (setting `local_found in {0, 1}`), and execute `row_found = bar_tree_pass_p256(ctx, 4, row_tree, local_found)` followed by `global_stop = bar_tree_pass_p256(ctx, 4, col_tree, row_found)`. If `global_stop == 1`, halt and output $x$.

### 2.5 Five-Level Deadlock-Free Schedule, Distributed Quiescence Proof, & Packet-Event Charging

All five concurrent node roles (`Home/Sink`, `PORT_ROW`, `PORT_COL`, `PORT_YPIPE`, `PORT_BAR_COL`/`PORT_BAR_ROW`) run on one scalar AArch64 core per node over the five physically separate 1-packet hardware FIFO ports of `machine.md` Sec. 4 (`HW_FIFOS = 18,176 B/node`).

**Theorem 0B (Deadlock-Freedom, Exact Distributed Quiescence, Finite Stack Depth, & Packet-Event Charging)**:
1. **Strict Acyclic 5-Level Channel Hierarchy (Zero Circular Wait)**: Assign channel levels Level 0 (`Home/Sink`: `home_block_p256`, `drain_home_var_p256`, consuming `PORT_ROW.RX` with zero outgoing ports and zero `wfe`), Level 1 (`PORT_ROW.TX`: `tx_row_sched_p256`, `drain_tx_row_sched_p256`), Level 2 (`PORT_COL.TX`: `tx_col_sched_p256`, `drain_tx_col_sched_p256`; RX handlers `relay1_block_p256`, `drain_relay1_var_p256` call at most Level 1), Level 3 (`PORT_YPIPE`: `ypipe_tx_entry_p256`, `y_pipe_step_p256`, forward cohort DAG `0 -> ... -> 1023`), and Level 4 (`PORT_BAR_COL`, `PORT_BAR_ROW`: `bar_drain_tx_p256`, `bar_send_p256`, `bar_recv_p256`, `bar_tree_pass_p256`, `bar_quiesce_axis_p256`, executing strictly acyclic binary-tree up-reduce then down-broadcast with $\le 2$ children and $\le 1$ parent per node). Every waiting kernel drains all active strictly lower-level RX ports before sleeping on `wfe`.
   - *Proof of Deadlock-Freedom*: Suppose a non-empty set $S$ of cores blocks permanently, and let $v \in S$ wait at minimum blocked level $\ell \in \{1, 2, 3, 4\}$.
     - $\ell = 1$ (`PORT_ROW.TX` to $u$, incl. $u = v$): $u$'s `PORT_ROW.RX` must remain full, contradicting that Level-0 handlers never block and every active Level-1..4 poll drains `PORT_ROW.RX` first.
     - $\ell = 2$ (`PORT_COL.TX` to $u$, incl. $u = v$): $u$'s `PORT_COL.RX` must remain full; by minimality of $\ell = 2$, Level 1 never blocks permanently, and every active Level-2..4 poll drains `PORT_COL.RX` before sleeping — contradiction.
     - $\ell = 3$ (`PORT_YPIPE`): tail `pos = 1023` has `fwd_flag = 0` (never writes `PORT_YPIPE.TX`); backward induction from `1023` to `0` rules out TX blockage, forward induction from `0` to `1023` rules out RX blockage — contradiction.
     - $\ell = 4$ (`PORT_BAR_COL` or `PORT_BAR_ROW`): by minimality of $\ell = 4$, Levels 1–3 never block permanently. In `bar_tree_pass_p256`, upward reduction edges form a strict tree DAG (leaves send first; internal nodes receive both children before sending to parent), and downward broadcast edges form the reverse tree DAG (root sends first; leaves never send), with physically separate TX and RX 1-packet FIFOs and physically separate column (`PORT_BAR_COL`) and row (`PORT_BAR_ROW`) channels — contradiction.
2. **Exact Distributed 2-Pass Axis Quiescence Proof (`bar_quiesce_axis_p256`)**: Fix any column $c$ (`mode in {0, 1}`) or row $r$ (`mode in {2, 3}`):
   - *Step 1 (`bar_drain_tx_p256`)*: Before entering Pass 1, every node $(r, c)$ has finished injecting traffic for the current sub-phase and waits until its own active 1-packet TX FIFO is empty (`TX_READY == 1`). Because `TX_READY == 1` holds iff the interconnect has already moved its packet into the destination's 1-packet RX FIFO (zero hidden wire buffer!), at the time $t_1(u)$ node $u$ sends its Pass-1 `PORT_BAR` message up the binary tree, **every** packet ever sent by $u$ on that axis is already consumed or sitting in its destination's 1-packet RX FIFO.
   - *Step 2 (Pass 1 `bar_tree_pass_p256`)*: When the axis root completes the upward reduction at $t_{\text{root}} = \max_u t_1(u)$, **every** TX FIFO on that axis is empty, zero packets are in flight, and every remaining packet on that axis is already resident in its destination's 1-packet RX FIFO.
   - *Step 3 (Final 1-Shot Local RX Drain)*: Upon receiving the Pass-1 broadcast at $t_2(u) > t_{\text{root}}$, each node $u$ checks its local RX FIFO once and consumes its at-most-1 resident packet (`relay1_block`/`drain_relay1_var`/`home_block`/`drain_home_var`). Now every old-phase packet on that axis is gone!
   - *Step 4 (Pass 2 `bar_tree_pass_p256` with `pass2_mode = 2` on col, `4` on row)*: Pass 2 ignores the now-empty quiesced RX channel (while column Pass 2 still drains `PORT_ROW.RX` via `home_block_p256`), guaranteeing that even if a faster node exits Pass 2 first and begins sending next-phase packets on that axis, those packets wait harmlessly in the slower node's 1-packet RX FIFO until the slower node exits Pass 2 and enters the next-phase handler (**zero fixed/variable frame mixing**!).
   - *Sub-barrier 3B (Symmetric 2D Global Stop)*: After Sub-barrier 3A quiesces all `PORT_ROW` drain packets, every row runs `row_found = bar_tree_pass_p256(4, row_tree, local_found)` on `PORT_BAR_ROW`, then every column runs `global_stop = bar_tree_pass_p256(4, col_tree, row_found)` on `PORT_BAR_COL`, computing $\bigvee_{r, c} \text{local\_found}(r, c)$ identically on all $2^{72}$ nodes and forming a complete 2D barrier before group $g+1$.
3. **Finite Call-Stack Depth**: Max call depth is `bar_quiesce_axis` (`48 B`) $\to$ `bar_tree_pass` (`80 B`) $\to$ `bar_recv` (`48 B`) $\to$ `relay1_block` (`144 B`) $\to$ `tx_row_sched` (`48 B`) $\to$ `home_block` (`112 B`) — strictly $\le 6$ frames (`<= 480 B < 1 KiB`), zero mutual recursion.
4. **ARMv8 Event-Register Wakeup Invariant & Exact Packet-Event Charging (Zero External Barrier Events)**: Let $W(t)$ be completed `wfe` executions, $E(t) \in \{0, 1\}$ the ARMv8 Event Register, and $T(t)$ cumulative `0 -> 1` transitions of `RX_READY`/`TX_READY` across the node's 5 local hardware ports (`machine.md` Sec. 2). By induction on clock ticks, $W(t) + E(t) \le T(t)$ identically for all $t \ge 0$ (zero lost-wakeup races). Every poll iteration across **all** assembled schedulers and barrier kernels partitions disjointly into:
   - `wfe` iteration: $\le \texttt{wfe\_iter\_wc} = 10$ insts (charged once per `TX_READY` and once per `RX_READY` across all 5 ports!),
   - `PORT_ROW.RX` dispatch wrapper: $\le \texttt{rx\_row\_disp\_wc} = 7$ insts (charged once per incoming `PORT_ROW` packet),
   - `PORT_COL.RX` dispatch wrapper: $\le \texttt{rx\_col\_disp\_wc} = 9$ insts (charged once per incoming `PORT_COL` packet),
   - Data send wrappers: `txc_wrap = 20`, `txr_wrap = 18`, `dtxc_wrap = 20`, `dtxr_wrap = 18`, `ypipe_tx_wc = 52`, `ypipe_entry_wc = 65`,
   - Distributed barrier work per node per group (exact from `route_home_p256.s`!): `bar_drain_tx_wc = 26`, `bar_send_wc = 44`, `bar_recv_wc = 33`, `bar_tree_pass_wc = 292` ($\le 3$ sends + $\le 3$ recvs per binary-tree node, $O(1)$ independent of tree height $36$!), `bar_quiesce_wc = 646`, giving **`bar_grp_per_node = 4 * 646 + 2 * 292 = 3,168` insts/node/group** (`+180` insts/node/group in `no-LS64`), charged directly in `row sync_res`, `row phase0`, `W_opened_wc`, and `no-LS64`! $\square$

---

## 3. Exact Arithmetic, Canonicalization Invariants, Affine-Hashed LDEC, & Branchless `MontSqr`

### 3.0 Lemma 0 (Deterministic Arithmetic Range & Canonicalization Invariants)

Let $R = 2^{256} = p + \epsilon$ ($\epsilon = 2^{224} - 2^{192} - 2^{96} + 1 < 2^{224}$, so $p < R < 2p$).
1. **Strictly canonical `[0, p)` kernels (`gfp_mul_p256`, `gfp_sqr_p256`, `gfp_inv_p256`, `gfp_sub_mod_p`, `gfp_add_mod_p_canon`, `gfp_shl64_mod_p`, `ychain_batch_p256`, `yprep_p256`, `tbld_tau0_p256`, `tbld_comb_p256`)**:
   - For all $a, b \in [0, p)$, $(ab + mp)/R < 2p - 1$. Both `gfp_mul_p256` (`115` constant insts) and `gfp_sqr_p256` (`93` constant insts) append a 12-insn branchless 257-bit subtraction of $p$ (`adc` + `adds/sbcs` + `4x csel cs`), returning the unique residue in $[0, p)$ (e.g., `gfp_sqr_p256(p - 2^{128}) = 1 < p`).
   - `gfp_inv_p256` accepts any lazy $a \in [0, R)$, branchlessly canonicalizes $a \mapsto a \bmod p \in [0, p)$ on its private stack at entry ($R < 2p$), and executes $255\mathrm{S} + 13\mathrm{M}$ canonically, returning $[0, p)$ (`0` on $a \in \{0, p\}$).
   - Thus `gfp_sub_mod_p` never receives a $[p, R)$ operand: every `ychain_batch_p256` output $(x_{\text{mont}}, y_{\text{mont}})$, `yprep_p256`'s $\sigma_1 t^2$, and `yprep_p256`'s internal $y_{Y,\text{std}} = \mathrm{MontMul}(y_{Y,\text{mont}}, 1)$ lie strictly in $[0, p)$.
   - In `gfp_shl64_mod_p`, $S_1 < (2^{32}-1)R$ and $S_2 = (S_1 \bmod R) + x_{12}\epsilon < 2p$, returning exact $(a \cdot 2^{64}) \bmod p \in [0, p)$. In `yprep_frac256_p256`, $t_9 = 0$ identically for all $v \in [0, p)$, returning exact $\lfloor v R / p \rfloor$.
2. **Closed lazy `[0, R)` kernels (`fwd_pair_p256`, `bwd_pair_p256`, `mont1_delta_add_p256`)**:
   - `fwd_pair_p256` sums 7 canonical $[0, p)$ values ($c \le 6$), giving $S_{\text{fold}} < R + 6\epsilon < 2p \implies q_j \in [0, R)$.
   - For all $a, b \in [0, R)$, $(ab + mp)/R < R + p - 2 < 2R$, so 1-shot `b.cc` `sub p` closes $[0, R)^2 \to [0, R)$, and branchless `MontSqr` gives $w_{\text{raw}} < R + p < 2R$ ($c \in \{0, 1\}$, 43-bit `comb` Win 5 exact). In `bwd_pair_p256`, $t - x_2 \in [0, R)$ and $i_1' + t_{\text{red}}(I_{12}') < 3R$ (`x15 in {0,1,2}`), folded into $[0, R)$ by `fold1` + $\le 2$ passes of `L_bp_i2_fold2`. All 6-window splits and `[-21, +9]` LDEC bounds hold deterministically on $[0, R)$.

### 3.1 Affine-Hashed LDEC Identity with Sign Coin $\sigma_1$

For $X = (x_X, y_X), Y = (x_Y, y_Y) \in E(\mathbb{F}_p)$ ($x_Y \neq x_X$), let $t = x_Y$, $i = (t - x_X)^{-1} \bmod p$, $i' = \sigma_1 i$, and $w = i^2 = (i')^2 \bmod p$. Using $y_Y^2 - y_X^2 = (t - x_X)(t^2 + t x_X + x_X^2 - 3)$ and $f(z) = (M_{\text{hash}} z + A_{\text{hash}}) \bmod p$:
$$f\bigl(x(X \pm Y)\bigr) \;\equiv\; \underbrace{\bigl(M_{\text{hash}} x_X + A_{\text{hash}} + \sigma_1 M_{\text{hash}} (3x_X^2 - 3) i'\bigr)}_{T_1(i')} + \underbrace{\bigl(M_{\text{hash}} \cdot 2 y_X^2 w\bigr)}_{T_2(w)} \mp \underbrace{(2 y_Y) \cdot \bigl((M_{\text{hash}} y_X w) \bmod p\bigr)}_{T_3(Y, w)} \pmod{p}.$$
`c1` stores the top 192 bits of the 6-window decomposition of $T_1(i')$ (folding $M_{\text{hash}} x_X + A_{\text{hash}}$ into Win 0); `comb` packs both 256-bit $u = (M_{\text{hash}} y_X w) \bmod p$ and 192-bit `frac256` of $T_2(w)$ into one 64B `ld64b` row; `yprep_p256` precomputes $\alpha_k = \mathrm{frac}_{256}((2 y_Y 2^{64k}) \bmod p)$ ($k=0..3$) and $\mathrm{carry\_fold}[c] = \lfloor \mathrm{frac}_{256}((c \cdot 2 y_Y 2^{256}) \bmod p)/2^{64} \rfloor$ ($c=0..5$). Folding $(M_{\text{hash}}, A_{\text{hash}}, \sigma_1)$ adds zero hot-loop instructions.

### 3.2 Branchless `MontSqr` Carry Absorption into 43-Bit `comb` Window 5

For any $i'_m < 2^{256}$, $w_{\text{raw}} = ((i'_m)^2 + mp)/2^{256} < 2^{256} + p < 2 \cdot 2^{256}$, so $w_{\text{raw}} = w_{\text{lo}} + c \cdot 2^{256}$ with $c \in \{0, 1\}$. `bwd_pair_p256` captures $c$ in `x30` via `adc x30, xzr, xzr` and indexes 43-bit `comb` Window 5 first via `extr x15, x30, x27, #22` ($(c \ll 42) \mid (w_{\text{lo}} \gg 214) \in [0, 2^{43})$), making **both `MontSqr` calls 100% branchless**.

### 3.3 Exact 192-Bit Real-Value LDEC Error Envelope ($[-21, +9]$) & 18-Bit Guard Band

Working directly in $\mathbb{R} / 2^{192}\mathbb{Z}$ (no intermediate $\lfloor C \rfloor - \lfloor T \rfloor$ floors): let $C_{\text{real}} := 2^{192}(T_1(i') + T_2(w) \bmod p)/p$, $T_{\text{real}} := 2^{192}(T_3(Y, w) \bmod p)/p$, and $R_{\text{real}}^{\pm} := 2^{192} f(x(X \pm Y))/p \equiv C_{\text{real}} \mp T_{\text{real}} \pmod{2^{192}}$, so $L_{\text{exact}}(X \pm Y) = R_{\text{real}}^{\pm} - \{R_{\text{real}}^{\pm}\}$ ($\{R_{\text{real}}^{\pm}\} \in [0, 1)$).
- **Table sum $A = (\widehat{c}_1 + \widehat{c}_2) \bmod 2^{192}$**: Each window $j$ in `tbld_c1_p256`/`tbld_comb_p256` accumulates $b_j + w_j s_j \pmod{2^{256}}$ ($w_j < 2^{43}$) and shifts `>> 64`, dropping $< 1 + 2^{-21}$. Summing 12 windows: $A \equiv C_{\text{real}} - \Delta_A \pmod{2^{192}}$ with $\Delta_A \in [0, 12 + 12\cdot 2^{-21}) \subset [0, 12.00001)$.
- **Truncated product $B = \widehat{\mathrm{TP}}(2 y_Y; u) \bmod 2^{192}$**: `carry_fold[c]` drops $< 1$ and each of 4 limbs drops $< 2$ strictly, giving $B \equiv T_{\text{real}} - \Delta_B \pmod{2^{192}}$ with $\Delta_B \in [0, 9)$ strictly.
- **Direct integer error $\delta_{\pm} := (\widehat{L}(X \pm Y) - L_{\text{exact}}(X \pm Y)) \bmod 2^{192}$**:
  - $X + Y$: $\delta_+ \equiv -\Delta_A + \Delta_B + \{R_{\text{real}}^+\} \in (-12.00001, +10) \implies \delta_+ \in [-12, +9]$ strictly!
  - $X - Y$: $\delta_- \equiv -\Delta_A - \Delta_B + \{R_{\text{real}}^-\} \in (-21.00001, +1) \implies \delta_- \in [-21, 0]$ strictly!
  - Union: $\delta(Z) \in [-21, +9]$ **deterministically for every** $Z \in E(\mathbb{F}_p)\setminus\{\mathcal{O}\}$.
- Define $\mathrm{key}_{174}(Z) := \lfloor L_{\text{exact}}(Z)/2^{18} \rfloor$ and $E_{\text{good}}(f) := \{ Z \in E(\mathbb{F}_p)\setminus\{\mathcal{O}\} : (L_{\text{exact}}(Z) \bmod 2^{18}) \notin \{0..20\} \cup \{2^{18}-9..2^{18}-1\} \}$ ($30$ forbidden residues mod $2^{18}$). On $E_{\text{good}}(f)$, $\lfloor \widehat{L}(Z)/2^{18} \rfloor = \mathrm{key}_{174}(Z)$ identically, and deterministically for every $f$:
  $$|E_{\text{bad}}(f)| \;\le\; 2 \cdot 30 \cdot 2^{174} \cdot \lceil p / 2^{192} \rceil + 1, \qquad E_{\text{good,lb}} := r - |E_{\text{bad}}|, \qquad \eta_{\text{guard}} := |E_{\text{bad}}|/r \le 0.000228882.$$

### 3.4 Exact Zero-Heuristic Branch Probabilities (Theorem 1 & Deterministic Counting)

**Theorem 1 (Exact Montgomery Sign-Pairing)**: For any $a, b \in \{1, \dots, p-1\}$, $S(a,b) := (ab + m(a,b)p)/2^{256}$ satisfies $m(a,b) + m(p-a,b) \in \{0, 2^{256}\}$, so $S(a,b) + S(p-a,b) \le (1 + (p-1)/2^{256})p < 2p < 2\cdot 2^{256}$; thus at most one of $S(a,b), S(p-a,b)$ is $\ge 2^{256}$.

Applying Theorem 1 and root counting to every conditional `sub P` in `fwd_pair_p256`/`bwd_pair_p256`:
1. **`fwd_pair` `efold` (`6` insts)**: Overflow forces $q_j \bmod p \in [\epsilon, 7\epsilon) \implies \Pr[\text{efold}] \le 24\epsilon/r < 2^{-27}$.
2. **`fwd_pair` $P_j$, `bwd_pair` $B_{\text{next}}, I_{12}, i_1'$ (`6` insts each)**: Pairing $r_1 \leftrightarrow p - r_1$ ($P_j, B_{\text{next}}$) or $\sigma_1 \leftrightarrow -\sigma_1$ ($I_{12}, i_1'$) gives $\le \frac{1}{2} + \frac{16\epsilon}{r}$ (explicitly excluding lazy $[p, R)$ operands and zero-product batches).
3. **`bwd_pair` $t - x_2$ (`6` insts)**: Charged at 100% deterministic worst case ($p = 1$).
4. **`bwd_pair` $i_2' = i_1' + t_{\text{red}}(I_{12}')$ (`fold1` = 9 insts, `fold2` WC = 16 insts)**: Outside lazy/zero operands ($\le 16\epsilon/r$), whenever $m_1(u_+) = (u_+ d^*) \bmod 2^{64} < 2^{64} - d^*$, $S(+) + S(-) = 2p < 2R$, giving $\Pr[\text{fold1}] \le \frac{9}{16} + \frac{16\epsilon}{r}$. For `fold2`, $t_{\text{red}} < p + 2^{250}$ gives $\Pr[\text{fold2}] \le \frac{2\cdot 2^{250}}{r} + \frac{4\epsilon}{r} \approx \frac{1}{32}$.
5. **`bwd_pair` `MontSqr(i_1')` & `MontSqr(i_2')`**: 100% branchless (Sec. 3.2).

---

## 4. Exact $|E_{\text{good}}| - 8$ Conditional Law & Cross-Pool Chen-Stein Survival Bound

Fix any cross-pool unordered pair $e = (\ell_1, \ell_2)$ with $\ell_1 = X_1 + s_1 Y_{c_1}(u_1)$, $\ell_2 = X_2 + s_2 Y_{c_2}(u_2)$ from distinct $X$-pools ($p_1 \neq p_2$). Let $I_e = 1$ iff: (1) $Y_{c_1}(u_1) \notin \{\mathcal{O}, \pm X_1\}$ and $Y_{c_2}(u_2) \notin \{\mathcal{O}, \pm X_2\}$, (2) $c_{c_1} \neq \pm c_{c_2}$, and (3) $\ell_1, \ell_2 \in E_{\text{good}}(f)$ with $x(\ell_1) = x(\ell_2)$ ($\ell_1 = \pm \ell_2$).

**Lemma 2 (Exact $|E_{\text{good}}| - 8$ Conditional Collision Law)**:
Conditioned on $f$ and $I_e = 1$, $Z^* := \ell_1 \in E_{\text{good}}(f)$ satisfies
$$\Pr[Z^* = z \mid I_e = 1, f] \;\le\; \frac{1}{|E_{\text{good}}(f)| - 8} \;\le\; \frac{1}{E_{\text{good,lb}} - 8} \qquad \forall z \in E_{\text{good}}(f),$$
and $p_{\text{pair,lb}} := \frac{2(E_{\text{good,lb}} - 8)}{r^2}\frac{r-3}{r-1} \le \Pr[I_e = 1 \mid f] \le \frac{2}{r} =: p_{\text{pair,ub}}$.

*Proof*: Because $c_1 \neq c_2$ are independent segments, $(Y_1, Y_2)$ is uniform on $E(\mathbb{F}_p)^2$ independent of $(c_{c_1}, c_{c_2})$ via $b_{c_1}, b_{c_2}$. Each $(z, \tau) \in E_{\text{good}}(f) \times \{\pm 1\}$ uniquely determines $Y_1 = s_1(z - X_1)$ and $Y_2 = s_2(\tau z - X_2)$, with $\le 6 \le 8$ points $z \in \{X_1, 2X_1, \pm X_2, \pm 2X_2\}$ excluded by $Y_i \in \{\mathcal{O}, \pm X_i\}$. Every surviving $(z, \tau)$ has equal probability $1/r^2$. $\square$

**Lemma 3 (Cross-Pool Chen-Stein Survival Upper Bound — Complete Rank-1 / Rank-2 Same-Step Proof)**:
Let $\Gamma(g) = \binom{N_{\text{pools}}}{2} (\text{cohorts/pool})^2 (g \cdot N_{\text{seg,grp}} L_{\text{seg}} M_{\text{coh}})^2$ and $W_g = \sum_{e \in \mathcal{E}_g} I_e$. On $E_{\text{sidon}}$, consider any two distinct cross-pool pairs $e = (\ell_1, \ell_2)$ and $e' = (\ell_1', \ell_2')$ sharing both segments $(c_1, c_2)$:
1. **Same step pair $(u_1, u_2)$** ($Y_1 = Y_{c_1}(u_1)$, $Y_2 = Y_{c_2}(u_2)$; $X_1, X_1' \in \text{Pool}(p_1)$, $X_2, X_2' \in \text{Pool}(p_2)$, $p_1 \neq p_2$, $s_i, s_i' \in \{\pm 1\}$): Simultaneous collision $I_e = I_{e'} = 1$ requires $(\tau, \tau') \in \{\pm 1\}^2$ satisfying the $2 \times 2$ linear system over $\mathbb{F}_r$ (odd prime $r$, $2 \in \mathbb{F}_r^\times$):
   $$\begin{pmatrix} s_1 & -\tau s_2 \\ s_1' & -\tau' s_2' \end{pmatrix} \begin{pmatrix} Y_1 \\ Y_2 \end{pmatrix} = \begin{pmatrix} \tau X_2 - X_1 \\ \tau' X_2' - X_1' \end{pmatrix}, \qquad \det M(\tau, \tau') = -s_1 \tau' s_2' + s_1' \tau s_2 \in \{0, +2, -2\}.$$
   - *Rank 1 ($\det M = 0$)*: Eliminating $(Y_1, Y_2)$ yields $(s_1' s_1) X_1 - X_1' - (s_1' s_1 \tau) X_2 + \tau' X_2' = \mathcal{O}$. Disjointness $\text{Pool}(p_1) \cap \text{Pool}(p_2) = \emptyset$, $e \neq e'$, odd $r$, and $E_{\text{sidon}}$ force **0 solutions** identically.
   - *Rank 2 ($\det M = \pm 2 \neq 0 \bmod r$)*: Exactly **2** of the 4 sign pairs $(\tau, \tau')$ are nonsingular, each uniquely determining $(Y_1, Y_2) \in E(\mathbb{F}_p)^2$, so $\Pr[I_e = I_{e'} = 1 \mid E_{\text{sidon}}, f] \le \frac{2}{r^2} < \frac{4}{(r-1)^2} = p_{\text{pair,ub}}^2 (r/(r-1))^2$.
2. **Different step pair ($u_1' \neq u_1$ or $u_2' \neq u_2$)**: 2-wise uniformity within segments gives $\le (2/r)^2 (r/(r-1))^2$.
3. **Exactly 1 shared segment**: Independence of the unshared segment gives $\le (2/r)^2$.

Thus **every** 2-segment pair $e' \neq e$ is strictly covered by $b_{2,\text{2seg}}(g) = 2 \Gamma(g) L_{\text{seg,leaves}}^2 p_{\text{pair,ub}}^2 (r/(r-1))^2$. By Chen-Stein (Arratia-Goldstein-Gordon, Thm. 1), for all $g = 1, \dots, G_{\text{grp}}$,
$$\Pr[W_g = 0 \mid E_{\text{sidon}}, f] \;\le\; \exp\bigl(-\Gamma(g) p_{\text{pair,lb}}\bigr) + b_1(g) + b_{2,\text{1seg}}(g) + b_{2,\text{2seg}}(g) =: p_s[g],$$
with $b_1(g) = b_{2,\text{1seg}}(g) = 4 \Gamma(g) S_g L_{\text{seg,leaves}} p_{\text{pair,ub}}^2$. At $g = 512$, $\mu_{G,\text{lb}} \ge 11.022266$, $b_1 + b_2 < 10^{-24}$, and $p_{\text{no-coll}} = p_s[512] \le 1.6334 \times 10^{-5}$. $\square$

---

## 5. Theorem 0: Selection-Bias-Free Capacity, 14 EiB Linear Probing, & Actual Stopping

### 5.1 Fixed-Pair Weighted Union Bound (Zero Winner-Selection Bias)

Let $D \in \{0, 1\}$ indicate verified secret recovery, and for each cross-pool pair $e \in \mathcal{E}_{G_{\text{grp}}}$ let $F_e = 1$ iff $e$ is lost to `PROBE_CAP = 128`, `CAND_CAP = 2^{37}`, or `REQ_CAP_NODE = 2^{37}`. Let $E_{\text{zero-batch}}$ be the event that any Montgomery batch inversion anywhere encounters a zero denominator ($\delta_{\text{zero-batch}} := 2 S_{\max}/r \le 1.9520 \times 10^{-38}$). Deterministically,
$$\{D = 0\} \;\subseteq\; \{W_{G_{\text{grp}}} = 0\} \;\cup\; E_{\text{fail,det}}, \qquad E_{\text{fail,det}} := E_{\text{phase0}} \cup E_{\text{rej}} \cup E_{\text{zero-batch}} \cup \Bigl\{\sum_e I_e F_e \ge 1\Bigr\},$$
and by Markov + linearity over all pairs $e$, $\Pr[\sum_e I_e F_e \ge 1] \le \Gamma(G_{\text{grp}}) p_{\text{pair,ub}} \max_e \Pr[F_e = 1 \mid I_e = 1] = \mu_{\text{ub}} \delta_{\text{cap,fixed}}$.

### 5.2 Exact Expanded-Cell Preimages (`Lemma 4A`) & 14 EiB Linear Probing

**Lemma 4A (Deterministic Expanded-Cell Preimage Bound, Covering $E_{\text{good}}$ and $E_{\text{bad}}$)**:
For any subset $C \subseteq \mathbb{Z}_{2^{192}}$, define $S^{\text{exp}}(C) := \{ v \in \mathbb{F}_p : \exists\, \delta \in [-21, +9] \text{ s.t. } (\lfloor 2^{192} v/p \rfloor + \delta) \bmod 2^{192} \in C \}$. Every emitted $Z \in E(\mathbb{F}_p)\setminus\{\mathcal{O}\}$ satisfies $\widehat{L}(Z) \in C \implies f(x(Z)) \in S^{\text{exp}}(C)$ deterministically. For any contiguous $W$-integer interval $C \subset \mathbb{Z}_{2^{192}}$, $|S^{\text{exp}}(C)| \le \lceil (W + 30)p/2^{192}\rceil + 2$:
- 174-bit key ($W = 2^{18}$): $w_{174,\text{exp}}$; 164-bit slice ($W = 2^{28}$): $w_{164,\text{exp}}$; 136-bit `(d0,d1,L1)`: $w_{136,\text{exp}} = 2^{28} w_{164,\text{exp}}$; 72-bit node: $w_{\text{node,exp}} = 2^{92} w_{164,\text{exp}}$; $L$ buckets $I_{L,b}$: $v_{\text{exp}}(L) = 2^{28} \lceil 512 L / 7 \rceil w_{164,\text{exp}}$.
- Since $30 < 2^{18} < 2^{28}$, each $v \in \mathbb{F}_p$ lies in $\le 2$ expanded cells, bounding same-$Y$ sibling collision probabilities by $2 w_{174,\text{exp}}/(p-1)$, $2 w_{136,\text{exp}}/(p-1)$, and $2 v_{\text{exp}}(\cdot)/(p-1)$ respectively.

**Lemma 4 (2-Wise Hash Bucket-Mass Concentration on Expanded Preimages)**:
For fixed $S = S_{L, b}^{\text{exp}}$ ($|S| \le v_{\text{exp}}(L)$), $N_f(S)$ has $\mu_S = (r-1)|S|/p$ and $\mathrm{Var}_f(N_f(S)) \le 2 \mu_S$. For $\varepsilon_{\text{hash}} = 2^{-20}$, Chebyshev gives $\Pr_f[\mathrm{Heavy}_f(L, b)] \le \frac{2}{\varepsilon_{\text{hash}}^2 \mu_S} \le 2^{-85}/L$; on its complement every independent leaf lands in $I_{L,b}$ with prob $\le (1+\varepsilon_{\text{hash}}) v_{\text{exp}}(L)/p =: q_L^{\text{eff}}$ (zero Weil sums).

**Lemma 5 (Linear-Probing Run Lemma & Fixed-$b$ Reduction)**:
Probing $\ge m$ full 2-slot buckets from $b^*$ implies $\exists L \in [m, \mathrm{HH\_BKTS}]$ whose interval $I_{L,m}(b^*) = [b^*+m-L, b^*+m-1]$ received $\ge 2L$ primary keys. Covering $[128, 7\cdot 2^{55}]$ by $248$ scales $[L_{\text{cur}}, L_{\text{hi}}]$, bounding extra leaves of $(c_1, c_2)$ (or subtracting $2 L_{\text{seg,leaves}}$ for $L_{\text{hi}} > 2^{40}$), and passing from $Z^* \mid (I_e=1, f, W_{-e})$ to a fixed $b$ via Lemma 2 with factor $\frac{N_{\text{bkts}} \cdot 2 v_{\text{exp}}(1)}{E_{\text{good,lb}} - 8} \approx 2.024$, taking $\min(\text{Bernoulli Chernoff}, \text{Chebyshev})$ outside $\mathrm{Heavy}_f$ gives:
$$\delta_{\text{probe,fixed}} \le 8.4551 \times 10^{-9}, \quad \delta_{\text{cand,fixed}} \le 1.6442 \times 10^{-7}, \quad \delta_{\text{req,fixed}} \le 3.2876 \times 10^{-7},$$
$$\delta_{\text{cap,tot}} \le 5.5304 \times 10^{-6}, \qquad \delta_{\text{fail,det}} \le 5.5365 \times 10^{-6}, \qquad \mathrm{lo}_{\text{run}} \ge 0.999978129624622.$$

### 5.3 Actual-Stopping Continuation Work Tail ($A_g^{\text{run}} \le \mathbf{1}_{W_g = 0} + \mathbf{1}_{E_{\text{fail,det}}}$)

Because $W_g \ge 1$ and $\neg E_{\text{fail,det}}$ guarantee verified termination by end of group $g$, $A_g^{\text{run}} \le \mathbf{1}_{W_g = 0} + \mathbf{1}_{E_{\text{fail,det}}}$ deterministically, yielding
$$\mathbb{E}[\text{opened work}] \;\le\; \mathbb{E}[W_{\text{prep}}] + \sum_{g=0}^{G_{\text{grp}}-1} \mathbb{E}\bigl[\mathbf{1}_{W_g = 0} C_g\bigr] + \delta_{\text{fail,det}} W_{\text{opened,wc}},$$
with **every-path** deterministic worst case $W_{\text{opened,wc}} \le 2^{132.448210}$ units (`row cap_tail = 0.2717` insts/inc, `0.048%` of $E_{\text{run}}$; Phase-0 sort + linear exact-size-2 scan bounded on every path by $450 \cdot \mathrm{P0\_RECV\_CAP}$ per node!).

### 5.4 Exact Stopping-Time Conditional Cost Theorem & Segment-Local Efron–Stein

1. **Group-$g$-independent work (`leaf_hot`, `xport_hot`, `grp_drain`, `sync_res` barriers)**: $\{W_g = 0\}$ is $(\mathcal{F}_{g-1}, f)$-measurable and strictly independent of $\sigma_1$, group-$g$ segment seeds, and group-$g$ batch blinds $r_{1,c,b}$. Every Theorem 1 branch bound, Packet-Event Charging scheduling bound, and distributed `PORT_BAR` barrier bound holds conditionally given $(\mathcal{F}_{g-1}, f)$, so the tower property yields $\mathbb{E}[\mathbf{1}_{W_g=0} C_g^{\text{leaf+xport+drain+bar}}] \le p_s[g] \cdot \bar{C}_g^{\text{leaf+xport+drain+bar}}$.
2. **64-bit `L1` verifies (`17` insts) & 174-bit candidates**: Conditioned on $(S^{(-c_g)}, f, \sigma_1)$, every prior leaf fixes one expanded 136-bit (resp. 174-bit) cell of deterministic curve-point mass $\le 2 w_{136,\text{exp}}/r$ (resp. $2 w_{174,\text{exp}}/r$), while intra-segment $c_g$ matches are independent of $(\mathcal{F}_{g-1}, W_g)$.
3. **Home linear-probing cost $C_g^{\text{probe}}$ (Segment-Local Batching + Monotonicity + Leave-One-Out + $(f,\sigma_1)$-Conditioned Efron–Stein)**:
   Because $L_{\text{seg}} = 2^{20} = 512 \cdot B_Y$ exactly, every `fwd_pair`/`gfp_inv`/`bwd_pair` batch lies 100% inside a single segment $c$. Define the independent segment random vector $S_c := ((b_c, c_c, s_c), \{r_{1,c,b}\}_{b=0}^{511})$ and condition on both startup coins $(f, \sigma_1)$ ($\{W_g = 0\} \perp \sigma_1$). Then **every** emitted approximate bucket $\widehat{b}(z)$ of every leaf $z \in c$ — including every lazy $[0, R)$ Montgomery representative and its error $\delta(z) \in [-21, +9]$ — is a deterministic function of $(S_c, f, \sigma_1)$ alone; replacing $S_c \to S_c'$ changes zero emitted records or lazy representatives of any $c' \neq c$.

   With $\phi_b(\mathrm{occ}) := 8 \mathbf{1}_{\mathrm{occ}(b)\ge 1} + 4 \mathbf{1}_{\mathrm{occ}(b)=2} + 15 \sum_{m=1}^{128} \mathbf{1}_{\forall j \in [0, m-1]:\, \mathrm{occ}(b+j)=2} \in [0, 1932]$:
   - *Step A (Order-Invariance & Monotonicity)*: Uncapped 2-slot linear probing $\tilde{T}(B)$ is permutation-invariant, adding/deleting 1 record changes $\tilde{T}(B)$ at $\le 1$ bucket, and actual `PROBE_CAP = 128` table $T^{(t)} \le \tilde{T}^{(t)}$ pointwise, so $T_{\text{at } z} \le \tilde{T}_g^{(-z)}$.
   - *Step B (Leave-One-Segment-Out)*: With $L_{\text{win}} := 2 L_{\text{seg,leaves}} + 128$, either $\phi_{\widehat{b}(z)}(\tilde{T}_g^{(-z)}) \le \phi_{\widehat{b}(z)}(\tilde{T}_g^{(-c_g)})$, or $c_g$ hits a zero-denominator batch ($\le 2 L_{\text{seg}} M_X / r$) or places $z' \in c_g \setminus \{z\}$ within $[-L_{\text{win}}, +127]$ of $\widehat{b}(z)$ ($p_{\text{own,prox}} < 2^{-53}$), or $\tilde{T}_g^{(-c_g)}$ alone has $\ge 2L - L_{\text{seg,leaves}}$ primary leaves in $[b-L, b-1]$ for some $L \ge L_{\text{win}}$. Both remainders are charged unconditionally ($\mathbf{1}_{W_g=0} \le 1$).
   - *Step C (Tower Property + Efron–Stein on $\Psi_g \mid (f, \sigma_1)$)*: For each leaf slot $(X, s, t)$ in segment $c_g$ (batch $b$), $w_{b'}^{(X, s, t)}(f, \sigma_1) := \Pr_{S_{c_g}}[\widehat{b}(z) = b' \mid f, \sigma_1]$ satisfies $\sum_{b'} w_{b'} \le 1$ and $w_{b'}^{(X, s, t)}(f, \sigma_1) \le (2 v_{\text{exp}}(1) + 2 B_Y M_X)/r$ (including the batch zero-denominator guard). Replacing $S_c \to S_c'$ changes every $\tilde{T}_g^{(-c_g)}$ at $\le 2 L_{\text{seg,leaves}}$ buckets and $\phi_{b'}$ at $\le 256 L_{\text{seg,leaves}}$ buckets, giving $|\Psi_g(S) - \Psi_g(S^{(c \to c')})| \le \Delta_{\text{ES}} := 256 L_{\text{seg,leaves}} C_{\text{probe,max}} (2 v_{\text{exp}}(1) + 2 B_Y M_X)/r \approx 1.01 \times 10^{-22}$, and by Efron–Stein + Cauchy–Schwarz, $\mathbb{E}[\mathbf{1}_{W_g=0}\Psi_g \mid f, \sigma_1] \le \Pr[W_g=0 \mid f]\mathbb{E}[\Psi_g \mid f, \sigma_1] + \sqrt{C_g/2}\,\Delta_{\text{ES}}$.
   - *Step D ($f$-Free Bernoulli Chernoff + Slot-0 Overflow + Global Zero-Batch Guard)*: Excluding $\mathrm{Bad}_{f,\sigma_1}(b')$ and any global zero-denominator batch ($\le S_{\max}/r$) unconditionally yields $\bar{c}_{\text{bern}}(g)$ (with exact Slot-0 overflow $N([b'-L, b'-1]) \ge 2L+1$) plus total ES/LOO/bad slack **`0.015734` insts/inc** (exact `math.isqrt` ceiling in `ledger.py`).

---

## 6. Complete Exact Cost Ledger (All Work Included Once)

Every instruction count below is parsed directly from `field_fwd_p256.s` (`1,056` insns), `bwd_emit_p256.s` (`1,037` insns), and `route_home_p256.s` (`1,479` insns; total `3,572` static insns = `14,288 B` `.text`) by `ledger.py` using exact Python `Fraction` arithmetic and verified in `a64_sim.py` / `experiment.py`.

### 6.1 Measured Kernel, Scheduler, & Distributed Barrier Instruction Counts

| Kernel / Component | Static Hot / Path | Static WC / Cold | Verification in `a64_sim.py` (`experiment.py`) |
| --- | --- | --- | --- |
| `gfp_mul_p256` / `gfp_sqr_p256` (canonical `[0, p)`) | `115` / `93` | `115` / `93` | Constant `115` / `93` steps (incl. `p - 2^128 -> 1 < p`) |
| `gfp_sub_mod_p` / `gfp_shl64_mod_p` | `12` / `32` | `18` / `42` | Exact borrow WC `18`; extremal `shl64` exact |
| `gfp_inv_p256` (entry canon + `255S+13M`) | `26,954` | `27,670` | Constant `26,954` steps ($\le 27{,}670$), lazy `p, p+1, R-1` exact |
| `ychain_batch_p256(B)` (`5B-3` M, `6B` S, `B` Sq, `1` Inv) | — | `27,341 + 843 B` (`1,753,805` at `2048`) | Verified exact formula & slope across `B = 1, 4, 64` |
| `yprep_p256` (`yY_mont->yY_std`, $\sigma_1 = \pm 1$) | — | `4,866` | Bit-exact & $\le 4{,}866$ incl. `p - 2^128` at $\sigma_1 = -1$ |
| `ypipe_tx_entry_p256` / `y_pipe_step_p256` (`10` lines) | — | `52` / `65` (+ `19` pro/epi, `wfe <= 10`) | Verified in concurrent 1x3 `MeshClusterSim` with cross-traffic |
| `fwd_pair_p256` / `bwd_pair_p256` (1 pair = 2 inc) | `155` / `843` | `167` / `892` (+ `28`/`29` pro/epi) | Exact `<= 195` / `<= 921` steps (both $\sigma_1 = \pm 1$) |
| `block_tx_128_p256` / `relay1_block_p256` / `home_block_p256` | `207` / `992` / `871` | `+17` fl / `8, 4, 15, 17` cold | Exact `204` / `992` / `871` hot, `894` on collision |
| `drain_tx_var` / `drain_relay1_var` / `drain_home_var` | — | `475` / `1,238` / `1,113` | Verified `k=0,1,5,6,128` with poisoned stale tails & odd-`k` recovery |
| Data Schedulers (`tx_col/row`, `drain_tx_col/row`) | `txc=20`, `txr=18` | `wfe_iter=10`, `rx_row=7`, `rx_col=9` | Verified deadlock-free on saturated 2x2 `MeshClusterSim` (`WFE <= TX+RX`) |
| Distributed Barriers (`bar_drain_tx`, `bar_send`, `bar_recv`, `bar_tree_pass`, `bar_quiesce_axis`) | `26`, `44`, `33` | `tree_pass=292`, `quiesce=646`, **`3,168`/node/grp** | Executed end-to-end in 2x2 `MeshClusterSim` (zero host quiescence!) |
| `zero_zva_256` (`16 KiB`) / `gate_p256` | `130` / `6` | `130` / `6` | Exact `132` (`16 KiB`) / constant `6` steps |

### 6.2 Full Opened-Run & Total Work Breakdown (`ledger.py`)

With $E_{\text{inc,open}} = \frac{S_{\max}}{2} \cdot \frac{1}{G_{\text{grp}}} \sum_{g=0}^{G_{\text{grp}}-1} p_s[g]$ ($E_{\text{factor}} \le 0.267913275$):

| Ledger Row | Exact Expected Insts / Inc (Ceil) | Share of $E_{\text{run}}$ | Scope Included |
| --- | ---: | ---: | --- |
| `leaf_hot` | `514.6593` | `91.092%` | `fwd_pair` (`79.500`) + `bwd_pair` (`432.299`) + `gfp_inv` + scheduled `y_pipe_step` (`65+20` wfe) + leader `ychain_2048_wc/2048`, `yprep`, `ypipe_tx` (`52+10` wfe), re-seed & glue (`2.860`) |
| `xport_hot` | `37.6250` | `6.659%` | Hop-1 (`20` stub + `20` `txc` + `207` `btx` + `9` `rx_col` + `20` wfe + `992` `r1`) + Hop-2 (`17` stub + `18` `txr` + `207` `btx` + `7` `rx_row` + `20` wfe + `871` `hb`) (`2` recs/inc) |
| `home_cold` | `4.0605` | `0.719%` | Sec. 5.4 segment-local $(f,\sigma_1)$-conditioned Efron–Stein probing (`8` Slot-1 incl. overflow, `4` full, `15` step, `0.0157` ES/LOO slack) + exact `17`-inst `L1` verifies |
| `zero_init` | `3.9950` | `0.707%` | Startup 256B `DC ZVA` zeroing of `14.0 EiB` `HH_TABLE` + `HOP1/2_PTRS` init |
| `tbl_build` | `3.1653` | `0.560%` | Per-node 6-window table builds (`28` `tau0` + `56` `c1` + `56` `comb` [win5=43b]) + $(M_{\text{hash}}, A_{\text{hash}}, \sigma_1)$ fold |
| `grp_drain` | `0.9983` | `0.177%` | Scheduled count-aware partial drain (`dtxc+dtx+rx_col+dr1+dtxr+dtx+rx_row+dhb+4*wfe = 3,395` insts/buf across all $2^{36}$ destinations per executed group; zero stale tail!) |
| `cap_tail` | `0.2717` | `0.048%` | Actual-stopping continuation tail $\delta_{\text{fail,det}} \cdot W_{\text{opened,wc}}$ (every-path bounded Phase-0 sort + linear exact-size-2 scan!) |
| `phase0` | `0.2130` | `0.038%` | Cold Phase-0 pairwise-independent mining (`ychain`, `[a_c]P/[s_c]P`, `z=MontMul`, scheduled 2-hop routing + drain + quiescence, 8-pass radix sort + `50`-inst linear exact-size-2 scan, $P_{\text{take}}$-bounded tree collect) + `2^70`-inst deterministic Sidon filter |
| `sync_res` | `0.0000` | `0.000%` | Assembled distributed quiescence & 2D global-stop barriers (`bar_grp_per_node = 3,168` insts/node/group) + $O(1)$ 2-hop resolution + RCB Alg 4/6 $[x]P = Q$ check |
| **Total $E_{\text{run}}$** | **`564.9880`** | **`100.000%`** | $\log_2(E_{\text{run}}) \le 135.973607$ insts ($\le 126.007823$ units) |

Multiplying by $p_{\text{gate}} \le 0.390008529632944$, adding the strict gate + decode worst case `256` insts, and dividing by $C = 1{,}000$:
$$W_{\text{total}} = \frac{256 + p_{\text{gate}} \cdot E_{\text{run}}}{1{,}000}, \qquad \log_2(W_{\text{total}}) \le \frac{124649399727767119}{1000000000000000} = 124.649399727767119.$$
