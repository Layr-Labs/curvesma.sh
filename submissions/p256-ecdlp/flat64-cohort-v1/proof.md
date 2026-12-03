# `flat64-cohort-v1`: Zero-Heuristic Flat 64-Bit `grid72` Classical ECDLP Upper Bound for NIST P-256

## 1. Executive Summary & Main Theorem

**Target (`tracks/p256-ecdlp/target-profile.json`)**: NIST P-256 (`secp256r1`, SEC 2 v2.0 Section 2.4.2), defined over $\mathbb{F}_p$ with
$$p = 2^{256} - 2^{224} + 2^{192} + 2^{96} - 1, \qquad E/\mathbb{F}_p:\; y^2 = x^3 - 3x + b,$$
prime group order $r = |E(\mathbb{F}_p)| = \texttt{0xffffffff00000000ffffffffffffffffbce6faada7179e84f3b9cac2fc632551}$, cofactor $1$, and fixed generator $P = (G_x, G_y)$. Given only $Q = [x]P$ for uniform $x \in \{0, \dots, r - 1\}$ (including the identity target $Q = \mathcal{O}$ with $x = 0$) and fresh independent algorithm coins, output $x$.

**Accounting Convention (`tracks/classical-group-work-v2.json`)**: Scalar AArch64 instruction equivalents summed across all $N = 2^{72}$ processors, divided by the borrowed track normalization constant $C = 1{,}000$ scalar AArch64 instructions per target-group-operation unit. All preprocessing, mining, table construction, memory zeroing, arithmetic, 2-hop communication, linear probing, cold paths, end-of-group drains, resolution, attack-side verification $[x]P = Q$, rejection sampling, and failure continuations are charged once in full with zero nonuniform advice and zero multi-target amortization.

**Main Theorem (Exact Certified Bound)**: On the standard flat 64-bit `grid72` cluster specified in `machine.md` ($N = 2^{72}$ scalar ARMv8.7-A `+ls64+lse+rng` nodes with 256-byte `DC ZVA`, private flat 64-bit RAM $\le 2^{63.844021}\text{ B} < 2^{64}\text{ B}$ per node, explicit 2-hop blocking row/column peer ports, zero custom memory fabric and zero remote atomics), `flat64-cohort-v1` satisfies:

1. **Algorithmic Success (Zero Heuristics)**: Over uniform $Q = [x]P$ ($x \in \{0, \dots, r-1\}$) and fresh independent coins,
   $$\Pr[\text{output} = x] \;\ge\; p_{\text{gate}} \cdot \mathrm{lo}_{\text{run}} \;\ge\; \frac{39}{100} = 0.39,$$
   with $K_{\text{gate}} = 132713031431827574485941874668619231661$, $p_{\text{gate}} = K_{\text{gate}} / 2^{128} \le 0.390008546821535$, and $\mathrm{lo}_{\text{run}} \ge 0.999978085553240$.
2. **Total Expected Work (Exact Rational Certificate)**:
   $$W_{\text{total}} = \frac{\mathbb{E}[\text{total scalar AArch64 insts}]}{1{,}000}, \qquad \log_2(W_{\text{total}}) \in [124.643640859483520906,\; 124.643640859483520907],$$
   certifying the exact reduced rational claim
   $$\mathrm{time\_log2} \;=\; \frac{124643640859483521}{1000000000000000} \;=\; 124.643640859483521.$$
3. **Strict Finite All-Path Worst Case**: Every execution path (including adversarial `RNDR` exhaustion under $T_{\text{rej}} = 16$ and worst-case linear probing under $\mathrm{PROBE\_CAP} = 128$) terminates with work at most $2^{132.447916}$ target-group-operation equivalents.
4. **Memory, Preprocessing, Advice, and `no-LS64` Sensitivity**:
   - Peak cluster storage: `78,185,280,214,133,355,768,266,333,064,319,566,086,144` bytes ($\le 2^{135.844021}\text{ B}$; per-node $\le 2^{63.844021}\text{ B} < 2^{64}\text{ B}$).
   - Preprocessing (Phase-0 mining + `14.0 EiB` `DC ZVA` zeroing + 6-window table construction): $\le 2^{119.731171}$ units, charged in full inside $W_{\text{total}}$.
   - Nonuniform advice: `0` bytes ($2^0\text{ B}$).
   - Exact `no-LS64` sensitivity (replacing every `ld64b`/`st64b` by 4 `ldp`/`stp` pairs, $+3$ insts each): **`124.847425515658716`** ($+84.31$ insts/inc).

**Zero Heuristics & Disclosures**: Every probability inequality in this proof is elementary and self-contained: **no** tail heuristic $H_T$, **no** Weil/character-sum equidistribution estimates, **no** degree-6 resultant lemma, and **no** Lemma M. This is an analytical classical complexity upper bound, not a practical break of NIST P-256; finite experimental verification in `experiment.py` tests kernel exactness and end-to-end simulation at production 64-bit addresses rather than executing a $2^{124}$-work attack.

---

## 2. Algorithm Architecture & End-to-End Protocol

### 2.1 Identity Check & Randomized Gate (`gate_p256`)

1. **Identity Target ($Q = \mathcal{O}$)**: Before opening the gate, node $(0,0)$ decodes $Q$ and checks whether $Q = \mathcal{O}$; if so, it immediately outputs $x = 0$ in $\le 122$ instructions (exact success $1 \ge 0.39$ on $x = 0$, matching `target-profile.json`).
2. **Randomized Gate (`gate_p256`)**: For $Q \neq \mathcal{O}$, node $(0,0)$ draws a uniform 128-bit integer $U \in \{0, \dots, 2^{128}-1\}$ from two 64-bit `mrs x?, rndr` calls, each with hard retry cap $T_{\text{rej}} = 16$ (worst-case strictly $130$ instructions on both retry-16 exit paths; total gate + decode worst-case $\le 256$ instructions). If $U \ge K_{\text{gate}}$ or `RNDR` fails all 16 retries, the algorithm halts and outputs `0` (charging $256$ instructions). Otherwise ($U < K_{\text{gate}}$, probability $p_{\text{gate}} = K_{\text{gate}}/2^{128}$), it broadcasts an open signal across `grid72` and executes the cold attack below.

### 2.2 Startup Coins: 2-Wise Affine Hash $f(x)$ & Sign-Pairing Coin $\sigma_1$

Immediately upon opening, node $(0,0)$ draws three fresh, independent startup coins (using bounded $T_{\text{rej}} = 16$ modular rejection sampling for $M_{\text{hash}} \in \mathbb{F}_p^*$ and $A_{\text{hash}} \in \mathbb{F}_p$, single-try rejection probability $\le (\epsilon + 1)/2^{256}$ where $\epsilon = 2^{256} - p < 2^{224}$, plus 1 unbiased bit $\sigma_1 \in \{+1, -1\}$):

- **2-wise independent affine hash**: $f(x) := (M_{\text{hash}} \cdot x + A_{\text{hash}}) \bmod p$. As $(M_{\text{hash}}, A_{\text{hash}})$ is uniform on $\mathbb{F}_p^* \times \mathbb{F}_p$, for any distinct $x_1 \neq x_2 \in \mathbb{F}_p$, $(f(x_1), f(x_2))$ is exactly uniform over all $p(p-1)$ ordered pairs of distinct elements of $\mathbb{F}_p$. As shown in Section 3.1, $f(x)$ is folded directly into the one-time table-build setup of `c1` and `comb` at **zero runtime instruction overhead**.
- **Global sign-pairing coin**: $\sigma_1 \in \{+1, -1\}$, folded into the one-time `tau0` and `c1` table builds and into `yprep_p256`'s sign of $\sigma_1 t^2$ (at **zero hot-loop instruction overhead**).

