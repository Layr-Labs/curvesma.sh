# `flat64-cohort-v4`: Zero-Heuristic Flat 64-Bit `grid72` Classical ECDLP Upper Bound for NIST P-256

## 1. Executive Summary & Main Theorem

**Target (`tracks/p256-ecdlp/target-profile.json`)**: NIST P-256 (`secp256r1`, SEC 2 v2.0 Section 2.4.2), defined over $\mathbb{F}_p$ with
$$p = 2^{256} - 2^{224} + 2^{192} + 2^{96} - 1, \qquad E/\mathbb{F}_p:\; y^2 = x^3 - 3x + b,$$
prime group order $r = |E(\mathbb{F}_p)| = \texttt{0xffffffff00000000ffffffffffffffffbce6faada7179e84f3b9cac2fc632551}$, cofactor $1$, and fixed generator $P = (G_x, G_y)$. Given only $Q = [x]P$ for uniform $x \in \{0, \dots, r - 1\}$ (including the identity target $Q = \mathcal{O}$ with $x = 0$) and fresh independent algorithm coins, output $x$.

**Accounting Convention (`tracks/classical-group-work-v2.json`)**: Scalar AArch64 instruction equivalents summed across all $N = 2^{72}$ processors, divided by the borrowed track normalization constant $C = 1{,}000$ scalar AArch64 instructions per target-group-operation unit. All preprocessing, mining, deterministic Sidon filtering, table construction, memory zeroing, arithmetic, 2-hop communication, linear probing, cold paths, count-aware end-of-group partial drains (zero stale-tail retransmission), resolution, attack-side verification $[x]P = Q$, rejection sampling, and failure continuations are charged once in full with zero nonuniform advice and zero multi-target amortization.

**Main Theorem (Exact Certified Bound)**: On the standard flat 64-bit `grid72` cluster specified in `machine.md` ($N = 2^{72}$ scalar ARMv8.7-A `+ls64+lse+rng` nodes with 256-byte `DC ZVA`, private flat 64-bit RAM $\le 2^{63.844021}\text{ B} < 2^{64}\text{ B}$ per node, explicit 2-hop blocking row/column peer ports, zero custom memory fabric and zero remote atomics), `flat64-cohort-v4` satisfies:

1. **Algorithmic Success (Zero Heuristics)**: Over uniform $Q = [x]P$ ($x \in \{0, \dots, r-1\}$) and fresh independent coins,
   $$\Pr[\text{output} = x] \;\ge\; p_{\text{gate}} \cdot \mathrm{lo}_{\text{run}} \;\ge\; \frac{39}{100} = 0.39,$$
   with $K_{\text{gate}} = 132713025582853017677986591943627803343$, $p_{\text{gate}} = K_{\text{gate}} / 2^{128} \le 0.390008529632944$, and $\mathrm{lo}_{\text{run}} \ge 0.999978129624622$.
2. **Total Expected Work (Exact Rational Certificate)**:
   $$W_{\text{total}} = \frac{\mathbb{E}[\text{total scalar AArch64 insts}]}{1{,}000}, \qquad \log_2(W_{\text{total}}) \in [124.644059236977886350,\; 124.644059236977886351],$$
   certifying the exact reduced rational claim
   $$\mathrm{time\_log2} \;=\; \frac{124644059236977887}{1000000000000000} \;=\; 124.644059236977887.$$
3. **Strict Finite All-Path Worst Case**: Every execution path (including adversarial `RNDR` exhaustion under $T_{\text{rej}} = 16$, deterministic Phase-0 radix sorting and Sidon filtering, count-aware end-of-group partial drains, and worst-case linear probing under $\mathrm{PROBE\_CAP} = 128$) terminates with work at most $2^{132.447979}$ target-group-operation equivalents.
4. **Memory, Preprocessing, Advice, and `no-LS64` Sensitivity**:
   - Peak cluster storage: `78,185,280,214,133,355,768,266,333,064,319,566,086,144` bytes ($\le 2^{135.844021}\text{ B}$; per-node $\le 2^{63.844021}\text{ B} < 2^{64}\text{ B}$).
   - Preprocessing (Phase-0 mining + deterministic Sidon filter + `14.0 EiB` `DC ZVA` zeroing + 6-window table construction): $\le 2^{119.745272}$ units, charged in full inside $W_{\text{total}}$.
   - Nonuniform advice: `0` bytes ($2^0\text{ B}$).
   - Exact `no-LS64` sensitivity (replacing every `ld64b`/`st64b` across the main attack, table builds, count-aware partial drains, and Phase-0 2-hop routing by 4 `ldp`/`stp` pairs, $+3$ insts each): **`124.847805554282924`** ($+84.32$ insts/inc).

**Zero Heuristics & Disclosures**: Every probability bound is elementary and self-contained (zero $H_T$ heuristic, Weil sums, resultant lemma, post-selection Sidon independence, stopping-time factorization, unexpanded $E_{\text{bad}}$ cells, or stale-tail retransmission). This is an analytical classical complexity bound, not a practical break of P-256; `experiment.py` verifies finite kernel exactness, canonicalization, formulas, Sidon filtering, linear-probing invariants, $E_{\text{bad}}$ expanded cells, count-aware partial drains, and wiring only.

---

## 2. Algorithm Architecture & End-to-End Protocol

### 2.1 Identity Check & Randomized Gate (`gate_p256`)

1. **Identity Target ($Q = \mathcal{O}$)**: Before opening the gate, node $(0,0)$ decodes $Q$ and checks whether $Q = \mathcal{O}$; if so, it immediately outputs $x = 0$ in $\le 122$ instructions (exact success $1 \ge 0.39$ on $x = 0$, matching `target-profile.json`).
2. **Randomized Gate (`gate_p256`)**: For $Q \neq \mathcal{O}$, node $(0,0)$ draws a uniform 128-bit integer $U \in \{0, \dots, 2^{128}-1\}$ from two 64-bit `mrs x?, rndr` calls, each with hard retry cap $T_{\text{rej}} = 16$ (worst-case strictly $130$ instructions on both retry-16 exit paths; total gate + decode worst-case $\le 256$ instructions). If $U \ge K_{\text{gate}}$ or `RNDR` fails all 16 retries, the algorithm halts and outputs `0` (charging $256$ instructions). Otherwise ($U < K_{\text{gate}}$, probability $p_{\text{gate}} = K_{\text{gate}}/2^{128}$), it broadcasts an open signal across `grid72` and executes the cold attack below.

### 2.2 Startup Coins: 2-Wise Affine Hash $f(x)$ & Sign-Pairing Coin $\sigma_1$

Immediately upon opening, node $(0,0)$ draws three fresh, independent startup coins (using bounded $T_{\text{rej}} = 16$ modular rejection sampling for $M_{\text{hash}} \in \mathbb{F}_p^*$ and $A_{\text{hash}} \in \mathbb{F}_p$, single-try rejection probability $\le (\epsilon + 1)/2^{256}$ where $\epsilon = 2^{256} - p < 2^{224}$, plus 1 unbiased bit $\sigma_1 \in \{+1, -1\}$):

- **2-wise independent affine hash**: $f(x) := (M_{\text{hash}} \cdot x + A_{\text{hash}}) \bmod p$. As $(M_{\text{hash}}, A_{\text{hash}})$ is uniform on $\mathbb{F}_p^* \times \mathbb{F}_p$, for any distinct $x_1 \neq x_2 \in \mathbb{F}_p$, $(f(x_1), f(x_2))$ is exactly uniform over all $p(p-1)$ ordered pairs of distinct elements of $\mathbb{F}_p$. As shown in Section 3.1, $f(x)$ is folded directly into the one-time table-build setup of `c1` and `comb` at **zero runtime instruction overhead**.
- **Global sign-pairing coin**: $\sigma_1 \in \{+1, -1\}$, folded into the one-time `tau0` and `c1` table builds and into `yprep_p256`'s sign of $\sigma_1 t^2$ (at **zero hot-loop instruction overhead**).

### 2.3 Phase 0: Pairwise-Independent Mining & Deterministic Radix-Sort Sidon Filter

The $N = 2^{72}$ nodes are partitioned into $N_{\text{coh}} = N / K_{\text{coh}} = 2^{62}$ contiguous row cohorts of $K_{\text{coh}} = 1{,}024$ nodes each, grouped into $N_{\text{pools}} = 2{,}048$ completely disjoint $X$-pools ($2^{51}$ cohorts per pool). Each node owns $P_X = 28$ mined 1-word Montgomery-delta pairs ($M_X = 56$ permanent points $X_1, \dots, X_{56}$). Thus each pool needs $P_{\text{pool}} = P_X \cdot K_{\text{coh}} = 28{,}672$ distinct pairs, and all $N_{\text{pools}} = 2{,}048$ pools require
$$P_{\text{global}} = N_{\text{pools}} \cdot P_{\text{pool}} = 58{,}720{,}256$$
globally distinct endpoint-disjoint pairs $(X_1, X_2)$ satisfying
$$0 \;<\; d^* \;:=\; ((x(X_2) - x(X_1)) \cdot 2^{64}) \bmod p \;<\; 2^{58}.$$

