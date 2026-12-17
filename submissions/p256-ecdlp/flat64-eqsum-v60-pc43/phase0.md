# Phase-0 Equal-Sum Hexad Mining and Deterministic Sidon Filtering (`flat64-eqsum-v60-pc43`)

## 1. Objective and Parameters

The main phase assigns every $G$-node one Equal-Sum Hexad: six distinct points $X_0, X_1, X_2, X_3, X_4, X_5 \in E(\mathbb{F}_p) \setminus \{O\}$ with known discrete-logarithm representations $X_j = a_j P + b_j Q$ satisfying
$$x(X_0) + x(X_1) \equiv x(X_2) + x(X_3) \equiv x(X_4) + x(X_5) \equiv s \pmod{p}.$$
Across $N_{\mathrm{pools}} = 1{,}024$ disjoint pools of $K_{\mathrm{coh}} = 2{,}048$ hexads each, the main phase requires
$$H_{\mathrm{glob}} = N_{\mathrm{pools}} \cdot K_{\mathrm{coh}} = 2{,}097{,}152$$
hexads ($X_{\mathrm{glob}} = 6 H_{\mathrm{glob}} = 12{,}582{,}912$ points total) satisfying the extended deterministic Sidon property $E_{\mathrm{sidon}}$: no non-trivial signed linear relation $\sum_{\ell} c_\ell X_{i_\ell} = O$ with $\sum_\ell |c_\ell| \le 4$ and $\max_\ell |c_\ell| \le 2$ holds among kept points (concretely, no 2-term relation $X_a \pm X_b = O$ ($a \neq b$), no 3-term relation $X_a \pm X_b \pm X_c = O$ ($a, b, c$ distinct), no repeated-index 3-term arithmetic progression $2 X_a \pm X_b \pm X_c = O$ ($a, b, c$ distinct), and no 4-term relation $X_a \pm X_b \pm X_c \pm X_d = O$ ($a, b, c, d$ distinct)), and every hexad's six $x$-coordinates are pairwise distinct. Note that $2 X_a = O$ is impossible because $r$ is odd prime and $X_a \neq O$, and $2 X_a \pm 2 X_b = O \iff X_a \pm X_b = O$.

Phase 0 executes across the $N_H = 2^{73}$ $H$-nodes with the following exact parameters (all certified in `ledger.py`):

- **Chains per $H$-node:** `P0_CHAINS_PER_H = 80 * 2048 = 163,840` chains per $H$-node, split equally into two independent sides $L_0$ and $L_1$ ($81{,}920$ chains per side per $H$-node).
- **Chain length:** `P0_CHAIN_LEN = 2^20` points per chain, advanced in batches of `P0_BATCH = 2,048` via `ychain_batch_p256` (`1,653,381` instructions per batch).
- **Total points:** $M_{\mathrm{tot}} = N_H \cdot 80 \cdot 2^{31} = 5 \cdot 2^{108}$ points ($M_L = 5 \cdot 2^{107}$ points and $C_{\mathrm{side}} = M_L / 2^{20} = 5 \cdot 2^{87}$ independent chains on each side $L_0, L_1$).
- **Fresh Phase-0 affine map:** $f_0(x) = (M_0 x + A_0) \bmod p$ with $(M_0, A_0) \sim \mathrm{Unif}(\mathbb{F}_p^* \times \mathbb{F}_p)$ drawn via `T_REJ = 16`-attempt `rndr` rejection sampling. Because $M_0 \neq 0$ and $+2 A_0$ cancels across pair sums,
  $$f_0(x_0) + f_0(x_1) \equiv f_0(x_2) + f_0(x_3) \equiv f_0(x_4) + f_0(x_5) \pmod{p} \iff x_0 + x_1 \equiv x_2 + x_3 \equiv x_4 + x_5 \pmod{p}.$$
  Evaluating $f_0(x)$ requires one `gfp_mul_p256` (`107` insns) plus one `fe_add_ct` (`23` insns) = `130` instructions per point, fully covered inside the `500` instructions/point Phase-0 local scalar budget (`p0_per_pt_insns`). Section 5 specifies the complete charged implementation of every Phase-0 record, scan, match, emission and gather operation and shows each budget covers its specified work with explicit instruction-equivalent ceilings.
- **Stage-A modulus:** $B_{\mathrm{low}} = 2^{113}$ (`P0_LOW_BITS = 113`, nominal load $\lambda = M_L / B_{\mathrm{low}} = 5 / 64 = 0.078125$).
- **Stage-B disjoint residue space:** Write $p = q_p B_{\mathrm{low}} + r_p$ with $q_p = \lfloor p / 2^{113} \rfloor$ and $r_p = p \bmod 2^{113} = 2^{96} - 1 \neq 0$. Because $0 < r_p < B_{\mathrm{low}}$, non-wrapping sums ($w = 0$, $s = m B_{\mathrm{low}}$ for $0 \le m \le q_p$) and wrapping sums ($w = 1$, $s = j B_{\mathrm{low}} + (B_{\mathrm{low}} - r_p)$ for $0 \le j \le q_p - 1$) are strictly disjoint mod $B_{\mathrm{low}}$, forming a space $\mathcal{S}$ of exact size $|\mathcal{S}| = 2 q_p + 1$.
- **Buffers and slack:** `P0_RECV_CAP = 2^45` entries per $H$-node (`PHASE0_BUF`, `2 PiB`), `P0_K_BLOCKS = 128`, `P0_SID_SLACK = 2^19`, `P0_RECV_SLACK = 2^18`, `P0_TAKE = H_glob + P0_SID_SLACK = 2,621,440`.

## 2. Chain Distribution and Strictly 2-Wise Uniformity

Each chain $c$ draws fresh independent scalars $(a_c, b_c, s_c) \in \mathbb{Z}_r^2 \times \mathbb{Z}_r^*$ via `T_REJ = 16`-attempt rejection sampling (`mrs Xd, rndr`, canonical fallback `1` on all-reject, failure probability bounded globally in `delta_p0_rej`). Its $k$-th point is $Z_{c,k} = (a_c + k s_c) P + b_c Q$ ($0 \le k < 2^{20}$). Because $P$ generates $E(\mathbb{F}_p)$ of prime order $r$:

1. Points on distinct chains are mutually independent and uniform on $E(\mathbb{F}_p)$.
2. Any two distinct points $Z_{c, k_1}, Z_{c, k_2}$ ($k_1 \neq k_2$) on the same chain are jointly uniform over $\{(U, V) \in E(\mathbb{F}_p)^2 : U \neq V\}$, giving joint probability at most $r_{\mathrm{pair}} = r / (r - 1)$ times the independent product bound.

No 3-wise same-chain assumption and no Weil character sum are used anywhere in the proof.

## 3. Two-Stage 3-Collision Protocol and Deterministic Sidon Filter