### 2.3 Phase 0: Cold Mining of Disjoint Cohort $X$-Pools & 4-Term Sidon Verification

The $N = 2^{72}$ nodes are partitioned into $N_{\text{coh}} = N / K_{\text{coh}} = 2^{62}$ contiguous row cohorts of $K_{\text{coh}} = 1{,}024$ nodes each, grouped into $N_{\text{pools}} = 2{,}048$ completely disjoint $X$-pools ($2^{51}$ cohorts per pool). Each node owns $P_X = 28$ mined 1-word Montgomery-delta pairs ($M_X = 56$ permanent points $X_1, \dots, X_{56}$). Thus each pool needs $P_{\text{pool}} = P_X \cdot K_{\text{coh}} = 28{,}672$ distinct pairs, and all $N_{\text{pools}} = 2{,}048$ pools require
$$P_{\text{global}} = N_{\text{pools}} \cdot P_{\text{pool}} = 58{,}720{,}256$$
globally distinct endpoint-disjoint pairs $(X_1, X_2)$ satisfying
$$0 \;<\; d^* \;:=\; ((x(X_2) - x(X_1)) \cdot 2^{64}) \bmod p \;<\; 2^{58}.$$

**Phase-0 Protocol**:
1. Each of the $2^{72}$ nodes runs $2^{22}$ independent affine chains (`ychain_batch_p256`) of length $2^{20}$ with fresh random starts $a_c P$ and nonzero steps $s_c P$ ($a_c, s_c \in \mathbb{F}_r^*$, sampled with $T_{\text{rej}} = 16$). Total points generated: $N_{\text{pts}} = 2^{114}$ across $C_0 = 2^{94}$ independent chains ($2^{42}$ points/node).
2. Each generated point $X = a P$ is tagged with $z(X) := (x(X) \cdot 2^{64}) \bmod p$ and routed via 2-hop grid transport on the top 72 bits of $z(X)$ into `PHASE0_BUF` (`P0_RECV_CAP = 2^{46}` records/node = $16\times$ mean $2^{42}$).
3. Each node radix-sorts its received points by $z(X)$ and emits cross-chain pairs $(X_1, X_2)$ sharing the same $2^{58}$-wide interval $\lfloor z(X) / 2^{58} \rfloor$ with $x(X_1) \neq x(X_2)$ and $0 < z(X_2) - z(X_1) < 2^{58}$.
4. The first $P_{\text{global}}$ endpoint-disjoint cross-chain pairs are gathered, assigned sequentially across the $N_{\text{pools}} = 2{,}048$ disjoint pools, and broadcast alongside $(M_{\text{hash}}, A_{\text{hash}}, \sigma_1)$ to all cohorts. Because each cohort in a pool receives the exact same $28{,}672$ pairs (partitioned as $P_X = 28$ pairs per node across its $K_{\text{coh}} = 1{,}024$ nodes), every pair of cohorts in **distinct** pools ($2047/2048$ of all cohort pairs) has completely disjoint $X$-sets.

**Lemma 1 (Zero-Weil Phase-0 Yield, Receive Cap, Chain Reuse, and 4-Term Sidon Bound)**:
Let $B_0 = \lceil p / 2^{58} \rceil$. Partition $[0, p)$ into $B_0$ bins of width $\le 2^{58}$ via $z(X) = (x(X) \cdot 2^{64}) \bmod p$ (a bijection on $\mathbb{F}_p$). Let $n_b = |\{X \in E(\mathbb{F}_p)\setminus\{\mathcal{O}\} : \lfloor z(X)/2^{58}\rfloor = b\}|$. Then $\sum_{b=0}^{B_0-1} n_b = r - 1$ and $0 \le n_b \le 2 \cdot 2^{58}$ deterministically.