**Phase-0 Protocol (Charged in Full, Zero Post-Selection Independence Premise)**:
1. **Pairwise-independent chains**: Each of the $2^{72}$ nodes runs $2^{22}$ chains of length $L_0 = 2^{20}$ (`ychain_batch_p256` with per-lane `steps_ptr`, $B_Y = 2{,}048$), drawing fresh i.i.d. uniform $(a_c, s_c) \in \mathbb{Z}_r \times \mathbb{Z}_r^*$ ($T_{\text{rej}} = 16$; $[a_c]P, [s_c]P$ via RCB Alg 4/6, `2.8M` insts/chain) with $X_{c, t} = [a_c + t s_c]P$. Total: $N_{\text{pts}} = 2^{114}$ points across $C_0 = 2^{94}$ chains ($2^{42}$/node). Each chain is 2-wise uniform on distinct pairs in $\mathbb{Z}_r^2$, and tuples from distinct chains are i.i.d. uniform on $\mathbb{Z}_r$.
2. **2-hop routing & 8-pass radix sort**: Each $X_{c,t} \neq \mathcal{O}$ gets canonical $z = (x \cdot 2^{64}) \bmod p = \mathrm{MontMul}(x_{\text{mont}}, 2^{64} \bmod p) \in [0, p)$ (`gfp_mul_p256`, `115` insts), routes on top 72 bits of $z$ into `PHASE0_BUF` (`P0_RECV_CAP = 2^{46}` 64B recs = $16\times$ mean), and runs an 8-pass 16-bit radix sort on `z[183:58]` (double buffer in unused `HH_TABLE`, `400` insts/rec). Linear scan emits cross-chain pairs ($c_1 \neq c_2$) in the same $2^{58}$-bin with $x_1 \neq x_2$, $0 < z_2 - z_1 < 2^{58}$.
3. **Chain-disjoint matching $\mathcal{M}_{\text{disj}}$**: Deleting pairs sharing a chain yields a matching $\mathcal{M}_{\text{disj}}$ of size $\ge Z_{\text{mine}} - 2 W_{\text{reuse}} - L_{\text{ovf}}$. Node $(0,0)$ takes $P_{\text{take}} = P_{\text{global}} + K_{\text{sid}} = 59{,}768{,}832$ pairs ($K_{\text{sid}} = 2^{20}$; $M_{\text{take}} = 119{,}537{,}664$ scalars from distinct chains).
4. **Charged 100% deterministic 2-pass Sidon filter**:
   - *Pass 1 ($< 2^{30}$ insts)*: Sort $M_{\text{take}}$ scalars on $\mathrm{canon}(a_u) := \min(a_u \bmod r, (-a_u) \bmod r)$ and delete every pair with $\mathrm{canon}(a_u) = 0$ or duplicate $\mathrm{canon}(a_u) = \mathrm{canon}(a_v)$, preventing zero/negated scalars from polluting clean pairs in Pass 2.
   - *Pass 2*: Broadcast survivors ($\le 3.83\text{ GiB}$) to $2^{16}$ helpers; generate $\le 2\binom{M_{\text{take}}}{2} + 2 M_{\text{take}} \approx 2^{53.67}$ canonical 256-bit keys $\mathrm{canon}(a_u)$, $\mathrm{canon}(a_u+a_v)$ ($u \le v$), $\mathrm{canon}(a_u-a_v)$ ($u < v$). Route 48B recs by `key_256 >> 240` into `1.0 EiB` slices of unused `HH_TABLE` (global $< 0.7\text{ EiB}$, zero overflow). Run 16-pass radix sort + linear scan marking `bad[pair_id] = 1` on `key_256 == 0` or any duplicate key, deleting **all** non-trivial 1-, 2-, 3-, and 4-point relations mod $r$ with probability $1$. Charged at `P0_SID_FILTER_WC = 2^{70}` insts ($< 2^{-55}$ insts/inc) in `row phase0` and `W_opened_wc`.
5. If $\ge P_{\text{global}}$ pairs survive, assign the first $P_{\text{global}}$ to the $2{,}048$ pools and broadcast with $(M_{\text{hash}}, A_{\text{hash}}, \sigma_1)$. Conditioned on Phase-0 success, $E_{\text{sidon}}$ holds deterministically.

**Lemma 1 (Zero-Weil Phase-0 Yield, Chain Reuse, Receive Cap, and Unconditional Sidon-Filter Bound)**:
Let $B_0 = \lceil p / 2^{58} \rceil$ and $n_b = |\{X \in E(\mathbb{F}_p)\setminus\{\mathcal{O}\} : \lfloor z(X)/2^{58}\rfloor = b\}|$. Then $\sum_{b=0}^{B_0-1} n_b = r - 1$ and $0 \le n_b \le 2 \cdot 2^{58}$ deterministically.