- **Stage A (Low-113-bit exact-(1,1) matching):** Each $H$-node routes $X_a \in L_0$ by $h_A(X_a) := f_0(x(X_a)) \bmod 2^{113}$ and $X_b \in L_1$ by $h_A(X_b) := (-f_0(x(X_b))) \bmod 2^{113}$ to the $H$-node indexed by the low 73 bits (40-bit local key). Each Stage-A bin $u \in [0, 2^{113})$ emits a pair $(X_a, X_b)$ iff bin $u$ receives **exactly one** point from $L_0$ and **exactly one** point from $L_1$. All emitted Stage-A pairs are therefore deterministically endpoint-disjoint.
- **Stage B (Exact-size-3 matching on $\mathcal{S}$):** Each Stage-A pair $e = (X_a, X_b)$ computes its exact field sum $s(e) = (f_0(x(X_a)) + f_0(x(X_b))) \bmod p \in \mathcal{S}$ and routes by the low 73 bits of $s_{\mathrm{top}}(e) = \lfloor s(e) / 2^{113} \rfloor$ (keeping the exact residue $s(e)$ including wrap bit $w \in \{0, 1\}$ as local key). Each Stage-B bin $s \in \mathcal{S}$ emits a hexad iff it receives **exactly three** pairs whose six $x$-coordinates are pairwise distinct.
- **Deterministic 2-pass Sidon filter:** The first `P0_TAKE = 2,621,440` surviving hexads are gathered to node $(0, 0)$, giving $N = 6 \cdot \mathrm{P0\_TAKE} = 15{,}728{,}640$ points. The filter builds the sorted pair-sum table $\{X_a \pm X_b : a < b\}$ over **all** point pairs (the relations are cross-hexad): $\binom{N}{2} = 123{,}695{,}050{,}260{,}480 \approx 2^{46.81}$ unordered pairs, i.e. $247{,}390{,}100{,}520{,}960 \approx 2^{47.81}$ signed entries. Each entry is a 32-byte field-element sum plus a 6-byte pair identifier (`38` B), totalling $9{,}400{,}823{,}819{,}796{,}480 \approx 2^{53.06}$ B — this **exceeds the entire `2^{53}`-B `CAND_BUF`**, so the table is materialized as a flat array inside node $(0,0)$'s idle `HH_TABLE` region (`2^{63}` B, `machine.md` Section 3.2; unused during Phase 0, `981x` headroom) and is re-zeroed by `DC ZVA` ($\le 2^{53}$ insns at $(0,0)$) after the filter and before the home phase writes buckets into it. Entry generation ($\le 2^{53}$), a comparison/merge sort of the $2^{47.81}$ entries ($\le 2^{55}$), and a single linear scan plus merges against sorted $\{X_c\}$, $\{2 X_a\}$ and the table itself deterministically detect and remove one hexad from every 2-term ($X_a \pm X_b = O$), distinct 3-term ($X_a \pm X_b = \pm X_c$), repeated-index 3-term ($X_b \pm X_c = \pm 2 X_a$), and distinct 4-term ($X_a \pm X_b = \pm(X_c \pm X_d)$) relation; total deterministic filter cost including the re-zero is `<= 2^{56} << P0_SID_FILTER_WC = 2^{66}`. Whenever at least `H_glob = 2,097,152` hexads survive, extended $E_{\mathrm{sidon}}$ holds deterministically for the entire main phase. The post-filter representation resolution that turns the surviving hexads' origin records into the known representations $X_j = a_j P + b_j Q$ delivered to the $G$-nodes is specified and charged in Section 5.8.

## 4. Zero-Weil-Sum Unconditional Proofs (`ledger.py:191-347`)

### Lemma P1 (2-Wise Concentration of $f_0$ Across $K = 128$ Coarse Blocks)