1. *Cauchy-Schwarz lower bound*: For two independent uniform points $X, X' \in E(\mathbb{F}_p)$ from distinct Phase-0 chains,
   $$q_{0,\text{lb}} := \Pr[\text{same bin and } x(X) \neq x(X')] = \frac{\sum_b n_b(n_b - 2)}{r^2} \ge \frac{(\sum_b n_b)^2}{B_0 r^2} - \frac{2}{r} \ge \frac{1}{B_0} - \frac{2}{r},$$
   and $q_{0,\text{ub}} \le 2 \cdot 2^{58} / r$. Across $\binom{C_0}{2} L_0^2$ cross-chain pairs, $\mu_{0,\text{lb}} = \binom{C_0}{2} L_0^2 q_{0,\text{lb}} \gg 2 P_{\text{global}}$ ($> 5.36 \times 10^8$ vs $1.17 \times 10^8$).
2. *Chebyshev count concentration*: Decomposing pairs of cross-chain pairs by shared chains (0, 1, or 2 shared chains; 0-shared-chain pairs are independent),
   $$\mathrm{Var}(Z_{\text{mine}}) \le \mu_{0,\text{ub}} + C_0 L_0^2 N_{\text{pts}}^2 q_{0,\text{ub}}^2 + C_0^2 L_0^4 q_{0,\text{ub}}^2, \qquad \delta_{\text{p0,count}} := \frac{\mathrm{Var}(Z_{\text{mine}})}{(\mu_{0,\text{lb}} - 2 P_{\text{global}})^2} \le 6.11 \times 10^{-9}.$$
3. *Chain reuse & receive-cap overflow*: Expected chain-endpoint reuse across all $C_0$ chains is $\le \frac{C_0}{2}(L_0 N_{\text{pts}} q_{0,\text{ub}})^2 \le 10^{-11}$. For any fixed point, the probability its destination node receives $\ge 2^{46}$ other points is bounded by Chebyshev over the $C_0$ independent chains ($\text{mean} \le 2^{42}$, gap $\ge 15 \cdot 2^{42}$), so by Markov the probability that receive-cap drops lose $\ge P_{\text{global}}$ pairs is $\delta_{\text{p0,recv}} \le 4.46 \times 10^{-8}$.
4. *4-term Sidon property*: Among the $M_{\text{glob}} = 2 P_{\text{global}}$ endpoints of the $P_{\text{global}}$ independent pairs (each pair has one independent uniform starting scalar $a_c$ and one independent uniform step/partner scalar, so any non-degenerate 4-term linear relation $\pm X_1 \pm X_2 \pm X_3 \pm X_4 = \mathcal{O}$ across distinct pools involves at least one fresh uniform scalar in $\mathbb{F}_r^*$ independent of the others; intra-pair relations involve at most $24 P_{\text{global}}^2$ tuples),
   $$\delta_{\text{p0,sidon}} \le \frac{8 M_{\text{glob}}^4 + 24 P_{\text{global}}^2}{r} \le 1.32 \times 10^{-44}.$$
5. *Bounded rejection sampling ($T_{\text{rej}} = 16$)*: $\delta_{\text{p0,rej}} = 2 C_0 ((2^{256}-r+1)/2^{256})^{16} < 10^{-100}$.

Combining all five terms gives $\delta_{\text{phase0}} \le 5.08 \times 10^{-8}$ (exact `Fraction` in `ledger.py`).

### 2.4 Startup Zeroing, Table Build, and Main Execution Loop

After Phase 0 completes:
1. **Zero `HH_TABLE` (`zero_zva_256`)**: Every node zeroes its `14.0 EiB` local `HH_TABLE` ($7 \cdot 2^{55}$ 64B buckets) using 64x-unrolled 256-byte `DC ZVA` (`130` insts per `16 KiB`) and initializes `HOP1_PTRS` and `HOP2_PTRS`.
2. **Build 6-Window Flat Tables (`tbld_tau0_p256`, `tbld_c1_p256`, `tbld_comb_p256`)**: Each node builds:
   - $P_X = 28$ `tau0` tables with 6 windows `(43, 43, 42, 43, 43, 42)` ($5 \cdot 2^{43}$ rows $\times 64\text{ B}$ each),
   - $M_X = 56$ `c1` tables with 6 windows `(43, 43, 42, 43, 43, 42)` ($5 \cdot 2^{43}$ rows $\times 64\text{ B}$ each),
   - $M_X = 56$ `comb` tables with 6 windows `(43, 43, 42, 43, 43, 43)` ($11 \cdot 2^{42}$ rows $\times 64\text{ B}$ each; Window 5 has 43 bits to absorb the 1-bit branchless `MontSqr` carry!).
3. **Sequential Group Stopping ($G_{\text{grp}} = 512$ groups)**: In each group $g \in \{0, \dots, 511\}$, each of the $N_{\text{coh}} = 2^{62}$ cohorts executes $N_{\text{seg,grp}} = 3{,}980{,}000$ independent re-seeded segments of length $L_{\text{seg}} = 2^{20}$ $Y$-steps.
   - Each segment $c$ draws fresh random $(b_c, c_c, s_c) \in \mathbb{F}_r \times \mathbb{F}_r^* \times \mathbb{F}_r^*$ (with $T_{\text{rej}} = 16$), archives $(b_c, c_c, s_c)$ in `SEED_ARCHIVE`, and defines the $u$-th cohort point ($u \in \{0, \dots, L_{\text{seg}}-1\}$) by
     $$Y_c(u) = (b_c + u \cdot s_c) P + c_c Q,$$
     computed via `ychain_batch_p256` on the cohort leader (initial points via complete Renes-Costello-Batina Algorithms 4 & 6; step increments $+s_c P$ batched across $B_Y = 2{,}048$ lanes). Because $b_c$ is uniform on $\mathbb{F}_r$ and $s_c$ is independent uniform on $\mathbb{F}_r^*$, for any two distinct steps $u_1 \neq u_2$ within segment $c$, $(Y_c(u_1), Y_c(u_2))$ is strictly **2-wise uniform** over all $r(r-1)$ ordered pairs of distinct points in $E(\mathbb{F}_p)$; and across any two distinct segments $(c_1, c_2)$, $c_{c_1}$ and $c_{c_2}$ are independent uniform on $\mathbb{F}_r^*$, so $\Pr[c_{c_1} \neq \pm c_{c_2}] = (r - 3)/(r - 1)$.
   - The cohort leader runs `yprep_p256` (`640 B` = `10` 64B lines per $Y$-step, passing `sigma_neg = 1` iff $\sigma_1 = -1$) and streams batches of $B_Y = 2{,}048$ prepared $Y$-entries along the $1{,}024$-node cohort via `y_pipe_step_p256`.
   - Every node runs `fwd_pair_p256` across all $B_Y \cdot P_X = 57{,}344$ pairs in a batch (seeded by a fresh random Montgomery blind $r_1 \in \mathbb{F}_p^*$ sampled with $T_{\text{rej}} = 16$), executes **one** `gfp_inv_p256` (`255S + 13M`), and runs `bwd_pair_p256` to recover all $114{,}688$ signed inverses $\sigma_1 (x_Y - x_X)^{-1}$ and emit $229{,}376$ records (`X + Y` and `X - Y`).
   - Records traverse Hop 1 (`block_tx_128_p256` $\to$ `relay1_block_p256`), Hop 2 (`block_tx_128_p256` $\to$ `home_block_p256`), and insert into the `14.0 EiB` local `HH_TABLE`.
   - At the end of group $g$, all nodes flush remaining partial Hop-1 and Hop-2 buffers, resolve all queued candidates in `CAND_BUF` via $O(1)$ 2-hop lookups using the exact stored `(r_src, c_src, u_tot, x_idx, sign)` metadata (bounded by `CAND_CAP = REQ_CAP_NODE = 2^{37}`), verify $[x]P \stackrel{?}{=} Q$ via complete RCB Alg 4/6, and synchronize at a global barrier. If a valid secret $x$ is verified, all nodes halt immediately and output $x$.

---

## 3. Exact Arithmetic, Affine-Hashed LDEC, Sign-Pairing, and Branchless `MontSqr`

### 3.1 Affine-Hashed LDEC Identity with Sign Coin $\sigma_1$

For $X = (x_X, y_X), Y = (x_Y, y_Y) \in E(\mathbb{F}_p)$ with $x_Y \neq x_X$, let $t = x_Y$, $i = (t - x_X)^{-1} \bmod p$, and $w = i^2 \bmod p$. Using $y_Y^2 - y_X^2 = (t - x_X)(t^2 + t x_X + x_X^2 - 3)$ on $y^2 = x^3 - 3x + b$,
$$x(X \pm Y) \;=\; \bigl((y_Y \mp y_X) i\bigr)^2 - t - x_X \;\equiv\; x_X + (3x_X^2 - 3) i + 2 y_X^2 w \mp 2 y_Y y_X w \pmod{p}.$$
Applying the 2-wise affine hash $f(z) = (M_{\text{hash}} z + A_{\text{hash}}) \bmod p$ and substituting the signed inverse $i' = \sigma_1 i$ (so $(i')^2 = w$ identically for both $\sigma_1 \in \{+1, -1\}$!):
$$f\bigl(x(X \pm Y)\bigr) \;\equiv\; \underbrace{\bigl(M_{\text{hash}} x_X + A_{\text{hash}} + \sigma_1 M_{\text{hash}} (3x_X^2 - 3) i'\bigr)}_{T_1(i')} + \underbrace{\bigl(M_{\text{hash}} \cdot 2 y_X^2 w\bigr)}_{T_2(w)} \mp \underbrace{(2 y_Y) \cdot \bigl((M_{\text{hash}} y_X w) \bmod p\bigr)}_{T_3(Y, w)} \pmod{p}.$$