1. *Cauchy-Schwarz lower bound*: For two independent uniform points $X, X' \in E(\mathbb{F}_p)$ from distinct Phase-0 chains,
   $$q_{0,\text{lb}} := \Pr[\text{same bin},\; x(X) \neq x(X'),\; X, X' \neq \mathcal{O}] \ge \frac{(\sum_b n_b)^2}{B_0 r^2} - \frac{2}{r} \ge \frac{1}{B_0} - \frac{2}{r B_0} - \frac{2}{r},$$
   and $q_{0,\text{ub}} := 2 \cdot 2^{58} / r$. Across $\binom{C_0}{2} L_0^2$ cross-chain pairs, $\mu_{0,\text{lb}} = \binom{C_0}{2} L_0^2 q_{0,\text{lb}} > 5.36 \times 10^8 \gg P_{\text{take}} + 2^{18} + 2$.
2. *Exact pairwise-independent count variance & chain-reuse deletion*: Because each chain $(a_c, s_c)$ is strictly 2-wise uniform on distinct pairs in $\mathbb{Z}_r^2$, for two distinct pairs $(t_1, t_2) \neq (t_1', t_2')$ on the **same** pair of chains $\{c_1, c_2\}$, conditioning on chain $c_1$ yields $\Pr[B(c_1,t_1)=B(c_2,t_2) \wedge B(c_1,t_1')=B(c_2,t_2')] \le \frac{r}{r-1} q_{0,\text{ub}}^2$. Pairs of cross-chain pairs on 4 distinct chains are independent (zero covariance), while 3-chain wedges contribute $\le C_0 L_0^2 N_{\text{pts}}^2 q_{0,\text{ub}}^2$. Thus
   $$\mathrm{Var}(Z_{\text{mine}}) \le \mu_{0,\text{ub}} + C_0 L_0^2 N_{\text{pts}}^2 q_{0,\text{ub}}^2 + \frac{C_0^2 L_0^4}{2} \frac{r}{r-1} q_{0,\text{ub}}^2, \qquad \delta_{\text{p0,count}} := \frac{\mathrm{Var}(Z_{\text{mine}})}{(\mu_{0,\text{lb}} - (P_{\text{take}} + 2^{18} + 2))^2} \le 4.7223 \times 10^{-9},$$
   and $\delta_{\text{p0,reuse}} := \Pr[W_{\text{reuse}} \ge 1] \le C_0 L_0^2 N_{\text{pts}}^2 q_{0,\text{ub}}^2 + C_0^2 L_0^4 \frac{r}{r-1} q_{0,\text{ub}}^2 \le 2.3283 \times 10^{-10}$.
3. *Fixed-pair receive-cap overflow*: Conditioned on a fixed cross-chain pair $e = ((c_1, t_1), (c_2, t_2))$ colliding in node $h$, the remaining $C_0 - 2$ pairwise-independent chains are strictly independent of $e$, and chains $c_1, c_2$ add at most $2 L_0$ points to $h$. By Chebyshev over those $C_0 - 2$ chains (mean $\le 2^{43}$, gap $\ge 2^{46} - 2 L_0 - 2^{43}$), $\mathbb{E}[L_{\text{ovf}}] \le \mu_{0,\text{ub}} \cdot \mathrm{Var}(N_h) / (2^{46} - 2 L_0 - \mathbb{E}[N_h])^2$, so by Markov $\delta_{\text{p0,recv}} := \Pr[L_{\text{ovf}} \ge 2^{18}] \le 9.5033 \times 10^{-12}$.
4. *Unconditional Sidon-filter survival bound on $\mathcal{M}_{\text{disj}}$ (zero post-selection independence assumption!)*: Every pair in $\mathcal{M}_{\text{disj}}$ is a cross-chain bin-colliding pair, and no two distinct pairs in $\mathcal{M}_{\text{disj}}$ share a chain. Any Sidon violation among the $P_{\text{take}}$ pairs taken from $\mathcal{M}_{\text{disj}}$ is a Sidon violation among pairs in $\mathcal{M}_{\text{disj}}$, where every distinct pair introduces 2 fresh i.i.d. uniform scalars on distinct chains. Classify **all** non-trivial 1-, 2-, 3-, and 4-point linear relations across pairs in $\mathcal{M}_{\text{disj}}$ by the number of involved pairs (without conditioning on selection!):
   - **Topology C (4-point relation $\pm a_{u_1} \pm a_{v_1} \pm a_{u_2} \pm a_{v_2} \equiv 0 \pmod r$ across 2 distinct pairs $\{(u_1, v_1), (u_2, v_2)\} \subseteq \mathcal{M}_{\text{disj}}$, 4 distinct chains)**: Dropping the second bin-collision indicator completely, for each of the $\le \frac{1}{8} N_{\text{pts}}^4$ unordered pairs of unordered pairs and $8$ sign patterns (up to overall negation), $\Pr[B(X_{u_1})=B(X_{v_1}) \wedge \sum s_i a_i \equiv 0] \le q_{0,\text{ub}} / r$, giving $\mathbb{E}[N_{\text{bad,C}}] \le N_{\text{pts}}^4 q_{0,\text{ub}} / r \le 8.000001$. For the second moment $\mathbb{E}[N_{\text{bad,C}}^2]$: because $\mathcal{M}_{\text{disj}}$ is a **matching**, any two distinct pairs-of-pairs $\{e_1, e_2\} \neq \{e_3, e_4\} \subseteq \mathcal{M}_{\text{disj}}$ share either **0 pairs** (8 distinct chains, strictly independent, contributing $\le (\mathbb{E}[N_{\text{bad,C}}])^2$) or **1 pair** (6 distinct chains: fixing $(u_1, v_1)$ with prob $\le q_{0,\text{ub}}$ and $(u_2, u_3)$ uniquely forces both $a_{v_2}$ and $a_{v_3}$ mod $r$ with prob $1/r^2$, contributing $\le 64 N_{\text{pts}}^6 q_{0,\text{ub}} / r^2 \le 1.91 \times 10^{-6}$). Hence $\mathbb{E}[N_{\text{bad,C}}^2] \le 72.000002$, and by 2nd-moment Markov,
     $$\Pr\bigl[N_{\text{bad,C}} \ge 2^{18}\bigr] \;\le\; \frac{\mathbb{E}[N_{\text{bad,C}}^2]}{2^{36}} \;\le\; 1.0478 \times 10^{-9}.$$
   - **All other topologies ($N_{\text{bad,other}}$)**: For Topology A (4 pairs, 8 chains; 4 free partners), $\le 16 \mu_{0,\text{ub}}^4 / r$; Topology B (3 pairs, 6 chains; 2 free partners), $\le 16 \mu_{0,\text{ub}}^3 / r$; Case 3a (3-point across 3 pairs), $\le 64 \mu_{0,\text{ub}}^3 / r$; Case 3b (3-point across 2 pairs; 1 free partner), $\le 64 \mu_{0,\text{ub}}^2 / r$; Case 2a (2-point across 2 pairs; 2 free partners), $\le 16 \mu_{0,\text{ub}}^2 / r$; Case 2b (1 pair: $2 a_{u_1} \equiv \pm a_{v_1}$ or $a_{u_1} \equiv \pm 2 a_{v_1}$, dropping bin condition; $a_{u_1} \equiv \pm a_{v_1}$ is already excluded by $x \neq x'$), $\le 2 N_{\text{pts}}^2 / r$; Case 1 ($a_{u_1} \equiv 0$, already excluded by affine check), $\le 2 \mu_{0,\text{ub}} / r$. Summing all 7 terms gives $\mathbb{E}[N_{\text{bad,other}}] \le 1.12 \times 10^{-8}$, and 1st-moment Markov gives $\Pr[N_{\text{bad,other}} \ge 2^{17}] \le 8.53 \times 10^{-14}$.
   - Deleting every pair involved in any violation removes at most $2 N_{\text{bad,C}} + 4 N_{\text{bad,other}}$ pairs, so the deterministic Sidon filter retains $< P_{\text{global}}$ pairs only if $N_{\text{bad,C}} \ge 2^{18}$ or $N_{\text{bad,other}} \ge 2^{17}$ (since $2 \cdot 2^{18} + 4 \cdot 2^{17} = 2^{20} = K_{\text{sid}}$). Hence
     $$\delta_{\text{p0,sidon}} \;\le\; 1.0478 \times 10^{-9}.$$
5. *Bounded rejection sampling ($T_{\text{rej}} = 16$)*: $\delta_{\text{p0,rej}} = 3 C_0 ((2^{256}-r+1)/2^{256})^{16} < 10^{-100}$.

Combining all five terms gives $\delta_{\text{phase0}} \le 6.0124 \times 10^{-9}$ (exact `Fraction` in `ledger.py`).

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
   - The cohort leader runs `yprep_p256` (`640 B` = `10` 64B lines per $Y$-step, taking canonical Montgomery $(x_{Y,\text{mont}}, y_{Y,\text{mont}})$ directly from `ychain_batch_p256`, converting $y_{Y,\text{mont}} \to y_{Y,\text{std}} = \mathrm{MontMul}(y_{Y,\text{mont}}, 1) \in [0, p)$ internally, and passing `sigma_neg = 1` iff $\sigma_1 = -1$) and streams batches of $B_Y = 2{,}048$ prepared $Y$-entries along the $1{,}024$-node cohort via `y_pipe_step_p256`.
   - Every node runs `fwd_pair_p256` across all $B_Y \cdot P_X = 57{,}344$ pairs in a batch (seeded by a fresh random Montgomery blind $r_1 \in \mathbb{F}_p^*$ sampled with $T_{\text{rej}} = 16$), executes **one** `gfp_inv_p256` (`255S + 13M`), and runs `bwd_pair_p256` to recover all $114{,}688$ signed inverses $\sigma_1 (x_Y - x_X)^{-1}$ and emit $229{,}376$ records (`X + Y` and `X - Y`).
   - Records traverse Hop 1 (`block_tx_128_p256` $\to$ `relay1_block_p256`), Hop 2 (`block_tx_128_p256` $\to$ `home_block_p256`), and insert into the `14.0 EiB` local `HH_TABLE`.
   - **Count-Aware End-of-Group Partial Drain (Zero Stale Tail)**: At the end of group $g$, nodes run a 3-barrier partial drain over all $2^{36}$ Hop-1 and $2^{36}$ Hop-2 staging buffers (each holding $0 \le k \le 128$ valid records in `buf[0..32k-1]`, `rem_bytes = ptr & 0x1FFF = 32k`):
     1. *Sub-barrier 1 $\to$ Hop-1 Drain*: Every node runs `drain_tx_var_p256` (`<= 471` WC) on each Hop-1 buffer: extracts $k = (\text{ptr}\mathbin{\&}\texttt{0x1FFF})\gg 5 \in [0, 128]$, resets `HOP1_PTRS[d0] = buf_base`, sends a 1-line count header $k$ + $\lceil k/2\rceil$ data lines, zeroing upper 32B (`x12..x15`) on odd $k$ (**zero stale bytes on wire**). Relays run `drain_relay1_var_p256` (`<= 1,238` WC), staging only those $k$ records into `HOP2_STAGE[d1]` (any full 128-record flush completed by valid records is paid in `row xport_hot`, `dr1_fl_wrap == r1_flush_stub_wrap == 17`).
     2. *Sub-barrier 2 $\to$ Hop-2 Drain*: Every node runs `drain_tx_var_p256` on each Hop-2 buffer (resetting `HOP2_PTRS[d1] = buf_base`), and home nodes run `drain_home_var_p256` (`<= 1,114` hot WC, sharing `L_hb_probe_A/B`), inserting **only** the $k$ valid records (stopping after record A on odd $k$ — zero stale insertions or duplicate candidates).
     3. *Sub-barrier 3 $\to$ Resolution & Stopping*: Resolve `CAND_BUF` via $O(1)$ 2-hop lookups using `(r_src, c_src, u_tot, x_idx, sign)` (`CAND_CAP = REQ_CAP_NODE = 2^{37}`), verify $[x]P \stackrel{?}{=} Q$ via RCB Alg 4/6, and sync at Sub-barrier 3 (`3*256 = 768` insts/node/group in `row sync_res` and `W_opened_wc`). If verified, halt and output $x$.

---

## 3. Exact Arithmetic, Canonicalization Invariants, Affine-Hashed LDEC, & Branchless `MontSqr`

### 3.0 Lemma 0 (Deterministic Arithmetic Range & Canonicalization Invariants)

Let $R = 2^{256} = p + \epsilon$ ($\epsilon = 2^{224} - 2^{192} - 2^{96} + 1 < 2^{224}$, so $p < R < 2p$). Every arithmetic kernel enforces an explicit deterministic input/output range:

1. **Strictly canonical `[0, p)` kernels (`gfp_mul_p256`, `gfp_sqr_p256`, `gfp_inv_p256`, `gfp_sub_mod_p`, `gfp_add_mod_p_canon`, `gfp_shl64_mod_p`, `ychain_batch_p256`, `yprep_p256`, `tbld_tau0_p256`, `tbld_comb_p256`)**:
   - For all $a, b \in [0, p)$, $(ab + mp)/R < 2p - 1$. Both `gfp_mul_p256` (`115` constant insts) and `gfp_sqr_p256` (`93` constant insts) follow the 27-insn `extr` reduction with a 12-insn branchless 257-bit subtraction of $p$ (`adc` + `adds/sbcs` + `4x csel cs`), returning the unique residue in $[0, p)$ (e.g., `gfp_sqr_p256(p - 2^{128}) = 1 < p`).
   - `gfp_inv_p256` accepts any lazy $a \in [0, R)$ (from `fwd_pair_p256`), branchlessly canonicalizes $a \mapsto a \bmod p \in [0, p)$ on its private stack at entry ($R < 2p$), and runs $255\mathrm{S} + 13\mathrm{M}$ canonically, returning $[0, p)$ (`0` on $a \in \{0, p\}$).
   - Hence `gfp_sub_mod_p` (in `ychain_batch_p256` and `yprep_p256` at `sigma_neg=1`) never receives a $[p, R)$ operand: every `ychain_batch_p256` output $(x_{\text{mont}}, y_{\text{mont}})$, `yprep_p256`'s $\sigma_1 t^2$, and `yprep_p256`'s internal $y_{Y,\text{std}} = \mathrm{MontMul}(y_{Y,\text{mont}}, 1)$ lie strictly in $[0, p)$.
   - In `gfp_shl64_mod_p`, $S_1 = a_{\text{lo}} 2^{64} + x_5 \epsilon \in [0, (2^{32}-1)R)$ and $S_2 = (S_1 \bmod R) + x_{12}\epsilon < 2p$, so the carry fold + `csel cs` returns exact $(a \cdot 2^{64}) \bmod p \in [0, p)$.
   - In `yprep_frac256_p256`, $q_k p + r_k + t_k \epsilon = v R$ ($r_k < R$) holds for all $v \in [0, p)$: backward induction shows $t_9 \ge 1$ requires $v > R + 8 \cdot 2^{224} > p$, so $t_9 = 0$ identically and $r_9 < R < 2p$, making the final `r_9 >= p` check return exact $\lfloor v R / p \rfloor$ for all $v \in [0, p)$.
2. **Closed lazy `[0, R)` kernels (`fwd_pair_p256`, `bwd_pair_p256`, `mont1_delta_add_p256`)**:
   - `fwd_pair_p256` sums 7 canonical $[0, p)$ values ($c \le 6$), giving $S_{\text{fold}} = (S \bmod R) + c\epsilon < R + 6\epsilon < 2p \implies q_j \in [0, R)$.
   - For all $a, b \in [0, R)$, $(ab + mp)/R < R + p - 2 < 2R$, so 1-shot `b.cc` `sub p` closes $[0, R)^2 \to [0, R)$, and branchless `MontSqr` gives $w_{\text{raw}} < R + p < 2R$ ($c \in \{0, 1\}$, 43-bit `comb` Win 5 exact). In `bwd_pair_p256`, $t - x_2 \in [0, R)$, and $i_1' + t_{\text{red}}(I_{12}') < 2R + p < 3R$ (`x15 in {0, 1, 2}`), folded into $[0, R)$ by `fold1` + $\le 2$ passes of `L_bp_i2_fold2`. All 6-window decompositions and `[-22, +8]` LDEC bounds hold deterministically on $[0, R)$.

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

1. **`fwd_pair` `efold` (`6` insts)**: Overflow $\mathrm{sum}_{\text{lo}} + c \cdot \epsilon \ge 2^{256}$ ($1 \le c \le 6$) implies $\mathrm{sum}_{\text{lo}} + c\epsilon \in [R, R + c\epsilon)$, so $q_j = \sigma_1(t - x_1)(t - x_2) \bmod p \in [\epsilon, (c+1)\epsilon) \subset [\epsilon, 7\epsilon)$ (size $6\epsilon$). Each residue has $\le 2$ roots $t \in \mathbb{F}_p$ ($\le 4$ curve points $Y$), so $\Pr[\text{efold}] \le 24\epsilon / r < 2^{-27}$.
2. **`fwd_pair` $P_j$, `bwd_pair` $B_{\text{next}}$, `bwd_pair` $I_{12}$, and `bwd_pair` $i_1'$ (`6` insts each)**: Under the fresh uniform batch blind $r_1 \leftrightarrow p - r_1$ (for $P_j, B_{\text{next}}$) or startup sign coin $\sigma_1 \leftrightarrow -\sigma_1$ (for $I_{12}, i_1'$: in $I_{12} = \mathrm{MontMul}(B_{\text{cur}}', P_{j-1}')$, exactly one factor negates mod $p$ for both odd and even $j$), Theorem 1 applies strictly whenever neither operand nor its partner is $0$ or in $[p, R)$. Accounting explicitly for lazy $[p, R)$ operands ($\le 2\epsilon/(p-1)$ via uniform $r_1$ or $\le 4\epsilon/r$ for $q_j$, $\le 8\epsilon/r$ for $I_{12}'(\pm 1)$, $\le 2\epsilon/r$ for $t - x_2$) and zero-product batches ($\le 4 B_Y P_X / r \ll \epsilon/r$), each of the four branches has exact probability $\le \frac{1}{2} + \frac{16\epsilon}{r}$.
3. **`bwd_pair` $t - x_2$ (`6` insts)**: Charged at **100% deterministic worst case** ($p = 1$).
4. **`bwd_pair` $i_2' = i_1' + t_{\text{red}}(I_{12}')$ (`fold1` = 9 insts, `fold2` WC = $2 \times 8 = 16$ insts)**:
   - Let $t_{\text{red}}(u) = (u d^* + m_1(u) p) / 2^{64}$ with $m_1(u) = (u d^*) \bmod 2^{64}$ (since $-p^{-1} \equiv 1 \pmod{2^{64}}$) and $0 < d^* < 2^{58}$.
   - Outside lazy/zero operands $\{I_{12}'(\pm 1) \notin [1, p-1] \text{ or } i_1'(\pm 1) \notin [1, p-1]\}$ (prob $\le 16\epsilon/r$), $u_+ + u_- = p$ and $i_1'(+) + i_1'(-) = p$. Whenever $m_1(u_+) < 2^{64} - d^*$, $m_1(u_+) + m_1(u_-) = 2^{64} - d^*$, giving $t_{\text{red}}(u_+) + t_{\text{red}}(u_-) = p$ and $S(+) + S(-) = 2p < 2R$, so at most one sign has `x15 >= 1`.
   - Writing $g = \gcd(d^*, 2^{64})$, there are $d^*/g$ multiples of $g$ in $[2^{64}-d^*, 2^{64})$, giving $\le d^* \lceil p / 2^{64} \rceil$ residues $u_+ \in [0, p)$ and $\le 4 d^* \lceil p / 2^{64} \rceil$ curve points $Y$. Thus
     $$\Pr[\text{fold1}] \;\le\; \frac{1}{2} + \frac{4 \cdot 2^{58}}{2^{64}} + \frac{16\epsilon}{r} \;=\; \frac{9}{16} + \frac{16\epsilon}{r}.$$
   - For `fold2` (`x15 == 2` or `x15 >= 1` with `sum_lo >= p`): for any lazy $I_{12}', i_1' \in [0, R)$, $t_{\text{red}} < p + 2^{250}$, so `x15 == 2` forces $i_1' \in [R - 2^{250}, R)$ (at most $2^{250}$ residues mod $p$, prob $\le 2 \cdot 2^{250}/r$), and `sum_lo >= p` forces $i_2' \bmod p \in [\epsilon, 2\epsilon)$ ($\le 2\epsilon/r$); adding $2\epsilon/r$ for zero-batch gives
     $$\Pr[\text{fold2}] \;\le\; \frac{2 \cdot 2^{250}}{r} + \frac{4\epsilon}{r} \;\approx\; \frac{1}{32}.$$
5. **`bwd_pair` `MontSqr(i_1')` & `MontSqr(i_2')`**: **100% branchless** (Section 3.2).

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

If $W_{G_{\text{grp}}} \ge 1$, Phase 0 succeeded, no $T_{\text{rej}} = 16$ draw exhausted, no Montgomery batch inversion anywhere in Phase 0 or groups $0 \dots 511$ hit a zero denominator ($E_{\text{zero-batch}}$: union bound over all $S_{\max}/2$ incidences, $S_{\max}/(2M_X)$ main $Y$-steps, and $N_{\text{pts}}$ Phase-0 steps gives $\delta_{\text{zero-batch}} := 2 S_{\max}/r \le 1.9520 \times 10^{-38}$), and $\sum_{e} I_e F_e = 0$, then **every** cross-pool collision $e$ with $I_e = 1$ survives all caps, is detected at its home node, is resolved in $O(1)$ hops, and passes $[x]P = Q$, forcing $D = 1$. Hence we have the **deterministic** inclusion
$$\{D = 0\} \;\subseteq\; \{W_{G_{\text{grp}}} = 0\} \;\cup\; E_{\text{fail,det}}, \qquad E_{\text{fail,det}} := E_{\text{phase0}} \cup E_{\text{rej}} \cup E_{\text{zero-batch}} \cup \Bigl\{\sum_{e \in \mathcal{E}_{G_{\text{grp}}}} I_e F_e \ge 1\Bigr\}.$$
By Markov's inequality and linearity of expectation over **all** pairs $e$ (never conditioning on an arbitrary winning pair!),
$$\Pr\Bigl[\sum_e I_e F_e \ge 1\Bigr] \;\le\; \sum_e \mathbb{E}[I_e F_e] \;\le\; \Gamma(G_{\text{grp}}) p_{\text{pair,ub}} \cdot \max_e \Pr[F_e = 1 \mid I_e = 1] \;=\; \mu_{\text{ub}} \cdot \delta_{\text{cap,fixed}}.$$

### 5.2 Exact Expanded-Cell Analysis for Approximate LDEC Labels & 14 EiB Linear Probing ($\mathrm{PROBE\_CAP} = 128$)

Because `bwd_pair_p256` emits approximate 192-bit labels $\widehat{L}(Z) = (L_{\text{exact}}(Z) + \delta(Z)) \bmod 2^{192}$ with $\delta(Z) \in [-22, +8]$ **for every** $Z \in E(\mathbb{F}_p)\setminus\{\mathcal{O}\}$ (including boundary points in $E_{\text{bad}}(f)$, which are not filtered before routing or insertion), we never apply unexpanded exact-cell masses to the record stream. Instead, we bound the **exact expanded inverse image** of every routing, bucket, filter, and candidate cell across **100% of emitted records**:

**Lemma 4A (Deterministic Expanded-Cell Preimage Bound for All Emitted Records, Including $E_{\text{bad}}$)**:
For any subset $C \subseteq \mathbb{Z}_{2^{192}}$ of approximate 192-bit labels, define the deterministic expanded $\mathbb{F}_p$-preimage
$$S^{\text{exp}}(C) \;:=\; \bigl\{ v \in \mathbb{F}_p :\; \exists\, \delta \in [-22, +8] \text{ such that } \bigl(\lfloor 2^{192} v / p \rfloor + \delta\bigr) \bmod 2^{192} \in C \bigr\},$$
which is a fixed subset of $\mathbb{F}_p$ independent of $(M_{\text{hash}}, A_{\text{hash}}, Y, \delta)$. Since $L_{\text{exact}}(v) = \lfloor \mathrm{frac}_{256}(v)/2^{64} \rfloor = \lfloor 2^{192} v / p \rfloor$ identically, **every** emitted record $Z \in E(\mathbb{F}_p)\setminus\{\mathcal{O}\}$ (both $E_{\text{good}}$ and $E_{\text{bad}}$) satisfies $\widehat{L}(Z) \in C \implies f(x(Z)) \in S^{\text{exp}}(C)$ deterministically.

If $C$ is a single contiguous interval of $W$ integers in $\mathbb{Z}_{2^{192}}$, then $\{y \in \mathbb{Z}_{2^{192}} : \exists\,\delta \in [-22,+8],\, (y+\delta) \bmod 2^{192} \in C\}$ consists of $W + 30$ consecutive integers mod $2^{192}$ (either 1 interval in $[0, 2^{192})$ or 2 wrapped intervals whose lengths sum to $W + 30$), so $|S^{\text{exp}}(C)| \le \lceil (W + 30) p / 2^{192} \rceil + 2$ (covering all carries across `d1`, `L1`, `L2_lo`, `d0`, and mod-$2^{192}$ wrap-around). Applying this to every cell type in the algorithm:
1. **174-bit approximate key cell** ($W = 2^{18}$): $w_{174,\text{exp}} := \lceil (2^{18} + 30) p / 2^{192} \rceil + 2$ ($\approx 1.000115 \cdot \lceil p / 2^{174}\rceil$).
2. **164-bit `(d0, L2_lo, L1, d1)` slice** ($W = 2^{28}$): $w_{164,\text{exp}} := \lceil (2^{28} + 30) p / 2^{192} \rceil + 2$ ($\approx 1.00000012 \cdot \lceil p / 2^{164}\rceil$).
3. **136-bit approximate `(d0, d1, L1)` filter cell** ($2^{28}$ slices of `L2_lo`): $w_{136,\text{exp}} := 2^{28} w_{164,\text{exp}}$.
4. **72-bit approximate home node `(d0, d1)`** ($2^{92}$ slices of `(L2_lo, L1)`): $w_{\text{node,exp}} := 2^{92} w_{164,\text{exp}}$.
5. **$L$ consecutive buckets $I_{L, b}$ at `(d0, d1)`** under `bkt = umulh(L1, 7 << 55)` ($2^{28} \cdot \lceil 512 L / 7 \rceil$ slices):
   $$|S_{L, b}^{\text{exp}}| \;\le\; v_{\text{exp}}(L) \;:=\; 2^{28} \cdot \lceil 512 L / 7 \rceil \cdot w_{164,\text{exp}}.$$
6. **Approximate-to-approximate same-$Y$ sibling overlap**: Because $30 < 2^{18} < 2^{28}$, any fixed $v \in \mathbb{F}_p$ belongs to at most **2** expanded 174-bit cells (or 2 expanded 136-bit cells, or 2 expanded buckets), so for any two same-$Y$ siblings $z_1, z_2$ with $x(z_1) \neq x(z_2)$, 2-wise independence of $f$ yields $\Pr_f[\widehat{\mathrm{key}}_{174}(z_1) = \widehat{\mathrm{key}}_{174}(z_2)] \le 2 w_{174,\text{exp}} / (p - 1)$ (and identically $2 w_{136,\text{exp}} / (p - 1)$ for 136-bit `L1` matches and $2 v_{\text{exp}}(\cdot)/(p-1)$ for bucket proximity).

Every concentration, occupancy, probing, candidate-cap, request-cap, and `L1`-match bound in Sections 5.2–5.4 and `ledger.py` uses these expanded preimages $S^{\text{exp}}$ exclusively, so **no** unexpanded approximation on $E_{\text{bad}}$ occurs anywhere.

**Lemma 4 (2-Wise Affine Hash Bucket-Mass Concentration on Expanded Preimages)**:
For any fixed bucket interval $I_{L, b}$ and its deterministic expanded preimage $S = S_{L, b}^{\text{exp}} \subset \mathbb{F}_p$ ($|S| \le v_{\text{exp}}(L)$), let $N_f(S) = \sum_{x \in \mathbb{F}_p} m(x) \mathbf{1}_{f(x) \in S}$ be the number of curve points mapping into $S$ under $f(x) = (M_{\text{hash}} x + A_{\text{hash}}) \bmod p$, where $m(x) \in \{0, 1, 2\}$ and $\sum_x m(x) = r - 1$. By 2-wise independence (exact negative correlation $(|S|-1)/(p-1) \le |S|/p$ for $x \neq x'$):
$$\mathbb{E}_f[N_f(S)] = \frac{(r - 1)|S|}{p} =: \mu_S, \qquad \mathrm{Var}_f(N_f(S)) \le \sum_x m(x)^2 \frac{|S|}{p} \le 2 \mu_S.$$
Therefore, for $\varepsilon_{\text{hash}} = 2^{-20}$, Chebyshev gives
$$\Pr_f\bigl[\mathrm{Heavy}_f(L, b)\bigr] := \Pr_f\bigl[N_f(S_{L,b}^{\text{exp}}) > (1 + \varepsilon_{\text{hash}}) \mu_S\bigr] \;\le\; \frac{2}{\varepsilon_{\text{hash}}^2 \mu_S} \;\le\; \frac{2^{-85}}{L}.$$
On the complement of $\mathrm{Heavy}_f(L, b)$, every independent emitted record (whether in $E_{\text{good}}$ or $E_{\text{bad}}$!) lands in $I_{L, b}$ with probability $\le N_f(S_{L, b}^{\text{exp}})/r \le (1 + \varepsilon_{\text{hash}}) v_{\text{exp}}(L) / p =: q_L^{\text{eff}}$ (**eliminating the factor-of-2 worst-case curve-point bound across the entire approximate record stream with zero Weil sums!**).

**Lemma 5 (Deterministic Linear-Probing Run Lemma & Fixed-$b$ Reduction)**:
If inserting a key at bucket $b^*$ probes $\ge m$ full 2-slot buckets ($b^*, \dots, b^* + m - 1$), walking backward from $b^*$ to the first non-full bucket $a - 1$ yields an integer $L \in [m, \mathrm{HH\_BKTS}]$ such that **all** $2L$ keys occupying the unique contiguous interval $I_{L, m}(b^*) = [b^* + m - L, b^* + m - 1]$ (modulo `HH_BKTS`) hashed into $I_{L, m}(b^*)$.

Applying Lemma 5 with $m = \mathrm{PROBE\_CAP} = 128$ to a fixed pair $e = (\ell_1, \ell_2)$ on segments $(c_1, c_2)$ (noting $I_e = 1$ requires $\ell_1, \ell_2 \in E_{\text{good}}(f)$, so $e$'s own bucket $b^*$ is exact, while every other leaf $z \notin \{\ell_1, \ell_2\}$ uses the expanded preimage $S_{L_{\text{hi}}, b^*}^{\text{exp}}$):
1. Cover $[128, 7 \cdot 2^{55}]$ by $248$ scales $[L_{\text{cur}}, L_{\text{hi}}]$ (step $+4$ on $[128, 512)$, ratio $5/4$ up to $7 \cdot 2^{55}$). If any $L \in [L_{\text{cur}}, L_{\text{hi}}]$ has $\ge 2L$ keys in $I_{L, 128}(b^*)$, then the single fixed-width interval $I_{L_{\text{hi}}, 128}(b^*)$ received $\ge 2 L_{\text{cur}} - 2$ keys other than $e$'s two leaves.
2. Exclude $(c_1, c_2)$'s extra leaves: for $L_{\text{hi}} \le 2^{40}$, bound the event that $(c_1, c_2)$ sends any 3rd leaf into $I_{L_{\text{hi}}, 128}(b^*)$ via $S_{L_{\text{hi}}, b^*}^{\text{exp}}$ directly by 2-wise independence of $f$ for same-$Y$ siblings ($\le 2(M_{\text{coh}}-1)(v_{\text{exp}}(L_{\text{hi}})/(p-1) + 2/(E_{\text{good,lb}}-8))$) plus 2-wise uniformity of other steps; for $L_{\text{hi}} > 2^{40}$, subtract $(c_1, c_2)$'s deterministic maximum $2 L_{\text{seg,leaves}}$ from $k_{\text{need}}$.
3. Define the random bad-bucket set of all other segments $W_{-e}$ (100% independent of $(c_1, c_2)$ and $Z^*$!):
   $$\mathrm{Bad}_{\text{run}}(f, W_{-e}, L_{\text{hi}}) := \bigl\{ b \in [0, N_{\text{bkts}}) :\; N_{-e}\bigl(S_{L_{\text{hi}}, 128}^{\text{exp}}(b)\bigr) \ge k_{\text{need}} \bigr\}.$$
   Conditioned on $(f, W_{-e})$ and $I_e = 1$, Lemma 2 gives $\Pr_{Z^*}[b^* \in \mathrm{Bad}_{\text{run}} \mid I_e = 1, f, W_{-e}] \le |\mathrm{Bad}_{\text{run}}| \cdot (2 v_{\text{exp}}(1) / (E_{\text{good,lb}} - 8))$. Taking expectation over $(f, W_{-e})$ by linearity of expectation:
   $$\Pr[b^* \in \mathrm{Bad}_{\text{run}} \mid I_e = 1] \;\le\; \underbrace{\frac{N_{\text{bkts}} \cdot 2 v_{\text{exp}}(1)}{E_{\text{good,lb}} - 8}}_{\approx 2.024} \cdot \max_b \Pr_{f, W_{-e}}\bigl[N_{-e}\bigl(S_{L_{\text{hi}}, 128}^{\text{exp}}(b)\bigr) \ge k_{\text{need}}\bigr].$$
4. For a **fixed** $b$, split on $\mathrm{Heavy}_f(L_{\text{hi}}, b)$ (Lemma 4), and on its complement take the minimum of Two-Step Bernoulli Chernoff and Elementary Chebyshev using the deterministic expanded preimage $S_{L_{\text{hi}}, 128}^{\text{exp}}(b)$ (whose 2-wise pair probability is $\le \frac{2}{r-1} \frac{v_{\text{exp}}}{p} + (\frac{v_{\text{exp}}}{p})^2$).

Summing across all $248$ scales in exact `Fraction` arithmetic (`ledger.py`) yields:
$$\delta_{\text{probe,fixed}} \le 8.4551 \times 10^{-9}.$$
Combined with expanded-cell Markov bounds on `CAND_CAP = 2^{37}` ($\delta_{\text{cand,fixed}} \le 1.6442 \times 10^{-7}$, explicitly including cross-segment, same-segment different-$Y$, and same-$Y$ approximate-to-approximate sibling pairs across all of $W_{-e}$ and $(c_1, c_2)$) and `REQ_CAP_NODE = 2^{37}` ($\delta_{\text{req,fixed}} \le 3.2876 \times 10^{-7}$), Theorem 0 yields:
$$\delta_{\text{cap,tot}} = \mu_{\text{ub}} (\delta_{\text{probe,fixed}} + \delta_{\text{cand,fixed}} + \delta_{\text{req,fixed}}) \le 5.5304 \times 10^{-6},$$
$$\delta_{\text{fail,det}} = \delta_{\text{phase0}} + \delta_{\text{cap,tot}} + \delta_{\text{rej,main}} + \delta_{\text{zero-batch}} \le 5.5365 \times 10^{-6}, \qquad \mathrm{lo}_{\text{run}} = 1 - p_{\text{no-coll}} - \delta_{\text{fail,det}} \ge 0.999978129624622.$$

### 5.3 Actual-Stopping Continuation Work Tail ($A_g^{\text{run}} \le \mathbf{1}_{W_g = 0} + \mathbf{1}_{E_{\text{fail,det}}}$)

Let $A_g^{\text{run}} \in \{0, 1\}$ indicate that the opened algorithm actually executes group $g \in \{0, \dots, 511\}$ (i.e., has not halted and verified $x$ by the end of group $g - 1$). Because any run with $W_g \ge 1$ and $\neg E_{\text{fail,det}}$ detects and verifies $x$ by the end of group $g$, we have the **deterministic** inequality
$$A_g^{\text{run}} \;\le\; \mathbf{1}_{W_g = 0} + \mathbf{1}_{E_{\text{fail,det}}}.$$
Therefore, letting $C_g$ be the total work executed during group $g$ and $W_{\text{prep}}$ be the one-time startup work (Phase 0 + `zero_init` + `tbl_build`),
$$\mathbb{E}[\text{opened work}] \;\le\; \mathbb{E}[W_{\text{prep}}] \;+\; \sum_{g=0}^{G_{\text{grp}}-1} \mathbb{E}\bigl[\mathbf{1}_{W_g = 0} \cdot C_g\bigr] \;+\; \delta_{\text{fail,det}} \cdot W_{\text{opened,wc}},$$
where $W_{\text{opened,wc}} \le 2^{132.447979}$ target-group-operation units deterministically bounds every finite execution path (`row cap_tail = 0.2716` insts/inc, `0.048%` of $E_{\text{run}}$).

### 5.4 Exact Stopping-Time Conditional Cost Theorem ($\mathbb{E}[\mathbf{1}_{W_g = 0} \cdot C_g]$)

Because $\{W_g = 0\}$ depends on the prior groups $\mathcal{F}_{g-1}$ and the affine hash $f = (M_{\text{hash}}, A_{\text{hash}})$, we do **not** assume $\mathbb{E}[\mathbf{1}_{W_g = 0} C_g] = \Pr[W_g = 0] \mathbb{E}[C_g]$; instead we bound every term of $\mathbb{E}[\mathbf{1}_{W_g = 0} C_g]$ rigorously:

1. **Group-$g$-independent work (`leaf_hot`, `xport_hot`, `grp_drain`, `sync_res` barriers)**: Let $\mathcal{F}_{g-1}$ be the $\sigma$-algebra of Phase 0 and groups $0, \dots, g-1$. The event $\{W_g = 0\}$ is $(\mathcal{F}_{g-1}, f)$-measurable and is **strictly independent** of $\sigma_1 \in \{+1, -1\}$ (since $E_{\text{good}}(f)$ and the emitted curve points $X \pm Y$ do not depend on $\sigma_1$), of all group-$g$ segment seeds, and of all group-$g$ batch blinds $r_1$. Every hot/branch bound in Theorem 1 (Section 3.4) and every deterministic transport/drain/barrier bound therefore satisfies $\mathbb{E}[C_g^{\text{leaf+xport+drain}} \mid \mathcal{F}_{g-1}, f] \le \bar{C}_g^{\text{leaf+xport+drain}}$ pointwise. By the tower property,
   $$\mathbb{E}\bigl[\mathbf{1}_{W_g = 0} \cdot C_g^{\text{leaf+xport+drain}}\bigr] \;\le\; \Pr[W_g = 0] \cdot \bar{C}_g^{\text{leaf+xport+drain}} \;\le\; p_s[g] \cdot \bar{C}_g^{\text{leaf+xport+drain}}.$$
2. **64-bit `L1` verify hits (`hb_cold_cand_hit`, 17 insts) & 174-bit candidate resolutions (`row sync_res`)**: For each leaf $z$ in segment $c_g \in \text{group } g$, `cmp x0, x8` at home node `(d0, d1)` fires on a prior leaf $z'$ iff $(d_0, d_1, L_1)$ (136 bits) matches. Conditioned on $(S^{(-c_g)}, f)$, each of the $\le S_{g,\text{end}}$ other leaves in groups $0 \dots g$ fixes one expanded 136-bit cell of deterministic curve-point mass $\le q_{136,\text{det}} := 2 w_{136,\text{exp}} / r$ (and one expanded 174-bit cell of deterministic mass $\le q_{174,\text{det}} := 2 w_{174,\text{exp}} / r$), while intra-segment $c_g$ matches are independent of $(\mathcal{F}_{g-1}, W_g)$. By the exact tower property,
   $$\mathbb{E}\bigl[\mathbf{1}_{W_g = 0} \cdot (\text{136-bit matches in group } g)\bigr] \;\le\; p_s[g] \cdot L_{\text{grp}} \cdot \bigl(S_{g,\text{end}} q_{136,\text{det}} + \text{own}_{136}\bigr)$$
   (and identically for 174-bit candidates, plus $\mu_{\text{ub}}$ unconditional true collisions).
3. **Home linear-probing cost $C_g^{\text{probe}}$ (Monotonicity + Order-Invariance + Leave-One-Out + Efron-Stein)**:
   For a bucket $b$ and bucket-occupancy vector $\mathrm{occ}(\cdot) \in \{0, 1, 2\}^{N_{\text{bkts}}}$, the non-candidate cold probing cost of inserting at $b$ is bounded by
   $$\phi_b(\mathrm{occ}) \;:=\; 8 \cdot \mathbf{1}_{\mathrm{occ}(b) \ge 1} + 4 \cdot \mathbf{1}_{\mathrm{occ}(b) = 2} + 15 \sum_{m=1}^{128} \mathbf{1}_{\forall j \in [0, m-1]:\, \mathrm{occ}(b+j) = 2} \;\in\; [0, C_{\text{probe,max}}], \qquad C_{\text{probe,max}} = 1{,}932.$$
   - *Step A (Order-Invariance & Monotonicity)*: Let $\tilde{T}(B)$ be the occupancy vector from inserting multiset $B$ into an uncapped 2-slot linear-probing table (capped at $2\,\mathrm{HH\_BKTS}$). For adjacent insertions $(x, y)$ into $T_0$, let $b_x, b_y$ be the first non-full buckets at/after $x, y$: if $b_x \neq b_y$ or $\mathrm{occ}(T_0, b_x) = 0$, both orders increment $b_x, b_y$; if $b_x = b_y = b^*$ and $\mathrm{occ}(T_0, b^*) = 1$, either order fills $b^*$ and places the second at the same next non-full bucket $b^{**}$. Since adjacent transpositions generate $S_{|B|}$, $\tilde{T}(B)$ is **order-invariant**, and adding/deleting 1 record changes $\tilde{T}(B)$ at $\le 1$ bucket. By induction on step $t$, actual `PROBE_CAP = 128` table $T^{(t)} \le \tilde{T}^{(t)}$ bucket-by-bucket, so $T_{\text{at } z} \le \tilde{T}_g^{(-z)} := \tilde{T}(S^{(0..g)} \setminus \{z\})$.
   - *Step B (Leave-One-Segment-Out)*: Set $L_{\text{win}} := 2 L_{\text{seg,leaves}} + 128$. If $\phi_{b(z)}(\tilde{T}_g^{(-z)}) > \phi_{b(z)}(\tilde{T}_g^{(-c_g)})$, some $z' \in c_g \setminus \{z\}$ increments $b' \in [b(z), b(z)+127]$, forcing every bucket in $[b(z'), b'-1]$ full in $\tilde{T}_g^{(-z)}$. Either $b(z') \in [b(z) - L_{\text{win}}, b(z) + 127]$ ($p_{\text{own,prox}} < 2^{-53}$), or the maximal full run $[b_{\text{start}}, b(z)-1]$ has length $L \ge L_{\text{win}}$, forcing $\tilde{T}_g^{(-c_g)}$ alone to have $\ge 2L - L_{\text{seg,leaves}}$ primary leaves in $[b(z)-L, b(z)-1]$. Bounding $\mathbf{1}_{W_g=0} \le 1$ and summing a $5/4$-geometric Chebyshev cover over $[L_{\text{win}}, \mathrm{HH\_BKTS}]$ charges both remainders unconditionally ($< 10^{-6}$ insts/leaf).
   - *Step C (Tower Property over $S_{c_g}$ + Efron-Stein on $\Psi_g$ given $f$, Using Approximate Expanded Bucket Weights)*: For each leaf $z = X + s Y$ (fixed $X, s$ and uniform $Y \in E(\mathbb{F}_p)$), let $w_{b'}^{(X, s)}(f) := \Pr_Y[\widehat{b}(X + s Y) = b' \mid f]$. Because every emitted record lands in at most one bucket $b'$, $\sum_{b'} w_{b'}^{(X, s)}(f) \le 1$ identically; and by Lemma 4A, $w_{b'}^{(X, s)}(f) \le N_f(S_{1, b'}^{\text{exp}}) / r \le 2 v_{\text{exp}}(1) / r$ deterministically for every $(X, s, f, b')$ (covering both $E_{\text{good}}$ and $E_{\text{bad}}$!). Because $\{W_g = 0\}$ is independent of every group-$g$ segment $S_{c_g}$, taking $\mathbb{E}[\cdot \mid S^{(-c_g)}, f]$ yields
     $$\mathbb{E}\Bigl[\mathbf{1}_{W_g = 0} \cdot \frac{1}{L_{\text{grp}}} \sum_{c_g \in \text{grp } g} \sum_{z \in c_g} \phi_{\widehat{b}(z)}(\tilde{T}_g^{(-c_g)}) \;\Big|\; f\Bigr] \;\le\; \mathbb{E}_{S^{(0..g)}}\bigl[\mathbf{1}_{W_g = 0} \cdot \Psi_g(S^{(0..g)}, f) \;\big|\; f\bigr] + \frac{C_{\text{probe,max}}}{r},$$
     where $\Psi_g(S^{(0..g)}, f) := \frac{1}{L_{\text{grp}}} \sum_{c_g} \sum_{(X,s,t)\in c_g} \sum_{b'} w_{b'}^{(X, s)}(f) \phi_{b'}(\tilde{T}_g^{(-c_g)})$. Holding $f$ fixed, replacing **any** single segment $S_c$ ($c \in \text{groups } 0 \dots g$) changes every $\tilde{T}_g^{(-c_g)}$ at $\le 2 L_{\text{seg,leaves}}$ buckets (Step A), hence changes $\phi_{b'}$ at $\le 256 L_{\text{seg,leaves}}$ buckets, so deterministically
     $$\bigl|\Psi_g(S) - \Psi_g(S^{(c \to c')})\bigr| \;\le\; \Delta_{\text{ES}} \;:=\; 256 L_{\text{seg,leaves}} \cdot C_{\text{probe,max}} \cdot \frac{2 v_{\text{exp}}(1)}{r} \;\approx\; 1.01 \times 10^{-22}.$$
     By the Efron-Stein inequality over the $C_g = (g+1) C_{\text{grp}}$ independent segments and Cauchy-Schwarz:
     $$\mathbb{E}\bigl[\mathbf{1}_{W_g = 0} \Psi_g \;\big|\; f\bigr] \;\le\; \Pr[W_g = 0 \mid f] \cdot \mathbb{E}[\Psi_g \mid f] \;+\; \sqrt{\frac{C_g}{2}} \cdot \Delta_{\text{ES}}, \qquad \sqrt{\frac{C_g}{2}} \Delta_{\text{ES}} \le 7.0 \times 10^{-9}\text{ insts/leaf}.$$
   - *Step D ($f$-Free Bernoulli Chernoff Bound + Exact Slot-0 Overflow + Unconditional $f$-Bad Slack)*: For each fixed $(f, b')$, let $\mathrm{Bad}_f(b')$ be the event that any interval $[b' + m - L, b' + m - 1]$ ($m \in \{0, \dots, 128\}$, $L \in [1, 128]$) is $\mathrm{Heavy}_f(L, \cdot)$, or receives $\ge 2$ leaves from a single segment in $\tilde{T}_g^{(-c_g)}$, or has a maximal full run of length $\ge 128$ ending at $b' + m - 1$. Outside $\mathrm{Bad}_f(b')$, **independent of $f$**, every segment in $\tilde{T}_g^{(-c_g)}$ contributes a Bernoulli($\le q_L^{\text{eff}}$) variable to each interval of length $L$, giving the deterministic $f$-free bound
     $$\bar{c}_{\text{bern}}(g) \;:=\; 8 \min\bigl(1,\; 2 u_{1,g} + p_{\text{s0,ovf}}(g)\bigr) \;+\; 4 p_{\text{full1}}(g) \;+\; 15 e_{\text{extra}}(g),$$
     where $p_{\text{s0,ovf}}(g) = \sum_{L=1}^{14} \min\bigl(\frac{(2L u_{L,g})^{2L+1}}{(2L+1)!},\, a_{L,g}^{2L+1}\bigr) + \text{geom tail}$ bounds Slot-0 overflow from any maximal full run $[b'-L, b'-1]$ having $\ge 2L + 1$ primary leaves, and $p_{\text{full1}}(g), e_{\text{extra}}(g)$ use Lemma 5's exact fixed-right-endpoint intervals $[b'+m-L, b'+m-1]$. Since $\sum_{b'} w_{b'}(f) \le 1$, taking $\mathbb{E}_f[\cdot]$ (and bounding $\Pr[W_g = 0 \mid f] \le 1$ on $\mathrm{Bad}_f(b')$ and $\Delta_{\text{ES}}$) gives:
     $$\mathbb{E}\bigl[\mathbf{1}_{W_g = 0} \cdot C_g^{\text{probe}}\bigr] \;\le\; p_s[g] \cdot L_{\text{grp}} \cdot \bar{c}_{\text{bern}}(g) \;+\; L_{\text{grp}} \cdot \Bigl(C_{\text{probe,max}} \bigl(p_{\text{own,prox}} + p_{\text{own,run}} + p_{\text{bad},f} + \tfrac{1}{r}\bigr) + \sqrt{\tfrac{C_g}{2}} \Delta_{\text{ES}}\Bigr).$$
     Summing the unconditional remainder across all $512$ groups in exact `Fraction` (`math.isqrt` ceiling for $\sqrt{C_g/2}$) adds only **`0.015734` insts/inc** (`ES/LOO slack/inc` in `ledger.py`).

---

## 6. Complete Exact Cost Ledger (All Work Included Once)

Every instruction count below is parsed directly from the cross-assembled translation units (`field_fwd_p256.s`, `bwd_emit_p256.s`, `route_home_p256.s`) by `ledger.py` using pure Python `fractions.Fraction` arithmetic (zero floating point) and cross-checked against dynamic step counts in `a64_sim.py` / `experiment.py`.

### 6.1 Measured Kernel Instruction Counts

| Kernel / Component | Static Hot / Path Count | Static WC / Cold Count | Verification in `a64_sim.py` (`experiment.py`) |
| --- | --- | --- | --- |
| `gfp_mul_p256` / `gfp_sqr_p256` (branchless canonical `[0, p)`) | `115` / `93` | `115` / `93` | Exact constant `115` / `93` steps (incl. `p - 2^128 -> 1 < p`) |
| `gfp_sub_mod_p` / `gfp_shl64_mod_p` | `12` / `32` | `18` / `42` | Exact borrow WC `18` steps; extremal `shl64` exact |
| `gfp_inv_p256` (entry canon `[0, R)->[0, p)` + `255S+13M`) | `26,954` | `27,670` | Constant `26,954` steps ($\le 27{,}670$), lazy `p, p+1, R-1` exact |
| `ychain_batch_p256(B)` (`5B-3` M, `6B` S, `B` Sq, `1` Inv) | — | `27,341 + 843 B` (`1,753,805` at `B=2048`) | Verified exact formula & slope across `B = 1, 4, 64` |
| `yprep_p256` (Mont `yY_mont->yY_std`, $\sigma_1 = \pm 1$) | — | `4,866` | Verified bit-exact & $\le 4{,}866$ incl. `p - 2^128` at $\sigma_1 = -1$ |
| `y_pipe_step_p256` (`10` lines) | — | `52` (+ `7` pro/epi) | Verified 3-node pipeline (`111 = 7 + 2*52` fwd, `90` tail) |
| `fwd_pair_p256` (1 pair = 2 inc) | `155` (+ `28` pro/epi) | `167` (+ `28`) | Exact `183` / `189` steps (1 pair) |
| `bwd_pair_p256` (1 pair = 2 inc) | `843` (+ `29` pro/epi) | `892` (+ `29`) | Verified `<= 921` steps (both $\sigma_1 = \pm 1$) |
| `block_tx_128_p256` (128 recs) | `207` (16x unrolled) | `207` | Measured `204` steps ($\le 207$) |
| `relay1_block_p256` (128 recs) | `992` (8x unrolled) | `992` (+ `17` flush wrap) | Exact `992` steps |
| `home_block_p256` (128 recs) | `872` (8x unrolled, `umulh`) | `8` enter / `4` full / `15` step / `17` verify | Exact `872` hot, `895` on true collision |
| `drain_tx_var_p256` (`0..128` recs) | — | `471` (exact WC at `k=127`) | Verified `k=0,1,5,6,128` with poisoned stale tails (0 stale bytes!) |
| `drain_relay1_var_p256` (`0..128` recs) | — | `1,238` (+ `17` full-flush wrap) | Verified exact `k` relayed with poisoned Hop-2 tail |
| `drain_home_var_p256` (`0..128` recs) | — | `1,114` hot (+ shared cold probe) | Verified 0 duplicate cands on poisoned tail + odd-`k` P-256 recovery |
| `zero_zva_256` (`16 KiB` = 64x 256B) | `130` | `130` | Exact `132` steps (incl. `cbz` + `ret`) |
| `gate_p256` (`T_REJ = 16`) | `10` (no retry) | `130` (exact WC) | Exact `10` (normal), exact `130` (both retry-16 paths) |

### 6.2 Expected Cold-Probe Cost (`row home_cold`)

Applying Sections 5.2 (Lemma 4A expanded cells) and 5.4 across all $G_{\text{grp}} = 512$ groups (slot occupancy fraction $u_g \le 0.4745$ at full run, $\approx 0.13$ at expected stopping time):
- Combining the $p_s[g]$-weighted $f$-free expanded-cell Bernoulli Chernoff bound $\bar{c}_{\text{bern}}(g)$ (including exact Slot-0 overflow $N([b'-L, b'-1]) \ge 2L+1$), the unconditional Efron-Stein / leave-one-segment-out / `Bad_f` slack (`0.015734` insts/inc), and the exact group-by-group tower-property expanded-cell 64-bit `L1` match verify cost (`17` insts) yields **`4.0605` insts/inc**.

### 6.3 Full Opened-Run & Total Work Breakdown (`ledger.py`)

With $E_{\text{inc,open}} = \frac{S_{\max}}{2} \cdot \frac{1}{G_{\text{grp}}} \sum_{g=0}^{G_{\text{grp}}-1} p_s[g]$ ($E_{\text{factor}} \le 0.267913275$):

| Ledger Row | Exact Expected Insts / Inc (Ceil) | Share of $E_{\text{run}}$ | Scope Included |
| --- | ---: | ---: | --- |
| `leaf_hot` | `514.0688` | `91.325%` | `fwd_pair` (`79.500`) + `bwd_pair` (`432.299`) + `gfp_inv` + `y_pipe` + leader `ychain_2048_wc/2048` & `yprep` & re-seed + call glue (`2.270`) |
| `xport_hot` | `36.1719` | `6.426%` | Hop-1 flush + `block_tx_128` + `relay1_block` + Hop-2 flush + `block_tx_128` + `home_block` hot (`2` recs/inc) |
| `home_cold` | `4.0605` | `0.721%` | Section 5.4 expanded-cell Efron-Stein conditional probing (`8` Slot-1 incl. overflow, `4` full, `15` step, `0.0157` ES/LOO slack) + exact group-by-group `17`-inst `L1` verifies |
| `zero_init` | `3.9950` | `0.710%` | Startup 256B `DC ZVA` zeroing of `14.0 EiB` `HH_TABLE` + `HOP1/2_PTRS` init |
| `tbl_build` | `3.1653` | `0.562%` | Per-node 6-window table builds (`28` `tau0` + `56` `c1` + `56` `comb` [win5=43b]) + $(M_{\text{hash}}, A_{\text{hash}}, \sigma_1)$ fold |
| `grp_drain` | `0.9686` | `0.172%` | Count-aware end-of-group partial drain (`2*drain_tx_var_wc + drain_relay1_var_wc + drain_home_var_hot_wc = 3,294` insts/buf across all $2^{36}$ destinations per executed group; zero stale tail!) |
| `cap_tail` | `0.2716` | `0.048%` | Actual-stopping continuation tail $\delta_{\text{fail,det}} \cdot W_{\text{opened,wc}}$ |
| `phase0` | `0.1988` | `0.035%` | Cold Phase-0 pairwise-independent mining (`ychain_2048_wc/2048`, `[a_c]P/[s_c]P`, `z=MontMul(x_mont,2^64)`, 2-hop routing, 8-pass radix sort) + `2^70`-inst deterministic Sidon filter |
| `sync_res` | `0.0000` | `0.000%` | 3 global sub-barriers/group (`768` insts/node/group) + $O(1)$ 2-hop candidate resolution + complete RCB Alg 4/6 verification $[x]P = Q$ |
| **Total $E_{\text{run}}$** | **`562.9005`** | **`100.000%`** | $\log_2(E_{\text{run}}) \le 135.968266$ insts ($\le 126.002482$ units) |

Multiplying by $p_{\text{gate}} \le 0.390008529632944$, adding the strict gate + decode worst case `256` insts, and dividing by $C = 1{,}000$:
$$W_{\text{total}} = \frac{256 + p_{\text{gate}} \cdot E_{\text{run}}}{1{,}000}, \qquad \log_2(W_{\text{total}}) \le \frac{124644059236977887}{1000000000000000} = 124.644059236977887.$$