Partition $[0, K W_{\mathrm{blk}})$ into $K = 128$ blocks of width $W_{\mathrm{blk}} = q_{\mathrm{blk}} B_{\mathrm{low}}$ where $q_{\mathrm{blk}} = \lfloor q_p / K \rfloor$, leaving top strip $R_{\mathrm{top}} = [K W_{\mathrm{blk}}, p)$ of width $< (K + 1) B_{\mathrm{low}}$. For any subset $S \subset \mathbb{F}_p$, $N(S, f_0) := |\{X \in E(\mathbb{F}_p) \setminus \{O\} : f_0(x(X)) \in S\}|$ has mean $\mu(S) = (r - 1)|S|/p$ and pairwise variance $\mathrm{Var}_{f_0}(N(S, f_0)) \le 2 \mu(S)$ (same-$x$ lifts contribute factor $\le 2$; distinct $x \neq x'$ have strictly negative covariance $|S|(|S|-1)/(p(p-1)) < (|S|/p)^2$).

Set $\varepsilon_0 = 2^{-20}$ and $\eta_0 = 2^{-40}$. Call a Stage-A bin $u \in [0, B_{\mathrm{low}})$ *good* ($u \in G_{\mathrm{bin}}(f_0)$) if both $u$ and $u' = (-u) \bmod B_{\mathrm{low}}$ have full-bin counts $N_u, N_{u'}$ and all $K$ block-cell counts $N_{t, u}, N_{t, u'}$ ($0 \le t < K$, exact size $q_{\mathrm{blk}}$) within $1 \pm \varepsilon_0$ of their means. Define $G_{f_0}$ as the event that $|G_{\mathrm{bin}}(f_0)| \ge (1 - \eta_0) B_{\mathrm{low}}$ and all $K$ coarse prefixes $[0, (t+1) W_{\mathrm{blk}})$ and $K$ coarse suffixes $[t W_{\mathrm{blk}}, p)$ lie within $1 \pm \varepsilon_0$ of their means. By Chebyshev and Markov over $u$,
$$\Pr[\neg G_{f_0}] \;\le\; \delta_{\mathrm{p0}, f_0} = \frac{4}{\eta_0 \varepsilon_0^2 \mu_{u,\min}} + \frac{4 K}{\eta_0 \varepsilon_0^2 \mu_{t,u}} + \frac{4 K}{\varepsilon_0^2 \mu_{I,\min}} \;\le\; 7.1059 \times 10^{-15}.$$
Fix any $f_0 \in G_{f_0}$ for Lemmas P2 through P4 below.

### Lemma P2 (Unconditional Expected Hexad Count via Exact Closed-Form Holder Bound)

Let $\mathcal{T}$ be the set of unordered triples of pairs $\tau = \{(a_1, b_1), (a_2, b_2), (a_3, b_3)\}$ lying on **6 distinct chains** (3 distinct $L_0$-chains, 3 distinct $L_1$-chains; $|\mathcal{T}| = \big(C_{\mathrm{side}}(C_{\mathrm{side}}-1)(C_{\mathrm{side}}-2) L_0^3\big)^2 / 6$). Define $I_\tau = 1$ iff: ($E_\tau$) all 3 pairs land in 3 distinct good bins $u_1, u_2, u_3 \in G_{\mathrm{bin}}(f_0)$, share a common exact sum $s \in \mathcal{S}$, and have 6 distinct $x$-coordinates; ($A_\tau$) no other point in the cluster lands in $\{u_1, u_2, u_3\}$ on $L_0$ or $\{u'_1, u'_2, u'_3\}$ on $L_1$; and ($B_\tau$) no other pair $(a_4, b_4)$ hits exact sum $s$. Every hexad counted by $H_{\mathrm{good}} := \sum_{\tau \in \mathcal{T}} I_\tau$ is emitted by Stage B without conditioning on Stage A.

1. **Lower bound on $\sum_{s \in \mathcal{S}} (p_s^{\mathrm{good}})^3$ (zero Weil sums):** For an i.i.d. uniform pair $(a, b)$, let $p_s^{\mathrm{good}} := \Pr[h_A(a) = h_A(b) \in G_{\mathrm{bin}}(f_0) \wedge (f_0(x_a) + f_0(x_b)) \bmod p = s]$. Define the non-negative rational weight $w(s) := (m / q_p)^2$ for $s = m B_{\mathrm{low}}$ ($w = 0$) and $w(s) := ((q_p - j) / q_p)^2$ for $s = j B_{\mathrm{low}} + (B_{\mathrm{low}} - r_p)$ ($w = 1$). Then $w(s)^{3/2}$ sums in exact closed form to
   $$\sum_{s \in \mathcal{S}} w(s)^{3/2} = \frac{1}{q_p^3}\left(\sum_{m=0}^{q_p} m^3 + \sum_{j=0}^{q_p - 1} (q_p - j)^3\right) = \frac{(q_p + 1)^2}{2 q_p}.$$
   By Holder's inequality ($\sum p_s w(s) \le (\sum p_s^3)^{1/3}(\sum w(s)^{3/2})^{2/3}$), summing the guaranteed minimum weight over all coarse block pairs $(a_t, b_t) \in \{0, \dots, K-1\}^2$ with $a_t + b_t \le K - 2$ ($w = 0$) or $a_t + b_t \ge K + 1$ ($w = 1$) gives `E_w_lb` and $\sum_s (p_s^{\mathrm{good}})^3 \ge (\mathrm{E\_w\_lb})^3 / (\sum w^{3/2})^2$. Subtracting the exact same-bin diagonal (`diag_bin`) and same-$x$ diagonal (`diag_x`) yields `sum_p3_lb`.
2. **Upper bound on $\sum_{s \in \mathcal{S}} (p_s^{\mathrm{good}})^3$ (pure 2-lift bound):** For any block pair $(a_t, b_t)$ with $a_t + b_t \le K - 2$ ($w = 0$), every pair summing to $s$ has $X_1$ in the coarse prefix $[0, (a_t + b_t + 2) W_{\mathrm{blk}})$, and fixing $X_1$ leaves at most 2 curve lifts for $X_2$; symmetrically for $a_t + b_t \ge K + 1$ ($w = 1$), $X_1$ lies in the coarse suffix $[(a_t + b_t - K - 1) W_{\mathrm{blk}}, p)$; for $a_t + b_t \in \{K - 1, K\}$, $p_s^{\mathrm{good}} \le 2 / r$. Summing $(p_{\mathrm{cap}}(a_t + b_t))^2$ across all $(a_t, b_t)$ plus the deterministic 2-lift bound on $R_{\mathrm{top}}$ ($\le K$ field elements per bin) gives `sum_p3_ub`.
3. **Unconditional isolation factor $p_{AB}^{\mathrm{lb}}$:** Conditioned on the 6 i.i.d. points of $\tau$ satisfying $E_\tau$, the other $2(C_{\mathrm{side}} - 3)$ chains are mutually independent of $\tau$. Each external chain hits $\{u_1, u_2, u_3\}$ with probability $\le x_{c,\mathrm{ub}} = 3 L_0 q_u^{\mathrm{ub}}$ (Markov) and $\ge x_{c,\mathrm{lb}} = 3 L_0 q_u^{\mathrm{lb}} - \frac{9}{2} L_0^2 r_{\mathrm{pair}} (q_u^{\mathrm{ub}})^2$ (2-wise Bonferroni-2). Using $(1 - x)^m \ge \exp(-m x / (1 - x))$ and $(1 - x)^m \le e^{-m x}$ in exact `Fraction` arithmetic gives $p_{A,\mathrm{ext}}^{\mathrm{lb}}$ and $p_{A,\mathrm{ext}}^{\mathrm{ub}}$. Subtracting the union bounds for same-6-chain Stage-A/B hits (`p_same6_A`, `p_same6_B`) and external Stage-B hits (`p_ext_B = 2 M_L^2 / r`) yields `mu_hex_lb = n_tau * sum_p3_lb * p_AB_lb >= 91,262,785.0` (versus target `p0_target = P0_TAKE + P0_RECV_SLACK + 2 = 2,883,586`, a `31.6x` margin).

### Lemma P3 (Opposite-Sign Efron-Stein Variance and Receive-Cap Chebyshev)

1. **Hexad count concentration (`delta_p0_count`):** Write $H_{\mathrm{good}}$ as a function of the $2 C_{\mathrm{side}}$ mutually independent chains. Deleting a single chain $c$ gives $H_{\mathrm{good}} - H_{\mathrm{good}}^{(-c)} = D_c - C_{A,c} - C_{B,c}$ with $D_c, C_{A,c}, C_{B,c} \ge 0$, where $D_c$ counts destroyed hexads using $c$, $C_{A,c}$ counts hexads unblocked in Stage A by deleting $c$, and $C_{B,c}$ counts hexads unblocked in Stage B by deleting $c$. Because $D_c \ge 0$ and $C_{A,c} + C_{B,c} \ge 0$, $(D_c - (C_{A,c} + C_{B,c}))^2 \le D_c^2 + 2 C_{A,c}^2 + 2 C_{B,c}^2$, so Efron-Stein yields
   $$\mathrm{Var}(H_{\mathrm{good}}) \;\le\; \sum_{c=1}^{2 C_{\mathrm{side}}} \left(\mathbb{E}[D_c^2] + 2 \mathbb{E}[C_{A,c}^2] + 2 \mathbb{E}[C_{B,c}^2]\right).$$
   - In $\sum_c \mathbb{E}[D_c^2]$: diagonal $\tau_1 = \tau_2$ gives $6 \mathbb{E}[H_{\mathrm{good}}] \le 6 \mu_{\mathrm{hex}}^{\mathrm{ub}}$; off-diagonal $\tau_1 \neq \tau_2$ are deterministically point-disjoint and touch at most 2 points on every chain (strictly 2-wise), contributing at most `p0_chain_share_ub = (18 L_0 / M_L) * r_pair^6 * mu_raw_ub^2 <= 1.1525e-08`.
   - In $\sum_c \mathbb{E}[C_{A,c}^2]$: for any single point $z \in Z_c$, the case $(\tau_1 \neq \tau_2, z_1 = z_2)$ is **deterministically empty**, because both $\tau_1, \tau_2$ would share the exact-(1,1) Stage-A bin $h_A(z)$ in $H^{(-c)}_{\mathrm{good}}$, hence share its unique Stage-A pair and exact-size-3 Stage-B bin, forcing $\tau_1 = \tau_2$. The remaining diagonal ($\tau_1 = \tau_2, z_1 = z_2$) contributes $6 \lambda_{\mathrm{ub}} \mu_{\mathrm{hex}}^{(-c),\mathrm{ub}}$, and the off-diagonal ($z_1 \neq z_2$ on chain $c$, strictly 2-wise) contributes $< 10^{-8}$.
   - In $\sum_c \mathbb{E}[C_{B,c}^2]$: write $C_{B,c} = \sum_{\tau : c \notin \mathrm{ch}(\tau)} Y_{c,\tau}$, where $Y_{c,\tau} \in \{0, 1\}$ indicates that $\tau$ satisfies $E_\tau \wedge A_\tau^{(-c)} \wedge B_\tau^{(-c)}$ and fails raw-pair $B_\tau$ via some point $z \in Z_c$ and opposite-side point $w \in L_{\mathrm{opp}}$ with $f_0(x_z) + f_0(x_w) \equiv s(\tau) \pmod{p}$. Expanding $C_{B,c}^2 = \sum_{\tau} Y_{c,\tau} + \sum_{\tau_1 \neq \tau_2} Y_{c,\tau_1} Y_{c,\tau_2}$ yields three exhaustive cases (with zero Stage-A uniqueness assumption and zero 3-wise chain assumption):
     1. *Diagonal ($\tau_1 = \tau_2$, using $Y_{c,\tau}^2 = Y_{c,\tau}$):* Conditioning on all chains $\neq c$ fixes $(\tau, s(\tau), w)$ deterministically (since $w \in L_{\mathrm{opp}}$ lies on the opposite side from $c$), so $z \in Z_c$ hits $s(\tau) - f_0(x_w)$ with probability $\le 2 / r$. Summing over $2 M_L$ choices of $z$ and $M_L$ choices of $w$ gives at most $(4 M_L^2 / r) \mu_{\mathrm{raw}}^{\mathrm{ub}}$.
     2. *Off-diagonal with distinct blocking points ($z_1 \neq z_2 \in Z_c$, $\tau_1 \neq \tau_2$):* Conditioning on all chains $\neq c$ fixes $(\tau_1, \tau_2, s_1, s_2, w_1, w_2)$ deterministically. Because $A_{\tau_1}^{(-c)} \wedge A_{\tau_2}^{(-c)}$ forces $\tau_1, \tau_2$ to be point-disjoint (at most 2 points per chain across $\tau_1 \cup \tau_2$), strictly 2-wise uniformity on chain $c$ ($z_1 \neq z_2$) and on the at most 6 shared chains of $\tau_1, \tau_2$ bounds this term by $(8 C_{\mathrm{side}} L_0^2 M_L^2 / r^2) r_{\mathrm{pair}} (\mu_{\mathrm{raw}}^{\mathrm{ub}} + r_{\mathrm{pair}}^6 (\mu_{\mathrm{raw}}^{\mathrm{ub}})^2)$.
     3. *Off-diagonal with shared blocking point ($z_1 = z_2 = z \in Z_c$, $\tau_1 \neq \tau_2$, `E_CB2_shared_z`):* Because $\tau_1 \neq \tau_2$ are both unblocked in $H_{\mathrm{good}}^{(-c)}$, $A_{\tau_1}^{(-c)} \wedge B_{\tau_1}^{(-c)} \wedge A_{\tau_2}^{(-c)} \wedge B_{\tau_2}^{(-c)}$ forces $\tau_1, \tau_2$ to be point-disjoint and to have strictly distinct sums $s_1 \neq s_2$. Therefore the single point $z$ forming raw pairs $(z, w_1)$ at $s_1$ and $(z, w_2)$ at $s_2$ forces $w_1 \neq w_2$ and $f_0(x_{w_2}) - f_0(x_{w_1}) \equiv s_2 - s_1 \not\equiv 0 \pmod{p}$, while independently $z \in Z_c$ satisfies $f_0(x_z) \equiv s_1 - f_0(x_{w_1}) \pmod{p}$ (factor $\le 4 M_L / r$ summing over all $2 M_L$ choices of $z$). Split by whether $w_1, w_2$ lie on chains of $\tau_1 \cup \tau_2$:
        - *Subcase (a) (at least one of $w_1, w_2$, say $w_2$, lies on a chain $c_2 \notin \mathrm{ch}(\tau_1) \cup \mathrm{ch}(\tau_2)$, symmetry factor `2`):* Conditioning on all chains except $c$ and $c_2$ fixes $(\tau_1, \tau_2, s_1, s_2)$ (and $w_1$ if $w_1 \notin Z_{c_2}$); strictly 2-wise uniformity on $c_2$ (if $w_1 \in Z_{c_2}$) or independence (if $w_1 \notin Z_{c_2}$) bounds $\Pr[f_0(x_{w_2}) - f_0(x_{w_1}) \equiv s_2 - s_1] \le 2 r_{\mathrm{pair}} / r$, contributing at most $(16 M_L^3 / r^2) r_{\mathrm{pair}}^7 (\mu_{\mathrm{raw}}^{\mathrm{ub}})^2 < 10^{-37}$.
        - *Subcase (b) (both $w_1$ and $w_2$ lie on the at most `6` opposite-side chains of $\tau_1 \cup \tau_2$):* There are at most $(6 L_0)^2 = 36 L_0^2$ ordered pairs $(w_1, w_2)$ on those chains. Dropping the difference event $f_0(x_{w_2}) - f_0(x_{w_1}) \equiv s_2 - s_1$ completely (probability $\le 1$) and keeping only $E_{\tau_1} \wedge E_{\tau_2} \wedge (f_0(x_z) \equiv s_1 - f_0(x_{w_1}))$ uses zero 3-wise assumption and contributes at most $(4 M_L / r) \cdot 36 L_0^2 \cdot r_{\mathrm{pair}}^6 (\mu_{\mathrm{raw}}^{\mathrm{ub}})^2 = (144 M_L L_0^2 / r) r_{\mathrm{pair}}^6 (\mu_{\mathrm{raw}}^{\mathrm{ub}})^2 < 10^{-13}$.
     Summing all three cases in `ledger.py` keeps `delta_p0_count <= 3.9121e-07` unchanged to 12+ digits.
2. **Stage-A and Stage-B receive caps (`delta_p0_recv_loss`):** Fixing a hexad $\tau$'s 6 chains reserves `6 * P0_CHAIN_LEN` slots at each of its 6 Stage-A nodes and its Stage-B node (since each point forms at most one exact-(1,1) Stage-A pair). The remaining $2 C_{\mathrm{side}} - 6$ independent chains have Stage-A per-node load mean `p0_node_mean` and 2-wise variance `p0_node_var`, and Stage-B per-node load mean `p0_B_mean = M_L^2 * q_B_node_ub` with non-circular opposite-sign Efron-Stein variance `p0_B_var = p0_B_var_D + p0_B_var_C` (using the unconditioned second moment $\le 2 (\mathrm{p0\_B\_mean})^2 + \mathrm{p0\_B\_mean}$ in $C^B_c$). Chebyshev + Markov over `P0_RECV_SLACK` gives `delta_p0_recv_loss <= 4.6948e-12`.

### Lemma P4 (Unconditioned Full-Pool Sidon Bound: Olejnik Modes 1 & 2)

Rather than conditioning on the `P0_TAKE` post-selected hexads, we bound bad Sidon relations across **all** Stage-B hexads in the entire $M_{\mathrm{tot}}$-point pool, explicitly including the at most $\eta_0 B_{\mathrm{low}}$ bad Stage-A bins via the all-bin upper bound `sum_p3_all_ub` and `mu_all_raw_ub = (M_L^6 / 6) * sum_p3_all_ub`:

1. **Chain-disjointness of all full-pool hexads:** Any full-pool hexad repeating a chain falls into one of four cases (at most 2 points per chain bounded using `mu_all_raw_ub`, or 3 points on one chain with 3, 2, or 1 distinct opposite-side chains; the `(3, 3)` case drops the 3rd pair to remain strictly 2-wise). Summing gives `delta_p0_samechain_hex <= 5.4608e-18`. The probability that any two 6-distinct-chain full-pool hexads (across all good and bad Stage-A bins) share a chain is at most `p0_chain_share_ub = (18 L_0 / M_L) * r_pair^6 * mu_all_raw_ub^2 <= 1.1525e-08`.
2. **All $h \in \{1, 2, 3, 4\}$-hexad Sidon relations (distinct and repeated-index 3-term) on $6 h$ i.i.d. uniform points:** Off the two events above, every non-trivial distinct-index $m$-term relation ($m \in \{2, 3, 4\}$) or repeated-index 3-term progression ($2 X_a + \varepsilon_1 X_b + \varepsilon_2 X_c = O$, $a, b, c$ distinct) touching $h$ distinct hexads uses $6 h$ mutually independent uniform points on $E(\mathbb{F}_p)$ (with all 6 $x$-coordinates distinct inside each hexad, making $m = 2$ inside $h = 1$ impossible), with the expected count of the $h - 1$ conditioned hexads bounded across all bins by `mu_all_raw_ub`:
   - **$h = 4$, $h = 3$, and $h = 2$ Subcase 2a (some hexad contributes 1 point $Z^*$):** Conditioning on the other $h - 1$ hexads uniquely fixes $Z^*$ (prob $1/r$, including when $Z^* = X_a$ in $2 X_a + \varepsilon_1 X_b + \varepsilon_2 X_c = O$ because $2$ is invertible mod odd prime $r$); its Stage-A partner hits mod $B_{\mathrm{low}}$ with prob $\le q_{\mathrm{bin,abs}} = 2(q_p + 1)/r$ (fixing $s$), and the other two pairs hit $s$ with prob $\le (2/r)^2$, giving `hex_1pt_fixed = (M_L^6 / 6) * q_bin_abs * (4 / r^3)`. For repeated-index 3-term progressions, $h = 3$ has `4 * 3 * 6^3` role/point/sign choices (`E_sid_rep3_h3`) and $h = 2$ has at most `4 * 3 * 30 * 6` choices (`E_sid_rep3_h2`).
   - **$h = 2$ Subcase 2b ($m = 4$, partition $(2, 2)$) and $h = 1$ (distinct $m \in \{3, 4\}$):** Whenever a pair $(a_1, b_1)$ contributes both endpoints to a relation $a_1 + \varepsilon b_1 = W \neq O$ ($W \neq O$ since the other points have distinct $x$-coordinates) and satisfies $f_0(x(a_1)) + f_0(x(b_1)) = s$, $a_1$ satisfies $h_W(a_1) := x(a_1) + x(W - a_1) = M_0^{-1}(s - 2 A_0)$. Because $W \neq O$, $h_W : E \to \mathbb{P}^1$ has exact pole divisor $2(O) + 2(W)$ of **degree `4`**, giving at most `4` solutions $a_1$ (each uniquely fixing $b_1$), prob $\le 4/r^2$, and `hex_deg4_2pt = (M_L^6 / 6) * q_bin_abs * (8 / r^3)` (also dominating $h = 2$ Subcase 2b(i) and $h = 1$ Subcase 1a; verified exhaustively on $E/\mathbb{F}_{101}$, $r = 109$ in `experiment.py`).
   - **$h = 1$ repeated-index 3-term ($2 X_a + \varepsilon_1 X_b + \varepsilon_2 X_c = O$ inside one hexad, `4 * 3 * 20` choices, `E_sid_rep3_h1`):** If $\{X_a, X_b, X_c\}$ lie in 3 distinct Stage-A pairs, conditioning on 2 pairs fixes the 3rd point (`hex_1pt_fixed`). If $\{X_b, X_c\}$ form one Stage-A pair, $X_b \pm X_c = \pm 2 X_a \neq O$ yields degree-4 $h_W$ (`hex_deg4_2pt`). If $\{X_a, X_b\}$ form one Stage-A pair $(a_1, b_1)$, then $b_1 = -\varepsilon_1(\varepsilon_2 X_c + 2 a_1)$ and $a_1$ satisfies $g_W(a_1) := x(a_1) + x(W + 2 a_1) = M_0^{-1}(s - 2 A_0)$ with $W = \varepsilon_2 X_c \neq O$. Over $\overline{\mathbb{F}_p}$ ($\mathrm{char}\,\mathbb{F}_p > 2$), $[2]^{-1}(-W)$ consists of 4 distinct nonzero points $P_1, P_2, P_3, P_4 \neq O$, so $g_W : E \to \mathbb{P}^1$ has disjoint poles with exact pole divisor $2(O) + 2(P_1) + 2(P_2) + 2(P_3) + 2(P_4)$ of **degree `10`**, giving at most `10` solutions $a_1 \in E(\mathbb{F}_p)$ (each fixing $b_1$), prob $\le 10/r^2$, and `hex_deg10_2pt = (M_L^6 / 6) * q_bin_abs * (20 / r^3)` (strictly dominating all three $h = 1$ subcases; verified exhaustively on $E/\mathbb{F}_{101}$, $r = 109$ in `experiment.py`).
3. Because removing one hexad breaks each bad relation (conservatively charging `4` removals per relation), Markov over `P0_SID_SLACK` yields `delta_p0_sidon = delta_p0_samechain_hex + p0_chain_share_ub + 4 * E_sidon_bad_full / P0_SID_SLACK <= 1.1525e-08` (the `E_sid_rep3` contribution is `< 10^{-50}`, leaving `delta_p0_sidon` unchanged to 12+ digits).

| Quantity | Certified Bound (`ledger.py`) |
|---|---|
| Lower bound on expected surviving hexads $\mu_{\mathrm{hex}}^{\mathrm{lb}}$ | `>= 91,262,785.0` (target `2,883,586`, `31.6x` margin) |
| Affine-map $f_0$ concentration `delta_p0_f0` | `<= 7.1059e-15` |
| Unconditional Efron-Stein count failure `delta_p0_count` | `<= 3.9121e-07` |
| Repeated-chain hexad exclusion `delta_p0_samechain_hex` | `<= 5.4608e-18` |
| Pairwise hexad chain-sharing exclusion `p0_chain_share_ub` | `<= 1.1525e-08` |
| Stage-A/B `P0_RECV_CAP = 2^45` overflow loss `delta_p0_recv_loss` | `<= 4.6948e-12` |
| Full-pool unconditioned Sidon failure `delta_p0_sidon` | `<= 1.1525e-08` |
| Total Phase-0 failure probability `delta_phase0` | `<= 4.0273e-07` |
| Total Phase-0 work (`row_phase0 / E_inc_open`) | `<= 0.1750` instructions per $X$-incidence (`0.039%` of run) |

## 5. Charged Implementation: Records, Arrival Accounting, Stage-A/B Scans, and Work Coverage

This section specifies the resource-bounded realization of the Section 3 protocol: the
local data structures, the collision and overflow handling, the bounded processing
algorithms, and the instruction-equivalent cost calculation showing that every charged
Phase-0 budget covers the specified work. The specification is analytical; it adds no
experiment and changes no `ledger.py` quantity. Instruction prices are the package's own
kernel prices (`gfp_mul_p256` = `107`, `fe_add_ct` = `23`, one `ld64b`/`st64b` = `1`,
per `machine.md` Section 1); all bounds are deterministic per-record ceilings, so the
every-path work bounds (`W_opened_wc`, `row_phase0`) are established without reference
to the instance distribution. The distribution enters only through the failure terms of
Section 4 and the expected Stage-A pair-count bound `mu_pair_ub` that `ledger.py`
charges for expected-work billing; the every-path emission bound itself uses the
deterministic count `P0_M_SIDE` (Section 5.3), not `mu_pair_ub`.

### 5.1 Record formats and buffers

Each H-node owns the `PHASE0_BUF` region (`2^45` slots x `64` B = `2.000 PiB` at
`0xB000_0000_0000_0000`, `machine.md` Section 3.2) and one monotonic arrival counter
per stream. Four record layouts are specified; every field total is exact and each
layout is validated against its slot capacity. Bit fields are bit-packed across byte
boundaries; byte ranges below are the enclosing storage spans.

- **Point record (1 slot, `512` bits).** Bits `0..255`: the field element
  $f_0(x(Z))$ produced at chain time (Section 1, `130` insns, charged per generated
  point). Bits `256..367`: the **origin record**, `112` bits: the 73-bit originating
  $H$-node id (36-bit row + 37-bit column, the generating node's own coordinates),
  the 18-bit local chain id ($< 2^{18}$ since `P0_CHAINS_PER_H = 163,840 < 2^{18}$),
  the 20-bit position $k < 2^{20}$, and the 1-bit side. Bits `368..383`: the arrival
  serial and validity flag (`16` bits). Bits `384..511`: zero padding. Used total
  `384 <= 512` bits. The origin record is written by the generating $H$-node at
  generation time and travels with the record through Stage-A transport; it is the
  identity that reconnects every stored point to its exact representation in the
  Section 5.8 buffer. The
  Stage-A grouping key is *not* stored: it is re-derived at scan time from the stored
  $f_0$ value in `3` insns (mask to `113` bits with the side sign, shift right `73`).
- **Pair record (1 slot, `512` bits).** Bits `0..70`: the Stage-B bin key (`71` bits:
  the top `70` bits of $s_{\mathrm{top}} = \lfloor s(e)/2^{113} \rfloor$ above the `73`
  node bits, plus the wrap bit $w$). Bits `71..143`: the 73-bit emitting $H$-node id
  (the Stage-A node whose `PHASE0_BUF` holds both endpoint point records). Bits
  `144..188` and `189..233`: the two 45-bit `PHASE0_BUF` slot indices locating the
  $X_a$ and $X_b$ point records at that node. Bits `234..249`: arrival serial and
  flags (`16` bits). Bits `250..511`: zero padding. Used total
  `71 + 73 + 45 + 45 + 16 = 250 <= 512` bits. The exact field sum $s(e)$ is not
  stored: within one Stage-B node it is reconstructible from the bin key (top `70`
  bits of $s_{\mathrm{top}}$), the node's own id (bottom `73` bits of $s_{\mathrm{top}}$)
  and the wrap bit, as stated in Section 5.3; the $x$-coordinates of both endpoints are
  recovered at hexad assembly from the fetched point records (Section 5.4), so no
  coordinate is stored in the pair record.
- **Hexad record (5 slots, `320` B = `2560` bits; the Phase-0 internal gather format).**
  Bits `0..1535`: the six pairwise-distinct $x$-coordinates $x(X_j)$ (`6 x 256` bits).
  Bits `1536..2207`: the six origin records (`6 x 112` bits), copied verbatim from the
  fetched point records at assembly time. Bits `2208..2303`: serial and flags (`96`
  bits). Bits `2304..2559`: zero padding. Used total
  `1536 + 672 + 96 = 2304 <= 2560` bits. No sum is stored: the Stage-B bin key fixes
  the common $f_0$-coordinate sum $s(e)$ of the three pairs, and the true common sum
  $s = (x_0 + x_1) \bmod p$ is recovered from the stored $x$-coordinates at resolution
  (Section 5.8), which is the coordinate system `proof.md` Section 2 consumes.
- **Delivery record (10 slots, `640` B = `5120` bits; the post-resolution format sent
  to a $G$-node).** Bits `0..1535`: the six $x$-coordinates. Bits `1536..4607`: the six
  exact discrete-logarithm representations $(a_j, b_j)$ (`6 x 2 x 256` bits; each $a_j,
  b_j \in [0, r)$ as four little-endian 64-bit limbs, canonical modulo the **group
  order** $r$ and produced by the representation buffer of Section 5.8 — never by the
  mod-$p$ field kernels). Bits `4608..4863`: the true common sum
  $s = (x_0 + x_1) \bmod p = (x_2 + x_3) = (x_4 + x_5) \pmod p$. Bits `4864..5119`:
  serial and flags (`256` bits). Used total `1536 + 3072 + 256 + 256 = 5120` bits,
  exactly `640` B. The delivery record carries the known representations
  $X_j = a_j P + b_j Q$ and the true sum $s$ required by `proof.md` Sections 2 and 6
  (Round R2 packing and Round R4 extraction); the origin records are consumed by
  resolution and do not travel further.

The (key, slot) sort pairs used by the scans are `16` B each (41- or 71-bit key in the
high bits, 45-bit slot index), double-buffered inside `CAND_BUF` (`2^46 x 128` B =
`8.000 PiB` at `0x9000_0000_0000_0000`, idle until the main phase): workspace
$2 \cdot 2^{45} \cdot 16 = 2^{52}$ B $\le 2^{53}$ B. Histograms are $\le 2^{15}$
slots x `8` B = `256 KiB` per pass inside `SCRATCH_CODE` (`2^28` B). Each $H$-node also
holds the `2^{44}` B representation buffer of Section 5.8 inside the same idle
`CAND_BUF` during Phase 0; $2^{44} + 2^{52} \le 2^{53}$ B fits the region, and the
buffer is released before the main phase writes candidates. Node $(0,0)$ additionally
holds, inside the same `CAND_BUF` during Phase 0, the gathered hexad records:
$\le$ `P0_TAKE` gathered records x `5` slots x `64` B = $2^{24.32}$ slots x `64` B =
$2^{30.32}$ B, plus its own `2^{44}` B representation buffer; $2^{30.32} + 2^{44} \le
2^{53}$ B, with the scan workspace released before gathering begins. The Section 3
Sidon pair-sum table is **not** placed in `CAND_BUF` — its compact `2^{53.06}` B
exceeds the whole region — it is materialized in $(0,0)$'s idle `HH_TABLE` (Section 3).
Resolution itself streams through one fixed `640` B
window inside $(0,0)$'s `SCRATCH_CODE` (Section 5.8); no delivery record accumulates.

### 5.2 Arrival phase (charged inside the per-record `500`-insn blocks)

Per generated point, inside `p0_per_pt_insns = chain(807.32) + p0_xport_per_rec(17.44) + 500`:
`130` insns evaluate $f_0$ (Section 1); $\le 30$ insns pack the point record (the
`112`-bit origin record is built from the generating node's own row/column registers,
the chain-id/position/side registers and two `st64b` stores plus the serial/flag word);
$\le 10$ insns append it through the already-charged transport to the next free slot;
$\le 6$ insns update the per-side arrival counter. Total specified local work
$\le 176 \le 500$; the transport itself is the separately charged `17.44`.

**Representation update (charged inside each per-point block).** Every generated point
advances its exact scalar representation modulo the group order $r$ (Section 5.8 step
1): $a_{k+1} = (a_k + s_c) \bmod r$ by a 4-limb carry-add ($\le 5$ insns) with at most
one conditional subtraction of $r$ ($\le 7$ insns, exact since $a_k + s_c < 2r$), plus
$\le 2$ insns of buffer-index arithmetic and one `st64b` store of the canonical
$(a_{k+1}, b_c)$ pair: $\le 16$ insns per point. The chain-start write of $(a_c, b_c)$
(one `st64b`, $\le 2$ insns) is absorbed by the chain's first per-point block. Total
specified per-point local work $\le 176 + 16 = 192 \le 500$; the mod-$p$ field kernels
are never applied to scalars.

Per Stage-A emission (inside `p0_stageB_insns = mu_pair_ub * (p0_xport_per_rec + 500)`)
and per pair receipt, the ceilings are summed in Section 5.6.

**Bounded arrival / overflow handling.** A record is appended only if the node's
arrival counter for its stream is $< 2^{45}$; otherwise the record is dropped and a
per-node overflow counter is incremented (`\le 8` insns, inside the per-record block).
Dropping removes records (it never corrupts or duplicates them), but under the
exact-count emission rules it is **not loss-only**: dropping one point can turn a
Stage-A `(2,1)` bin into an emitting `(1,1)` bin, and dropping one pair can turn a
non-emitting four-pair Stage-B bin into an emitting three-pair bin, so overflow can
both lose counted hexads and create new ones. Every emitted hexad — original or newly
created — is a genuine Section 1/3 object (equal pair sums by bin construction,
pairwise-distinct $x$-coordinates checked at assembly). The probability that overflow
removes a counted hexad is `delta_p0_recv_loss <= 4.6948e-12` (Lemma P3.2, Chebyshev
over the `P0_RECV_CAP - 6 * P0_CHAIN_LEN` slack); newly created hexads are covered by
Lemma P4's full-pool Sidon bound, not by a monotonicity assumption (Section 5.7).
Mean arrivals per node are
$5 \cdot 2^{35} + 2^{32.6} \approx 2^{37.4}$ points plus pairs against the `2^45`
capacity (a `> 2^7.6` factor), so overflow is a tail event only. The gathered-hexad
stream at node $(0,0)$ is quota-capped by `P0_TAKE` and stored in `CAND_BUF`
(Section 5.1), so it never consumes `PHASE0_BUF` slots and cannot interact with this
overflow analysis.

### 5.3 Stage-A scan (per node, after the first global barrier)

Input: the node's $n_A$ point records ($n_A \le 2^{45}$).

1. **Sort.** LSD radix sort of (key, slot) pairs by the 41-bit Stage-A key
   (40-bit local key + side) in `4` passes of `11`-bit digits (`2^11`-slot
   histograms). Per record per pass: indirect key load + digit extract (`3`),
   histogram `ldadd` (`1`), cursor scatter of the `16`-B pair via two `ld64b`/`st64b`
   (`6`), loop and bound checks (`4`) $\le 20$ insns; counting pass $\le 8$, scatter
   pass $\le 12$. Sort cost $\le 4 \cdot 20 = 80$ insns/record, $\le 2^{45} \cdot 80 =
   2^{51.3}$ per node.
2. **Group.** One linear scan of the sorted pairs detects maximal equal-key runs and
   counts, per 40-bit local key, the number of $L_0$ and $L_1$ runs: $\le 12$
   insns/record, $\le 2^{48.6}$ per node.
3. **Emit.** A local key emits the pair $(X_a, X_b)$ **iff** its run counts are
   exactly `(1, 1)`; keys with any other run multiset (including `(2,1)`, `(1,2)`,
   `(2,2)`, `(0,1)`, ...) emit nothing and are closed. This is the deterministic
   online-equivalent of "bin $u$ receives exactly one point from $L_0$ and exactly one
   from $L_1$": run lengths are order-independent set counts, so the emitted pair set
   is exactly the Section 3 Stage-A output. Per emission (charged in the per-pair
   block, Section 5.6): read both point records locally (`4`), compute the exact field
   sum $s(e) = \mathrm{fe\_add}(f_0(X_a), f_0(X_b))$ (`23`), classify $w$ and
   $s_{\mathrm{top}}$ and extract the 71-bit bin key (`10`), pack the pair record: the
   emitting node's own 73-bit id (row/column registers), the two 45-bit slot indices
   of the grouped records (held by the grouping scan), and the serial/flags (`8`),
   append it to the Stage-B transport stream (`8`), loop overhead (`10`): $\le 63$
   insns. No coordinate is recovered at emission; both endpoints' $x$-coordinates and
   origin records are fetched from this node's `PHASE0_BUF` at hexad assembly
   (Section 5.4). **Emission count: billing vs. worst case.** The emission count is the
   number of exact-`(1,1)` local keys — a random variable, with **no global operational
   cap** and hence no distributed cap enforcement and no cap-loss term. `mu_pair_ub`
   (`ledger.py`) is an *unconditional upper bound on its expectation*
   ($M_L^2 (q_p+1)/(p-1)$, rounded up); it is used only to bill the expected Stage-B
   work `p0_stageB_insns = mu_pair_ub * (p0_xport_per_rec + 500)`, not as a
   deterministic emission bound. The deterministic worst-case emission count is
   `P0_M_SIDE`: the exact-`(1,1)` keys are disjoint and each emission consumes one
   distinct $L_0$ point record (every point lies in exactly one bin), so at most
   `P0_M_SIDE = 5 * 2^107` pairs are emitted cluster-wide; `W_opened_wc` charges the
   worst-case emission transport and local work against `P0_M_SIDE`
   (`F(P0_M_SIDE) * (p0_xport_per_rec + 500)`), which is what establishes the every-path
   work bound without reference to the instance distribution. The actual emission count
   is tied to the claimed Phase-0 failure probability through hexad abundance: Lemma P2
   lower-bounds the Stage-B hexads formed from these emissions
   (`mu_hex_lb >= 91,262,785` vs the `P0_TAKE` target) and its Efron-Stein concentration
   failure is exactly `delta_p0_count`, so the emission count needs no separate bound.

Scan budget: $\le 2^{45} \cdot 92 = 2^{51.5}$ insns per node.

### 5.4 Stage-B scan (per node, after pair transport completes at the second barrier)

Input: the node's $n_B$ pair records ($n_A + n_B \le 2^{45}$, shared buffer).

1. **Sort.** LSD radix sort by the 71-bit bin key in `5` passes of `15`-bit digits
   (`2^15`-slot histograms): $\le 5 \cdot 20 = 100$ insns/record, $\le 2^{51.6}$ per
   node at capacity.
2. **Group.** Linear run detection; a bin emits **iff** its run length is exactly
   `3`. Runs of length `1`, `2`, or `$\ge 4$` are deterministically discarded (a bin
   that receives a fourth pair never emits, even if three pairs had already been seen:
   the rule is the set count, evaluated after the barrier, so it is order-free).
   $\le 12$ insns/record, $\le 2^{48.6}$ per node.
3. **Hexad assembly.** Per exactly-3 group: for each of the 3 pairs, dispatch bounded
   1-packet fetches of **both** endpoint point records from the emitting node named by
   the pair record's 73-bit node id and the two 45-bit slot indices. Each fetch costs
   `16` insns dispatch + `2` load + `2` wait + `130` to recover
   $x = M_0^{-1}(f_0 - A_0)$ (`23 + 107`; $M_0^{-1}$ is one `fe_inv` per node at
   Phase-0 start, `~14,491` insns, inside the per-node `2^32` term of Section 5.5) +
   `6` to extract the record's 112-bit origin record: `156` insns per fetch,
   `6 x 156 = 936` insns per group. Compare the six $x$-coordinates pairwise
   ($15 \cdot 6 = 90$ insns, early-exit on equality); if and only if all six are
   distinct, pack the 5-slot hexad record — six $x$-coordinates, six origin records
   copied from the fetched records, serial/flags, no sum field (Section 5.1) —
   appending it to the gather stream (`\le 60` insns). The gather quota counter
   (P0_TAKE) is enforced at emission order: at most `P0_TAKE = 2,621,440` hexads are
   transported to node $(0,0)$ cluster-wide ($\le 60$ insns each, $\le 2^{27.4}$
   total, charged inside `P0_SID_FILTER_WC` together with the Section 3 filter and the
   Section 5.8 resolution protocol). Per group:
   $\le 936 + 90 + 60 + 20 = 1106$ insns $\Rightarrow \le 369$ insns per
   pair record amortized.

Scan budget: $\le 2^{45} \cdot (100 + 12 + 369) = 2^{45} \cdot 481 \le 2^{45} \cdot 500$
per node at capacity.

### 5.5 Per-node overhead

Histogram zeroing/prefix sums/cursor setup: `9` passes $\cdot 2^{15} \cdot 8$ B
histograms at $\le 6$ insns/slot $\le 2^{20.8}$; the one per-node `fe_inv` of $M_0^{-1}$
(`~14,491` insns, Sections 5.3/5.4); representation-response packing at originating
nodes (Section 5.8 step 2: $\le 8$ insns per response, worst case one node answers all
`6 * P0_TAKE = 2^{23.9}` possible requests, $\le 2^{26.9}$ insns); arrival/overflow/
group counters and barrier participation $\le 2^{32}$. The fixed items sum to
$\le 2^{26.9} + 2^{20.8} < 2^{32}$, so all fit the per-node terms
`2 * end_grp_drain_h + 2 * bar_grp_per_node + (1 << 32)` already charged in
`row_phase0` ($2^{50.19} + 2^{13.8} + 2^{32}$ per node).

### 5.6 Charge coverage table

| Charged term (`ledger.py`) | Specified work it covers | Ceiling | Margin |
|---|---|---|---|
| `P0_PTS_TOT * 500` (inside `row_phase0`) | $f_0$ evaluation `130` + record pack `30` + append `10` + counters `6` + mod-$r$ representation update and store `16` per point (Sections 5.2/5.8) | `<= 192`/point | `2.6x` |
| `mu_pair_ub * (xport + 500)` | emission `63` + receipt `20` per pair (`17.44` transport separate) | `<= 83`/pair | `6.2x` |
| `N_H * P0_RECV_CAP * 500` | Stage-A scan `<= 92`/point record; Stage-B scan `<= 481`/pair record; shared buffer $n_A + n_B \le 2^{45}$ so the worst case is `<= 481`/slot | `<= 481`/slot | `1.04x` |
| `N_H * (2*end_grp_drain_h + 2*bar + 2^32)` | per-node overhead (Section 5.5), including representation-response packing `<= 2^26.9`/node | `<= 2^32`/node | fixed items `< 2^32` + drain slack `2^50.19` |
| `P0_SID_FILTER_WC = 2^66` | gather transport `<= 2^27.4` + Section 3 Sidon filter in $(0,0)$'s idle `HH_TABLE`: entry generation `<= 2^53`, sort of the `2^{47.81}` signed entries `<= 2^55`, linear scan and merges `<= 2^48`, `HH_TABLE` re-zero `<= 2^53` + Section 5.8 resolution: dispatch `<= 2^27.9`, common-sum recovery `<= 2^26.2`, record rewrite/pack and delivery `<= 2^27.6` | `<= 2^56` | `2^10x` |
| `P0_M_SIDE * (xport + 500)` | second-side receipt accounting of the same arrivals (charged again; conservative) | covered by arrival ceilings | - |

Every-path totals: the Stage-A and Stage-B scans share one `2^45`-slot buffer per node
($n_A + n_B \le 2^{45}$), so the worst-case per-node scan work is
$\max(92, 481) \cdot 2^{45} = 481 \cdot 2^{45} = 2^{53.91}$ insns and the cluster-wide
sum is $\le 2^{126.91}$, inside the single charged
`N_H * P0_RECV_CAP * 500 = 2^{126.97}` term (margin `500/481 = 1.04x`, taken at
capacity). The
`row_phase0` total `<= 2^124.32` additionally contains chain generation
(`2^120.69`) and the per-pair emission charges; no specified work falls outside the
table.

### 5.7 Connection to the probabilistic analysis

- **Semantics match.** The (1,1) and exactly-3 run-length rules are order-independent
  set-count conditions, identical to the Section 3 "exactly one from each side" and
  "exactly three pairs" emission criteria and to the $A_\tau$/$B_\tau$ events of
  Lemma P2. Hence every hexad counted by $H_{\mathrm{good}}$ is emitted by the scans
  whenever its six points and three pairs suffered no overflow loss; the emitted set
  may additionally contain hexads from bins not counted in $H_{\mathrm{good}}$.
- **Extra emissions are harmless.** Every emitted hexad record carries six pairwise
  distinct $x$-coordinates (checked at assembly) and, by bin construction, three pairs
  with equal $f_0$-coordinate sums; since $f_0(x) = M_0 x + A_0$ is an affine bijection
  of $\mathbb{F}_p$ ($s(e) = M_0 s + 2A_0$ with $M_0 \ne 0$), equal $s(e)$ is equivalent
  to equal true sums $s = x_{2m} + x_{2m+1} \bmod p$, so each emitted hexad is a valid
  Section 1 object whose common true sum the resolver recovers as
  $s = \mathrm{fe\_add}(x_0, x_1) \bmod p$ (Section 5.8 step 3). Lemma P4 bounds bad
  Sidon relations unconditionally over the full pool, and the `P0_TAKE` quota bounds the
  gather; `delta_p0_sidon <= 1.1525e-08` absorbs the filter.
- **Overflow loses and creates; both are bounded.** Dropping a record is not
  monotone-loss: under the exact-count rules it can turn a Stage-A `(2,1)` bin into an
  emitting `(1,1)` bin, or a non-emitting four-pair Stage-B bin into an emitting
  three-pair bin, creating hexads that are absent from the overflow-free emission set.
  Such new hexads are genuine Section 1 objects, and they lie in the very pool Lemma P4
  bounds — Lemma P4 counts bad Sidon relations "across **all** Stage-B hexads in the
  entire $M_{\mathrm{tot}}$-point pool", explicitly without conditioning on the
  post-selected set, so `delta_p0_sidon <= 1.1525e-08` already covers them. The quota
  collects the first `P0_TAKE` hexads in emission order; the collected set is a subset
  of the full pool, so $\mathrm{bad}(\mathrm{collected}) \le \mathrm{bad}(\mathrm{pool})$
  and Markov over Lemma P4's full-pool bound keeps filter removals within
  `P0_SID_SLACK`, leaving $\ge$ `H_glob` good hexads. Creation only enlarges the pool
  (helping the count), while the loss side is bounded by `delta_p0_recv_loss <=
  4.6948e-12`, against which `mu_hex_lb >= 91,262,785` exceeds `P0_TAKE = 2,621,440`
  by a `31.6x` factor. Neither new emissions nor lost hexads break the survival count,
  and no separate monotonicity premise is needed.
- **Work is distribution-free.** All per-record ceilings in Sections 5.2-5.5 are
  deterministic; the only distribution-dependent quantities are the count caps
  (`mu_pair_ub`, `mu_hex_lb`) and the failure terms, exactly as charged.
- **Determinism.** Append order is transport order; the sorts are stable LSD radix
  sorts with slot-index tie-breaks; run detection, emission, discard, and quota rules
  are exact integer comparisons. The protocol output is a deterministic function of
  the arrival stream, so the every-path work bound holds on every execution, not only
  in expectation. The Section 5.8 resolution adds no coins and no reordering: it
  processes gathered records in arrival order, and the delivered representation is a
  deterministic function of the gathered hexads and the stored representations.
- **Provenance is carried end to end.** Every point record carries the 112-bit origin
  record of its generating node; every fetched point record contributes its origin
  record to the hexad record; every gathered hexad record therefore names, for each of
  its six points, the exact $H$-node, chain id, position and side that produced it.
  Section 5.8 turns those origin records into the exact representations
  $(a_j, b_j)$ the main phase consumes, so the Phase-0 output supplies the known
  coefficients required by Round R2 reconstruction and Round R4 extraction
  (`proof.md` Section 6) rather than local references alone.

### 5.8 Representation buffer, post-filter resolution and delivery protocol

This section specifies the storage/transfer protocol that turns the Phase-0 origin
records into the known representations $X_j = a_j P + b_j Q$ delivered to a $G$-node,
together with the true common sum $s = (x_0 + x_1) \bmod p$ that `proof.md` Section 2
consumes. It is analytical like the rest of Section 5, adds no experiment, and changes
no `ledger.py` quantity: every instruction ceiling below sits inside a term already
charged in Section 5.6.

**1. Representation buffer (storage).** Each $H$-node tracks, per generated point, its
exact scalar representation modulo the **group order** $r$ — not modulo the field prime
$p$. At chain initialization the node writes the pair $(a_c, b_c)$ (the fresh Section 2
seeds, each canonical in $[0, r)$, four little-endian 64-bit limbs) into entry $0$ of
that chain's slot range. Every subsequent chain step advances the representation with
the exact identity

$$a_{k+1} \equiv a_k + s_c \pmod r,\qquad b_{k+1} = b_c,$$

realized as a 4-limb 64-bit addition with carry-out ($\le 5$ insns: `adds`/`adcs`)
followed by **at most one** conditional subtraction of $r$ ($\le 7$ insns: a 4-limb
compare-and-subtract with borrow), which is exact because $a_k, s_c < r$ gives
$a_k + s_c < 2r$. The resulting canonical $(a_{k+1}, b_c)$ pair is written as one
`st64b` (64 B, FEAT_LS64) to the node's representation buffer at index
$\mathrm{chain} \cdot 2^{20} + k$ ($\le 2$ insns of index arithmetic; the chain id is
$< 2^{18}$ and $k < 2^{20}$, so the index is $< 2^{38}$). The buffer is a fixed
$2^{38} \cdot 64 = 2^{44}$ B window inside `CAND_BUF`, idle during Phase 0: it
coexists with the `2^{52}` B scan workspace as $2^{44} + 2^{52} \le 2^{53}$ B, and the
window is released before the main phase writes candidates. No new memory region is
declared and the `9,239,135,735,330,749,632` B per-$H$-node total is unchanged. By
Section 2, $Z_{c,k} = (a_c + k s_c) P + b_c Q$, so the buffered pair satisfies
$Z_{c,k} = a_k P + b_k Q$ exactly, with $a_k, b_k \in [0, r)$. The per-point cost
($\le 16$ insns) is charged in the per-point `500`-insn block (Section 5.2).

**2. Post-filter resolution (transfer).** After the Section 3 Sidon filter at node
$(0,0)$, the resolver processes the surviving hexad records (at least `H_glob =
2,097,152`, at most `P0_TAKE = 2,621,440`) in gathered-arrival order. For each of the
six origin records of each record it dispatches one 64-B representation request line
carrying the originating node id, chain id and position $k$, using the existing 1-packet
`PORT_COL`/`PORT_ROW` routing pattern of `proof.md` Round R1: $\le 16$ insns dispatch,
$\le 6 \cdot \mathrm{P0\_TAKE} = 2^{23.9}$ requests cluster-wide, $\le 2^{27.9}$ insns
at $(0,0)$. The originating $H$-node computes the buffer index ($\le 2$ insns), reads
the `64` B entry with one `ld64b`, and answers with it verbatim: $\le 8$ insns per
response (Section 5.5), delivered over the same single-packet traffic classes already
charged in the fabric terms (`sw_p0` bills up to `N_H * P0_TAKE` single-packet messages;
the resolution adds $\le 2^{24.9}$ packets cluster-wide). **No field arithmetic is
performed at resolution**: the delivered pair is already canonical modulo $r$, so the
mod-$p$ kernels (`gfp_mul_p256`, `fe_add_ct`, Montgomery representation) are never
applied to scalars, and no modular reduction algorithm is needed.

**3. Common sum and delivery (transfer).** The hexad record stores no sum: the true
common sum is recovered directly from the stored $x$-coordinates as
$s = \mathrm{fe\_add}(x_0, x_1) \bmod p$ (one `fe_add_ct`, `23` insns per hexad,
$\le 2^{26.2}$ at $(0,0)$). This is the sum `proof.md` Section 2 requires for
$(t - x_a)(t - x_b) = t^2 - st + x_a x_b$ — not the $f_0$-coordinate sum $s(e)$ used
for Stage-B routing. Equality of the $f_0$-coordinate sums within a Stage-B bin is
equivalent to equality of the true sums because $f_0(x) = M_0 x + A_0$ is an affine
bijection of $\mathbb{F}_p$ ($s(e) = M_0 s + 2A_0$, $M_0 \ne 0$), so all three pairs of
an emitted hexad share the same true $s$; the assembly's pairwise-distinctness check and
Lemma P4 bound the rest. The resolver rewrites each surviving hexad as one 640-B
delivery record (Section 5.1): six $x$-coordinates, six canonical $(a_j, b_j)$ pairs,
the true common sum $s$, serial/flags. It streams through one fixed `640` B window in
$(0,0)$'s `SCRATCH_CODE` — no delivery record accumulates, and gathered records stay in
the `CAND_BUF` headroom of Section 5.1. Packing: $\le 60$ insns per hexad,
$\le 2^{27.6}$ total. Node $(0,0)$ then sends each record as one 10-line packet along
the existing routing to its assigned $G$-node ($\le \mathrm{H\_glob} \cdot 10 = 2^{24.6}$
packets; each receiving $G$-node stores the record in its `hexad_meta` area, $\le 60$
insns). All of steps 2-3 sit inside `P0_SID_FILTER_WC = 2^{66}` (Section 5.6), whose
largest existing consumer is the $2^{55}$-insn filter itself.

**4. Consumption.** Each $G$-node's delivered record supplies exactly what
`proof.md` Sections 2 and 6 need: the true common sum $s = (x_0 + x_1) \bmod p$ for the
denominator polynomial and Newton telescoping, and the canonical representations
$(a_j, b_j) \in [0, r)^2$ with $X_j = a_j P + b_j Q$. Round R2 packs the reply $(a, b)$
of $Z = X_j + \sigma Y_u$ as $(a_j + \sigma(b_{\mathrm{seg}} + u s_{\mathrm{seg}})
\bmod r,\; b_j + \sigma c_{\mathrm{seg}} \bmod r)$ using the delivered $(a_j, b_j)$ (no
curve coordinates are transmitted), and Round R4 uses the delivered representations in
the both-sign trial extraction $x_\varepsilon = (a_A - \varepsilon a_B) d_\varepsilon^{-1}
\bmod r$ with $Q = [x_\varepsilon]P$ verification.

**5. Failure coupling.** Resolution consumes only records the filter already kept and
representations already stored; it introduces no new randomness and no new failure mode.
If a representation response is ever corrupted or lost, the affected delivery record is
dropped and the quota margin (`mu_hex_lb >= 91,262,785` vs `P0_TAKE`, `31.6x`) absorbs
it exactly as in Lemma P3.2; the specified protocol re-requests at most once per
(node, chain, position) triple within the same `P0_SID_FILTER_WC` charge.