In Montgomery representation ($i'_m = i' \cdot 2^{256} \bmod p$, $w_m = \mathrm{MontSqr}(i'_m) \equiv w \cdot 2^{256} \bmod p$):
- `c1` stores the top 192 bits $\lfloor \mathrm{frac}_{256}(\cdot) / 2^{64} \rfloor$ of the 6-window decomposition of $T_1(i')$ (folding $M_{\text{hash}} x_X + A_{\text{hash}}$ into Window 0).
- `comb` stores both the 256-bit residue $u = (M_{\text{hash}} y_X w) \bmod p$ and the 192-bit `frac256` of $T_2(w)$ in a single 64-byte row read by `ld64b`.
- `yprep_p256` precomputes $\alpha_k = \mathrm{frac}_{256}((2 y_Y \cdot 2^{64k}) \bmod p)$ for $k \in \{0,1,2,3\}$ and the 64B-aligned 5th-limb carry table $\mathrm{carry\_fold}[c] = \lfloor \mathrm{frac}_{256}((c \cdot 2 y_Y \cdot 2^{256}) \bmod p) / 2^{64} \rfloor$ for $c \in \{0, \dots, 5\}$.
- Thus folding $(M_{\text{hash}}, A_{\text{hash}}, \sigma_1)$ into `tau0`, `c1`, `comb`, and `yprep_p256` adds **zero** instructions to `fwd_pair_p256` and `bwd_pair_p256`.

### 3.2 Branchless `MontSqr` Carry Absorption into 43-Bit `comb` Window 5

For any $i'_m < 2^{256}$, the unreduced 27-instruction `extr` Montgomery reduction of $(i'_m)^2$ satisfies
$$w_{\text{raw}} = \frac{(i'_m)^2 + m \cdot p}{2^{256}} < \frac{2^{512} + 2^{256} p}{2^{256}} = 2^{256} + p < 2 \cdot 2^{256}.$$
Therefore $w_{\text{raw}} = w_{\text{lo}} + c \cdot 2^{256}$ with $w_{\text{lo}} < 2^{256}$ and $c \in \{0, 1\}$ deterministically. Rather than branching (`b.cc` + 6-instruction `sub P`), `bwd_pair_p256` captures $c$ in `x30` via a single `adc x30, xzr, xzr` and immediately processes `comb` Window 5 first via `extr x15, x30, x27, #22`, forming the 43-bit index $(c \ll 42) \mid (w_{\text{lo}} \gg 214) \in [0, 2^{43})$. Because `tbld_comb_p256` populates Window 5 for all $2^{43}$ indices (where $v \ge 2^{42}$ contributes $(v - 2^{42}) 2^{214} + 2^{256} \equiv w_{\text{raw}}$), **both `MontSqr` steps in `bwd_pair_p256` are 100% branchless** and save 10 instructions per pair deterministically.

### 3.3 Exact 192-Bit LDEC Error Envelope ($[-22, +8]$) & 18-Bit Guard Band

Let $\widehat{L}(X \pm Y) = \widehat{c}_1 + \widehat{c}_2 \mp \widehat{\mathrm{TP}} \pmod{2^{192}}$ denote the 192-bit quantity computed by `bwd_pair_p256`, and $L_{\text{exact}}(Z) = \lfloor \mathrm{frac}_{256}(f(x(Z))) / 2^{64} \rfloor \in [0, 2^{192})$.

- Each of the 6 `c1` windows stores $\lfloor \mathrm{frac}_{256}(v_k)/2^{64} \rfloor$, incurring $< 1$ ULP of $2^{-192}$ from 64-bit truncation plus $< 2^{-64}$ ULP from the `frac256` floor; summing all 6 windows undershoots the exact 192-bit `frac256` of $T_1(i')$ by $< 6 + 6 \cdot 2^{-64} < 7$ ULPs, so integer error lies in $[-6, 0]$. Identically, `c2` (`comb` 6 windows) has integer error in $[-6, 0]$. Adding `c1 + c2` gives integer error in $[-13, 0]$ (accounting for the $< 1$ ULP boundary floor of $T_1 + T_2 \bmod p$).
- In `TP(2 y_Y; u)`: `carry_fold[c]` truncates $< 1$ ULP; each of the 4 limbs $u_k$ drops $< 1$ ULP from `mul(u_k, alpha_{k,0})` truncation plus $< 1$ ULP from $\alpha_k$'s 256-bit `frac256` floor, for total `TP` undershoot $< 1 + 4 \cdot 2 = 9$ ULPs, so integer error lies in $[-8, 0]$.
- Combining both signs:
  - For $X + Y$ ($\widehat{c}_1 + \widehat{c}_2 - \widehat{\mathrm{TP}}$): error $\in [-13, 0] - [-8, 0] = [-13, +8]$.
  - For $X - Y$ ($\widehat{c}_1 + \widehat{c}_2 + \widehat{\mathrm{TP}}$): error $\in [-13, 0] + [-8, 0] = [-21, 0] \subset [-22, 0]$.
  - Union over both signs: $\widehat{L}(Z) - L_{\text{exact}}(Z) \in [-22, +8]$ deterministically.
- Define the **174-bit exact key** $\mathrm{key}_{174}(Z) := \lfloor L_{\text{exact}}(Z) / 2^{18} \rfloor$ (bits `[255:82]` of $\mathrm{frac}_{256}(f(x(Z)))$) and the **good-point set**
  $$E_{\text{good}}(f) \;:=\; \bigl\{ Z \in E(\mathbb{F}_p)\setminus\{\mathcal{O}\} :\; (L_{\text{exact}}(Z) \bmod 2^{18}) \notin \{0, \dots, 21\} \cup \{2^{18}-8, \dots, 2^{18}-1\} \bigr\}.$$
  There are exactly $30$ forbidden residues mod $2^{18}$. For every $Z \in E_{\text{good}}(f)$ and either sign $\pm$, adding an error in $[-22, +8]$ cannot borrow from or carry into bit 18, so $\lfloor \widehat{L}(Z) / 2^{18} \rfloor = \mathrm{key}_{174}(Z)$ **identically**. Moreover, because $f$ is a bijection on $\mathbb{F}_p$ and each $x \in \mathbb{F}_p$ has at most 2 curve points,
  $$|E_{\text{bad}}(f)| \;\le\; 2 \cdot 30 \cdot 2^{174} \cdot \lceil p / 2^{192} \rceil + 1, \qquad |E_{\text{good}}(f)| \;\ge\; E_{\text{good,lb}} := r - |E_{\text{bad}}|, \qquad \eta_{\text{guard}} := \frac{|E_{\text{bad}}|}{r} \le 0.000228882$$
  holds **deterministically for every $(M_{\text{hash}}, A_{\text{hash}})$**.

### 3.4 Exact Zero-Heuristic Branch Probabilities (Theorem 1 & Deterministic Counting)

Every conditional branch in `fwd_pair_p256` and `bwd_pair_p256` is bounded without any heuristic:

**Theorem 1 (Exact Montgomery Sign-Pairing)**: For any $a, b \in \{1, \dots, p-1\}$, let $S(a, b) := (ab + m(a, b) p) / 2^{256}$ where $m(a, b) = (ab (-p^{-1})) \bmod 2^{256}$. Because $ab + (p-a)b = pb$, we have $m(a, b) + m(p-a, b) \in \{0, 2^{256}\}$, and hence
$$S(a, b) + S(p - a, b) = \frac{(b + m(a,b) + m(p-a,b)) p}{2^{256}} \le \left(1 + \frac{p-1}{2^{256}}\right) p < 2 p < 2 \cdot 2^{256}.$$
Therefore at most one of $S(a, b)$ and $S(p - a, b)$ can be $\ge 2^{256}$.

Applying Theorem 1 and exact root counting to every conditional `sub P` in `fwd_pair_p256` and `bwd_pair_p256`:

1. **`fwd_pair` `efold` (`6` insts)**: Overflow $\mathrm{sum}_{\text{lo}} + c \cdot \epsilon \ge 2^{256}$ ($c \le 6$) requires $q_j = \sigma_1(t - x_1)(t - x_2) \bmod p \in [2^{256} - 6\epsilon, 2^{256})$. For each of the $6\epsilon$ values, the quadratic $(t - x_1)(t - x_2) = v$ has at most 2 roots $t \in \mathbb{F}_p$ (at most 4 curve points $Y$), so $\Pr[\text{efold}] \le 24\epsilon / r < 2^{-27}$.
2. **`fwd_pair` $P_j$ (`6` insts) and `bwd_pair` $B_{\text{next}}$ (`6` insts)**: Under the fresh uniform batch blind $r_1 \leftrightarrow p - r_1$, $P_{j-1}$ and $B_{\text{cur}}$ flip $a \leftrightarrow p - a$ while $q_j$ is fixed. By Theorem 1, each fires with probability $\le 1/2$.
3. **`bwd_pair` $I_{12} = \mathrm{MontMul}(B_{\text{cur}}, P_{j-1})$ (`6` insts)**: Under the fresh startup coin $\sigma_1 \leftrightarrow -\sigma_1$, $P_{j-1}' = r_1 \sigma_1^{j-1} \prod_{k<j} q_k$ and $B_{\text{cur}}' = r_1^{-1} \sigma_1^{-j} (\prod_{k\le j} q_k)^{-1}$. For both odd and even $j$, **exactly one** of $(B_{\text{cur}}', P_{j-1}')$ negates mod $p$ while the other is unchanged. By Theorem 1, $\Pr_{\sigma_1}[I_{12} \ge 2^{256}] \le 1/2$.
4. **`bwd_pair` $t - x_2$ (`6` insts)**: Charged at **100% deterministic worst case** ($p = 1$).
5. **`bwd_pair` $i_1' = \mathrm{MontMul}(I_{12}', t - x_2)$ (`6` insts)**: Under $\sigma_1 \leftrightarrow -\sigma_1$, $I_{12}' \leftrightarrow -I_{12}' \pmod p$ while $t - x_2$ is fixed. Outside the event $\{I_{12}'(\pm 1) \ge p \text{ or } (t - x_2) \ge p\}$ (which has exact probability $\le (4\epsilon + 4\epsilon + 2\epsilon)/r = 10\epsilon/r$), Theorem 1 gives $\Pr_{\sigma_1}[i_1' \ge 2^{256}] \le \frac{1}{2} + \frac{10\epsilon}{r}$.
6. **`bwd_pair` $i_2' = i_1' + t_{\text{red}}(I_{12}')$ (`fold1` = 9 insts, `fold2` WC = $2 \times 8 = 16$ insts)**:
   - Let $t_{\text{red}}(u) = (u d^* + m_1(u) p) / 2^{64}$ with $m_1(u) = (u d^*) \bmod 2^{64}$ (since $-p^{-1} \equiv 1 \pmod{2^{64}}$) and $0 < d^* < 2^{58}$.
   - Outside $\{I_{12}'(\pm 1) \ge p \text{ or } i_1'(\pm 1) \ge p\}$ (exact probability $\le (8\epsilon + 4\epsilon)/r = 12\epsilon/r$), we have $u_+ + u_- = p$ and $i_1'(+) + i_1'(-) = p$. Whenever $m_1(u_+) < 2^{64} - d^*$, $m_1(u_+) + m_1(u_-) = 2^{64} - d^*$, giving $t_{\text{red}}(u_+) + t_{\text{red}}(u_-) = p$ and $S(+) + S(-) = 2p < 2 \cdot 2^{256}$, so at most one sign has `x15 >= 1`.
   - Writing $g = \gcd(d^*, 2^{64})$, there are exactly $d^*/g$ multiples of $g$ in $[2^{64}-d^*, 2^{64})$, each giving $g$ residues $u_+ \bmod 2^{64}$, hence at most $d^* \lceil p / 2^{64} \rceil$ values of $u_+ \in [0, p)$ and at most $4 d^* \lceil p / 2^{64} \rceil$ curve points $Y$. Thus
     $$\Pr[\text{fold1}] \;\le\; \frac{1}{2} + \frac{4 \cdot 2^{58}}{2^{64}} + \frac{12\epsilon}{r} \;=\; \frac{9}{16} + \frac{12\epsilon}{r}.$$
   - For `fold2` (`x15 == 2` or $\mathrm{sum}_{\text{lo}} + \epsilon \ge 2^{256}$): since $t_{\text{red}} < p + 2^{250}$, `x15 == 2` requires $i_1' \ge 2^{256} - 2^{250}$ ($\le 2 \cdot 2^{250}/r$ of $Y$'s), and $\mathrm{sum}_{\text{lo}} + \epsilon \ge 2^{256}$ requires $i_2' \bmod p \in [\epsilon, 2\epsilon)$ ($\le 2\epsilon/r$ of $Y$'s), so
     $$\Pr[\text{fold2}] \;\le\; \frac{2 \cdot 2^{250}}{r} + \frac{2\epsilon}{r} \;\approx\; \frac{1}{32}.$$
7. **`bwd_pair` `MontSqr(i_1')` & `MontSqr(i_2')`**: **100% branchless** (Section 3.2).

---

## 4. Exact $|E_{\text{good}}| - 8$ Conditional Law & Cross-Pool Chen-Stein Survival Bound

Fix any cross-pool unordered pair $e = (\ell_1, \ell_2)$ of emitted leaves $\ell_1 = X_1 + s_1 Y_{c_1}(u_1)$ and $\ell_2 = X_2 + s_2 Y_{c_2}(u_2)$ from segments $(c_1, c_2)$ in **distinct** $X$-pools ($p_1 \neq p_2$). Let $I_e = 1$ be the event that:
1. $Y_{c_1}(u_1) \notin \{\mathcal{O}, \pm X_1\}$ and $Y_{c_2}(u_2) \notin \{\mathcal{O}, \pm X_2\}$ (so $\ell_1, \ell_2 \neq \mathcal{O}$ and LDEC denominators $x_Y - x_X \neq 0$),
2. $c_{c_1} \neq \pm c_{c_2}$ (so the $Q$-coefficients do not cancel in the collision relation),
3. $\ell_1, \ell_2 \in E_{\text{good}}(f)$ and $x(\ell_1) = x(\ell_2)$ (i.e., $\ell_1 = \pm \ell_2$).

**Lemma 2 (Exact $|E_{\text{good}}| - 8$ Conditional Collision Law)**:
Conditioned on $f = (M_{\text{hash}}, A_{\text{hash}})$ and on $I_e = 1$, the collision point $Z^* := \ell_1 \in E_{\text{good}}(f)$ satisfies
$$\Pr[Z^* = z \mid I_e = 1, f] \;\le\; \frac{1}{|E_{\text{good}}(f)| - 8} \;\le\; \frac{1}{E_{\text{good,lb}} - 8} \qquad \forall z \in E_{\text{good}}(f),$$
and the unconditional collision probability satisfies
$$p_{\text{pair,lb}} := \frac{2 (E_{\text{good,lb}} - 8)}{r^2} \cdot \frac{r - 3}{r - 1} \;\le\; \Pr[I_e = 1 \mid f] \;\le\; \frac{2}{r} =: p_{\text{pair,ub}}.$$

*Proof*: Because $c_1, c_2$ are distinct independent segments, $(Y_1, Y_2)$ is uniform on $E(\mathbb{F}_p)^2$ independent of $(c_{c_1}, c_{c_2})$ (conditioning on $c_{c_1} \neq \pm c_{c_2}$ preserves uniformity of $Y_1 = b_{c_1} P + c_{c_1} Q$ and $Y_2 = b_{c_2} P + c_{c_2} Q$ via the independent uniform $b_{c_1}, b_{c_2} \in \mathbb{F}_r$!). For each $z \in E_{\text{good}}(f)$ and sign $\tau \in \{+1, -1\}$, the equation $\ell_1 = z, \ell_2 = \tau z$ uniquely determines $Y_1 = s_1(z - X_1)$ and $Y_2 = s_2(\tau z - X_2)$. Excluding $Y_1 \in \{\mathcal{O}, \pm X_1\}$ forbids $z \in \{X_1, 2X_1, \mathcal{O}\}$; excluding $Y_2 \in \{\mathcal{O}, \pm X_2\}$ forbids $\tau z \in \{X_2, 2X_2, \mathcal{O}\}$. Across both signs $\tau = \pm 1$, at most $8$ nonzero points $z \in E_{\text{good}}(f)$ (specifically a subset of $\{X_1, 2X_1, \pm X_2, \pm 2X_2\}$, at most 6 points; we bound conservatively by 8) are excluded from the numerator, while every surviving $(z, \tau)$ has identical probability $1/r^2$. Hence the conditional probability of any $z \in E_{\text{good}}(f)$ is at most $1/(|E_{\text{good}}(f)| - 8)$, and the total probability is at least $2(|E_{\text{good}}(f)| - 8)(r-3)/(r^2(r-1))$. $\square$

**Lemma 3 (Cross-Pool Chen-Stein Survival Upper Bound, Zero Swap Duplicates)**:
Let $\Gamma(g) = \binom{N_{\text{pools}}}{2} (\text{cohorts/pool})^2 (g \cdot N_{\text{seg,grp}} \cdot L_{\text{seg}} \cdot M_{\text{coh}})^2$ be the number of cross-pool leaf pairs emitted through group $g \in \{1, \dots, G_{\text{grp}}\}$, and $W_g = \sum_{e \in \mathcal{E}_g} I_e$. On the 4-term Sidon event $E_{\text{sidon}}$, for any two distinct cross-pool pairs $e = (\ell_1, \ell_2)$ and $e' = (\ell_1', \ell_2')$ sharing both segments $(c_1, c_2)$:
- If $e'$ uses the **same** step pair $(u_1, u_2)$ as $e$, simultaneous collision $I_e = I_{e'} = 1$ implies $\pm X_1 \pm X_2 \pm X_1' \pm X_2' = \mathcal{O}$ with $X_1, X_1' \in \text{Pool}(p_1)$ and $X_2, X_2' \in \text{Pool}(p_2)$ ($p_1 \neq p_2$). Because the pools are disjoint, there are **no** swap duplicates ($X_1' = X_2, X_2' = X_1$ is impossible!), so $E_{\text{sidon}}$ forces $\Pr[I_e = I_{e'} = 1] = 0$ identically!
- If $e'$ differs in at least one step ($u_1' \neq u_1$ or $u_2' \neq u_2$), 2-wise uniformity of segments gives $\Pr[I_e = I_{e'} = 1] \le (2/r)^2 \cdot (r/(r-1))^2$.
- If $e'$ shares exactly 1 segment with $e$, the unshared segment is independent, giving $\Pr[I_e = I_{e'} = 1] \le (2/r)^2$.

By the Chen-Stein Poisson approximation theorem (Arratia-Goldstein-Gordon, Theorem 1), for every $g = 1, \dots, G_{\text{grp}}$,
$$\Pr[W_g = 0 \mid E_{\text{sidon}}, f] \;\le\; \exp\bigl(-\Gamma(g) p_{\text{pair,lb}}\bigr) + b_1(g) + b_{2,\text{1seg}}(g) + b_{2,\text{2seg}}(g) =: p_s[g],$$
with $b_1(g) = b_{2,\text{1seg}}(g) = 4 \Gamma(g) S_g L_{\text{seg,leaves}} p_{\text{pair,ub}}^2$ and $b_{2,\text{2seg}}(g) = 2 \Gamma(g) L_{\text{seg,leaves}}^2 p_{\text{pair,ub}}^2 (r/(r-1))^2$. At $g = G_{\text{grp}} = 512$, $\mu_{G,\text{lb}} \ge 11.022266$, $b_1 + b_2 < 10^{-24}$, and $p_{\text{no-coll}} = p_s[512] \le 1.6334 \times 10^{-5}$.

---

## 5. Theorem 0: Selection-Bias-Free Capacity, 14 EiB Linear Probing, & Actual Stopping

### 5.1 Fixed-Pair Weighted Union Bound (Zero Winner-Selection Bias)

Let $D \in \{0, 1\}$ indicate whether the opened run detects and verifies the true secret $x$. For every cross-pool pair $e \in \mathcal{E}_{G_{\text{grp}}}$, let $F_e \in \{0, 1\}$ indicate that $e$'s collision is lost to **any** finite capacity cap:
1. Either leaf of $e$ is dropped by `home_block_p256`'s linear-probing cap $\mathrm{PROBE\_CAP} = 128$ (event $F_e^{\text{probe}}$),
2. `CAND_BUF` at $e$'s home node reaches $\mathrm{CAND\_CAP} = 2^{37}$ before recording $e$ (event $F_e^{\text{cand}}$), or
3. `REQ_BUF` at either of $e$'s two source nodes reaches $\mathrm{REQ\_CAP\_NODE} = 2^{37}$ before resolving $e$ (event $F_e^{\text{req}}$).

If $W_{G_{\text{grp}}} \ge 1$, Phase 0 succeeded, no $T_{\text{rej}} = 16$ draw exhausted, and $\sum_{e} I_e F_e = 0$, then **every** cross-pool collision $e$ with $I_e = 1$ survives all caps, is detected at its home node, is resolved in $O(1)$ hops, and passes $[x]P = Q$, forcing $D = 1$. Hence we have the **deterministic** inclusion
$$\{D = 0\} \;\subseteq\; \{W_{G_{\text{grp}}} = 0\} \;\cup\; E_{\text{fail,det}}, \qquad E_{\text{fail,det}} := E_{\text{phase0}} \cup E_{\text{rej}} \cup \Bigl\{\sum_{e \in \mathcal{E}_{G_{\text{grp}}}} I_e F_e \ge 1\Bigr\}.$$
By Markov's inequality and linearity of expectation over **all** pairs $e$ (never conditioning on an arbitrary winning pair!),
$$\Pr\Bigl[\sum_e I_e F_e \ge 1\Bigr] \;\le\; \sum_e \mathbb{E}[I_e F_e] \;\le\; \Gamma(G_{\text{grp}}) p_{\text{pair,ub}} \cdot \max_e \Pr[F_e = 1 \mid I_e = 1] \;=\; \mu_{\text{ub}} \cdot \delta_{\text{cap,fixed}}.$$

### 5.2 Exact Fixed-$b$ 2-Wise Affine Hash Bound for 14 EiB Linear Probing ($\mathrm{PROBE\_CAP} = 128$)

Each node stores `HH_BKTS` $= 7 \cdot 2^{55}$ 64-byte 2-slot buckets (`14.0 EiB`), giving $N_{\text{bkts}} = 7 \cdot 2^{127}$ buckets across `grid72`. A record at home node `(d0, d1)` maps its untouched 64-bit word `w0 = L1` to bucket $b = \lfloor \text{L1} \cdot 7 \cdot 2^{55} / 2^{64} \rfloor \in [0, 7 \cdot 2^{55})$ via `umulh`. Any contiguous cyclic interval $I_{L, b}$ of $L$ buckets covers at most $\lceil 512 L / 7 \rceil$ values of `L1`, hence at most
$$|S_{L, b}| \;\le\; 2^{28} \cdot \lceil 512 L / 7 \rceil \cdot \lceil p / 2^{164} \rceil$$
elements of $\mathbb{F}_p$.

**Lemma 4 (2-Wise Affine Hash Bucket-Mass Concentration)**:
For any fixed bucket interval $S = S_{L, b} \subset \mathbb{F}_p$, let $N_f(S) = \sum_{x \in \mathbb{F}_p} m(x) \mathbf{1}_{f(x) \in S}$ be the number of curve points mapping to $S$ under $f(x) = (M_{\text{hash}} x + A_{\text{hash}}) \bmod p$, where $m(x) \in \{0, 1, 2\}$ and $\sum_x m(x) = r - 1$. By 2-wise independence (exact negative correlation $(|S|-1)/(p-1) \le |S|/p$ for $x \neq x'$):
$$\mathbb{E}_f[N_f(S)] = \frac{(r - 1)|S|}{p} =: \mu_S, \qquad \mathrm{Var}_f(N_f(S)) \le \sum_x m(x)^2 \frac{|S|}{p} \le 2 \mu_S.$$
Therefore, for $\varepsilon_{\text{hash}} = 2^{-20}$, Chebyshev gives
$$\Pr_f\bigl[\mathrm{Heavy}_f(L, b)\bigr] := \Pr_f\bigl[N_f(S_{L,b}) > (1 + \varepsilon_{\text{hash}}) \mu_S\bigr] \;\le\; \frac{2}{\varepsilon_{\text{hash}}^2 \mu_S} \;\le\; \frac{2^{-85}}{L}.$$
On the complement of $\mathrm{Heavy}_f(L, b)$, every independent leaf lands in $I_{L, b}$ with probability $N_f(S_{L, b})/r \le (1 + \varepsilon_{\text{hash}}) |S_{L, b}| / p =: q_L^{\text{eff}}$ (**eliminating the factor-of-2 worst-case curve-point bound completely with zero Weil sums!**).

**Lemma 5 (Deterministic Linear-Probing Run Lemma & Fixed-$b$ Reduction)**:
If inserting a key at bucket $b^*$ probes $\ge m$ full 2-slot buckets ($b^*, \dots, b^* + m - 1$), walking backward from $b^*$ to the first non-full bucket $a - 1$ yields an integer $L \in [m, \mathrm{HH\_BKTS}]$ such that **all** $2L$ keys occupying the unique contiguous interval $I_{L, m}(b^*) = [b^* + m - L, b^* + m - 1]$ (modulo `HH_BKTS`) hashed into $I_{L, m}(b^*)$.

Applying Lemma 5 with $m = \mathrm{PROBE\_CAP} = 128$ to a fixed pair $e = (\ell_1, \ell_2)$ on segments $(c_1, c_2)$:
1. Cover $[128, 7 \cdot 2^{55}]$ by $248$ scales $[L_{\text{cur}}, L_{\text{hi}}]$ (step $+4$ on $[128, 512)$, ratio $5/4$ up to $7 \cdot 2^{55}$). If any $L \in [L_{\text{cur}}, L_{\text{hi}}]$ has $\ge 2L$ keys in $I_{L, 128}(b^*)$, then the single fixed-width interval $I_{L_{\text{hi}}, 128}(b^*)$ received $\ge 2 L_{\text{cur}} - 2$ keys other than $e$'s two leaves.
2. Exclude $(c_1, c_2)$'s extra leaves: for $L_{\text{hi}} \le 2^{40}$, bound the event that $(c_1, c_2)$ sends any 3rd leaf into $I_{L_{\text{hi}}, 128}(b^*)$ directly by 2-wise independence of $f$ for same-$Y$ siblings ($\le 2(M_{\text{coh}}-1)(|S_{L_{\text{hi}}}|/(p-1) + 2/(E_{\text{good,lb}}-8))$) plus 2-wise uniformity of other steps; for $L_{\text{hi}} > 2^{40}$, subtract $(c_1, c_2)$'s deterministic maximum $2 L_{\text{seg,leaves}}$ from $k_{\text{need}}$.
3. Define the random bad-bucket set of all other segments $W_{-e}$ (100% independent of $(c_1, c_2)$ and $Z^*$!):
   $$\mathrm{Bad}_{\text{run}}(f, W_{-e}, L_{\text{hi}}) := \bigl\{ b \in [0, N_{\text{bkts}}) :\; N_{-e}(I_{L_{\text{hi}}, 128}(b)) \ge k_{\text{need}} \bigr\}.$$
   Conditioned on $(f, W_{-e})$ and $I_e = 1$, Lemma 2 gives $\Pr_{Z^*}[b^* \in \mathrm{Bad}_{\text{run}} \mid I_e = 1, f, W_{-e}] \le |\mathrm{Bad}_{\text{run}}| \cdot (2 |S_{1}| / (E_{\text{good,lb}} - 8))$. Taking expectation over $(f, W_{-e})$ by linearity of expectation:
   $$\Pr[b^* \in \mathrm{Bad}_{\text{run}} \mid I_e = 1] \;\le\; \underbrace{\frac{N_{\text{bkts}} \cdot 2 |S_1|}{E_{\text{good,lb}} - 8}}_{\approx 2.024} \cdot \max_b \Pr_{f, W_{-e}}\bigl[N_{-e}(I_{L_{\text{hi}}, 128}(b)) \ge k_{\text{need}}\bigr].$$
4. For a **fixed** $b$, split on $\mathrm{Heavy}_f(L_{\text{hi}}, b)$ (Lemma 4), and on its complement take the minimum of two elementary bounds:
   - **Two-Step Bernoulli Chernoff** (small/medium $L_{\text{hi}}$): Split each segment $c \in W_{-e}$ into $\mathbf{1}_{X_c = 1} + X_c \mathbf{1}_{X_c \ge 2}$. Using 2-wise independence of $f$, $\sum_c \mathbb{E}_{f,c}[\binom{X_c}{2}] \le C_{\text{seg}} \binom{L_{\text{seg,leaves}}}{2}(\frac{2}{r-1} \frac{|S|}{p} + (\frac{|S|}{p})^2)$. For the independent Bernoulli sum $\sum_c \mathbf{1}_{X_c=1}$ (mean $\le \mu_{\text{hi}} = S_{\max} q_{L_{\text{hi}}}^{\text{eff}}$), exact multiplicative Chernoff gives $\le [\rho e^{1-\rho}]^{k_{\text{need}}}$ with $\rho = \mu_{\text{hi}} / k_{\text{need}} < 0.60$.
   - **Elementary Chebyshev** (large $L_{\text{hi}}$): Conditioned on $f \notin \mathrm{Heavy}_f$, independence of segments in $W_{-e}$ gives $\mathrm{Var}_{W_{-e}}(N_{-e} \mid f) \le \sum_c \mathbb{E}_c[X_c^2 \mid f]$, and averaging over $f$ yields $\le (\mu_{\text{hi}} + 2 \sum_c \mathbb{E}_{f,c}[\binom{X_c}{2}]) / (k_{\text{need}} - \mu_{\text{hi}})^2$.

Summing across all $248$ scales in exact `Fraction` arithmetic (`ledger.py`) yields:
$$\delta_{\text{probe,fixed}} \le 8.4551 \times 10^{-9}.$$
Combined with one-line Markov bounds on `CAND_CAP = 2^{37}` ($\delta_{\text{cand,fixed}} \le 1.6440 \times 10^{-7}$) and `REQ_CAP_NODE = 2^{37}` ($\delta_{\text{req,fixed}} \le 3.2872 \times 10^{-7}$), Theorem 0 yields:
$$\delta_{\text{cap,tot}} = \mu_{\text{ub}} (\delta_{\text{probe,fixed}} + \delta_{\text{cand,fixed}} + \delta_{\text{req,fixed}}) \le 5.5298 \times 10^{-6},$$
$$\delta_{\text{fail,det}} = \delta_{\text{phase0}} + \delta_{\text{cap,tot}} + \delta_{\text{rej,main}} \le 5.5805 \times 10^{-6}, \qquad \mathrm{lo}_{\text{run}} = 1 - p_{\text{no-coll}} - \delta_{\text{fail,det}} \ge 0.999978085553240.$$

### 5.3 Actual-Stopping Continuation Work Tail ($A_g^{\text{run}} \le \mathbf{1}_{W_g = 0} + \mathbf{1}_{E_{\text{fail,det}}}$)

Let $A_g^{\text{run}} \in \{0, 1\}$ indicate that the opened algorithm actually executes group $g \in \{0, \dots, 511\}$ (i.e., has not halted and verified $x$ by the end of group $g - 1$). Because any run with $W_g \ge 1$ and $\neg E_{\text{fail,det}}$ detects and verifies $x$ by the end of group $g$, we have the **deterministic** inequality
$$A_g^{\text{run}} \;\le\; \mathbf{1}_{W_g = 0} + \mathbf{1}_{E_{\text{fail,det}}}.$$
Therefore the expected work of an opened run is rigorously upper-bounded by the Chen-Stein survival-weighted expected work plus the full all-path worst-case continuation tail $\delta_{\text{fail,det}} \cdot W_{\text{opened,wc}}$ (`row cap_tail = 0.2738` insts/inc, `0.049%` of $E_{\text{run}}$), where $W_{\text{opened,wc}} \le 2^{132.447916}$ target-group-operation units bounds **every** finite execution path deterministically.

---

## 6. Complete Exact Cost Ledger (All Work Included Once)

Every instruction count below is parsed directly from the cross-assembled translation units (`field_fwd_p256.s`, `bwd_emit_p256.s`, `route_home_p256.s`) by `ledger.py` using pure Python `fractions.Fraction` arithmetic (zero floating point) and cross-checked against dynamic step counts in `a64_sim.py` / `experiment.py`.

### 6.1 Measured Kernel Instruction Counts

| Kernel / Component | Static Hot / Path Count | Static WC / Cold Count | Verification in `a64_sim.py` (`experiment.py`) |
| --- | --- | --- | --- |
| `gfp_mul_p256` / `gfp_sqr_p256` | `104` / `82` | `110` / `88` | Exact max `110` / `88` steps |
| `gfp_inv_p256` (`255S + 13M`) | — | `26,316` | Measured `24,496` steps ($\le 26{,}316$) |
| `ychain_batch_p256` (per lane) | — | `700` | Verified exact on 4-lane P-256 chain |
| `yprep_p256` ($\sigma_1 = \pm 1$) | — | `4,739` | Verified bit-exact for both $\sigma_1 = \pm 1$ |
| `y_pipe_step_p256` (`10` lines) | — | `52` | Verified 3-node pipeline (`111` / `90` for 2 entries) |
| `fwd_pair_p256` (1 pair = 2 inc) | `155` (+ `28` pro/epi) | `167` (+ `28`) | Exact `183` / `189` steps (1 pair) |
| `bwd_pair_p256` (1 pair = 2 inc) | `843` (+ `29` pro/epi) | `892` (+ `29`) | Exact `878` / `881` steps (1 pair, both $\sigma_1 = \pm 1$) |
| `block_tx_128_p256` (128 recs) | `207` (16x unrolled) | `207` | Measured `204` steps ($\le 207$) |
| `relay1_block_p256` (128 recs) | `992` (8x unrolled) | `992` (+ `17` flush wrap) | Exact `992` steps |
| `home_block_p256` (128 recs) | `872` (8x unrolled, `umulh`) | `8` enter / `4` full / `15` step / `17` verify | Exact `872` hot, `895` on true collision |
| `zero_zva_256` (`16 KiB` = 64x 256B) | `130` | `130` | Exact `132` steps (incl. `cbz` + `ret`) |
| `gate_p256` (`T_REJ = 16`) | `10` (no retry) | `130` (exact WC) | Exact `10` (normal), exact `130` (both retry-16 paths) |

### 6.2 Expected Cold-Probe Cost (`row home_cold`)

At group $g \in \{0, \dots, 511\}$, cumulative leaves across `grid72` are $S_{g,\text{end}} = \frac{g+1}{512} S_{\max}$ (slot occupancy fraction $u_g \le 0.4745$ at full run, $\approx 0.13$ at expected stopping time).
- **Slot-0 occupancy**: Deterministically at most $S_{g,\text{end}}$ buckets across the cluster have Slot 0 occupied; excluding $\mathrm{Heavy}_f(1, b)$ (prob $\le 2^{-84}$) and own-segment hits ($\le 2^{-90}$), $\Pr[\text{Slot 0 occupied}] \le \min(1, 2 u_{1,g} + p_{\text{own,s0}})$.
- **Extra buckets probed $E[P_{\text{extra}}(g)]$**: By Lemma 5, $P_{\text{extra}} \ge m \implies \exists L \in [m, \mathrm{HH\_BKTS}]$ with $N(I_{L, m}(b)) \ge 2L$. For $L \in [1, 14]$, we take the exact minimum of Markov on $\binom{X}{2L}$ ($(2L u_{L,g})^{2L}/(2L)!$) and multiplicative Chernoff ($(u_{L,g} e^{1 - u_{L,g}})^{2L}$); for $L \in [15, 128]$, we sum the exact closed-form geometric tail of $L \cdot (a_g^2)^L$; for $L > 128$, we add $128 \cdot \delta_{\text{probe,fixed}}$ plus all heavy-bucket, own-segment, and multi-leaf same-segment error terms.
- Weighted by $p_s[g]$, total expected home cold-probe + 64-bit `L1` verify cost is **`4.2820` insts/inc**.

### 6.3 Full Opened-Run & Total Work Breakdown (`ledger.py`)

With $E_{\text{inc,open}} = \frac{S_{\max}}{2} \cdot \frac{1}{G_{\text{grp}}} \sum_{g=0}^{G_{\text{grp}}-1} p_s[g]$ ($E_{\text{factor}} \le 0.267913275$):

| Ledger Row | Exact Expected Insts / Inc (Ceil) | Share of $E_{\text{run}}$ | Scope Included |
| --- | ---: | ---: | --- |
| `leaf_hot` | `514.0522` | `91.349%` | `fwd_pair` (`79.000`) + `bwd_pair` (`432.281`) + `gfp_inv` + `y_pipe` + leader `ychain`/`yprep`/re-seed + call glue (`2.771`) |
| `xport_hot` | `36.1719` | `6.428%` | Hop-1 flush + `block_tx_128` + `relay1_block` + Hop-2 flush + `block_tx_128` + `home_block` hot (`2` recs/inc) |
| `home_cold` | `4.2820` | `0.761%` | Slot-1 cold inserts (`8` insts), multi-bucket linear probing (`15` insts/bkt), 64-bit `L1` match verifies (`17` insts) |
| `zero_init` | `3.9950` | `0.710%` | Startup 256B `DC ZVA` zeroing of `14.0 EiB` `HH_TABLE` + `HOP1/2_PTRS` init |
| `tbl_build` | `3.1653` | `0.562%` | Per-node 6-window table builds (`28` `tau0` + `56` `c1` + `56` `comb` [win5=43b]) + $(M_{\text{hash}}, A_{\text{hash}}, \sigma_1)$ fold |
| `grp_drain` | `0.6698` | `0.119%` | Full 128-record WC end-of-group flush of all $2 \cdot 2^{36}$ Hop-1 & Hop-2 staging buffers per executed group |
| `cap_tail` | `0.2738` | `0.049%` | Actual-stopping continuation tail $\delta_{\text{fail,det}} \cdot W_{\text{opened,wc}}$ |
| `phase0` | `0.1272` | `0.023%` | Cold Phase-0 mining ($2^{114}$ pts), 2-hop routing, radix sort, dedup, pool broadcast |
| `sync_res` | `0.0000` | `0.000%` | Global group barriers + $O(1)$ 2-hop candidate resolution + complete RCB Alg 4/6 verification $[x]P = Q$ |
| **Total $E_{\text{run}}$** | **`562.7372`** | **`100.000%`** | $\log_2(E_{\text{run}}) \le 135.967848$ insts ($\le 126.002064$ units) |

Multiplying by $p_{\text{gate}} \le 0.390008546821535$, adding the strict gate + decode worst case `256` insts, and dividing by $C = 1{,}000$:
$$W_{\text{total}} = \frac{256 + p_{\text{gate}} \cdot E_{\text{run}}}{1{,}000}, \qquad \log_2(W_{\text{total}}) \le \frac{124643640859483521}{1000000000000000} = 124.643640859483521.$$
