# Phase-0 Unconditional Equal-Sum Octad Mining and Deterministic Sidon Filtering (`p256-flat64-v9-solinas`)

## 1. Objective and Parameters

The main phase assigns every $G$-node one Equal-Sum Octad (`r = 4` equal-sum pairs, `M_X = 8` points, `16` leaves per $Y$): eight distinct points $X_0, \dots, X_7 \in E(\mathbb{F}_p) \setminus \{O\}$ with known discrete-logarithm representations $X_j = a_j P + b_j Q$ satisfying
$$x(X_0) + x(X_1) \equiv x(X_2) + x(X_3) \equiv x(X_4) + x(X_5) \equiv x(X_6) + x(X_7) \equiv s \pmod{p}.$$
Across $N_{\mathrm{pools}} = 4{,}096$ disjoint pools of $K_{\mathrm{coh}} = 8{,}192$ octads each, the main phase requires
$$O_{\mathrm{glob}} = N_{\mathrm{pools}} K_{\mathrm{coh}} = 33{,}554{,}432$$
octads ($X_{\mathrm{glob}} = 8 O_{\mathrm{glob}} = 268{,}435{,}456$ distinct $X$-points total) satisfying the extended deterministic Sidon property $E_{\mathrm{sidon}}$: no non-trivial signed linear relation $\sum_\ell c_\ell X_{i_\ell} = O$ with $\sum_\ell |c_\ell| \le 4$ and $\max_\ell |c_\ell| \le 2$ holds among kept points (no 2-term, distinct 3-term, repeated-index 3-term $2 X_a \pm X_b \pm X_c = O$, or distinct 4-term relation), and every octad's eight $x$-coordinates are pairwise distinct. Because Alpha-Scaling dual $(L_0, L_1)$ / $(L_2, L_3)$ tables and Quadratic-Residue $s_0, s_4$ folding (flipping $X_0 \mapsto \pm X_0$, $X_4 \mapsto \pm X_4$ after drawing $M$, which preserves $x_0, x_4$ and $E_{\mathrm{sidon}}$ identically) impose zero coordinate-range restriction, **100%** of Sidon-filtered octads are usable.

Phase 0 executes across the $N_H = 2^{73}$ ($2^{38} \times 2^{35}$) dedicated $H$-nodes with the following exact parameters (all certified with pure `fractions.Fraction` arithmetic in `ledger.py`):

- **Chains per $H$-node:** `P0_CHAINS_PER_H = 4480 * 2048 = 9,175,040` chains per $H$-node, split equally into two independent sides $L_0$ and $L_1$ (`4,587,520` chains per side per $H$-node).
- **Chain length:** `P0_CHAIN_LEN = 2^20` points per chain, advanced in batches of `P0_BATCH = 2,048` via `ychain_batch_p256`.
- **Total points:** $M_{\mathrm{tot}} = N_H \cdot 9{,}175{,}040 \cdot 2^{20} = 35 \cdot 2^{111}$ points ($M_L = M_{\mathrm{tot}} / 2 = 35 \cdot 2^{110}$ points and $C_{\mathrm{side}} = M_L / 2^{20} = 35 \cdot 2^{90}$ independent chains on each side $L_0, L_1$).
- **Fresh Phase-0 affine map:** $f_0(x) = (M_0 x + A_0) \bmod p$ with $(M_0, A_0) \sim \mathrm{Unif}(\mathbb{F}_p^* \times \mathbb{F}_p)$ drawn via `T_REJ = 16`-attempt `rndr` rejection sampling (`delta_p0_rej`). Because $M_0 \neq 0$ and $+2 A_0$ cancels across pair sums, $f_0$ preserves equal-sum octads identically.
- **Stage-A modulus:** $B_{\mathrm{low}} = 2^{118}$ (`P0_LOW_BITS = 118`). Write $p = q_p B_{\mathrm{low}} + r_p$ with $q_p = \lfloor p / 2^{118} \rfloor$ and $r_p = p \bmod 2^{118} = 2^{96} - 1 \in (0, B_{\mathrm{low}})$. Non-wrapping sums ($w = 0$, $s = m B_{\mathrm{low}}$ for $0 \le m \le q_p$) and wrapping sums ($w = 1$, $s = j B_{\mathrm{low}} + (B_{\mathrm{low}} - r_p)$ for $0 \le j \le q_p - 1$) are strictly disjoint mod $B_{\mathrm{low}}$, forming $\mathcal{S}$ of exact size $|\mathcal{S}| = 2 q_p + 1$.
- **Buffers and slack:** `P0_RECV_CAP = 2^48` entries per $H$-node (`PHASE0_BUF = 16.000 PiB`, fitting cleanly inside $H$-node RAM `2^63.004397 B < 2^64 B`), `P0_K_BLOCKS = 128`, `P0_SID_SLACK = 2^19`, `P0_RECV_SLACK = 2^18`, `P0_TAKE = OCTADS_GLOBAL + P0_SID_SLACK = 34,078,720`, `p0_target = P0_TAKE + P0_RECV_SLACK + 2 = 34,340,866`.

## 2. Two-Stage 4-Collision Protocol with Deterministic 8-Distinct-Chain Stage B

- **Chain distribution (strictly 2-wise uniformity):** Each chain $c$ draws fresh independent $(a_c, b_c, s_c) \in \mathbb{Z}_r^2 \times \mathbb{Z}_r^*$ and emits $Z_{c,k} = (a_c + k s_c) P + b_c Q$ ($0 \le k < 2^{20}$). Points on distinct chains are mutually independent and uniform on $E(\mathbb{F}_p)$; any two distinct points on the same chain are jointly uniform over $\{(U, V) : U \neq V\}$ (factor $r_{\mathrm{pair}} = r / (r - 1)$). **Zero 3-wise chain assumption and zero Weil character sums are used anywhere in the proof.**
- **Stage A (Low-118-bit exact-(1,1) matching):** Each $H$-node routes $X_a \in L_0$ by $h_A(X_a) := f_0(x(X_a)) \bmod 2^{118}$ and $X_b \in L_1$ by $h_A(X_b) := (-f_0(x(X_b))) \bmod 2^{118}$ to the $H$-node indexed by the low 73 bits (45-bit local key), carrying each point's chain ID `(h_id, local_chain_idx, step)` needed for discrete-log recovery. Each Stage-A bin emits a pair $(X_a, X_b)$ iff it receives **exactly one** point from $L_0$ and **exactly one** point from $L_1$.
- **Stage B (Exact-size-4 matching on $\mathcal{S}$ + deterministic 8-distinct-chain check):** Each Stage-A pair $e = (X_a, X_b)$ routes by the low 73 bits of $\lfloor s(e) / 2^{118} \rfloor$ where $s(e) = (f_0(x(X_a)) + f_0(x(X_b))) \bmod p \in \mathcal{S}$. Each Stage-B bin emits an octad iff it receives **exactly four** pairs whose eight $x$-coordinates are pairwise distinct **and whose 4 $L_0$-chain IDs and 4 $L_1$-chain IDs are pairwise distinct** (`12` scalar `cmp`s inside the `500`-instruction/pair local budget). Because every emitted octad is deterministically on 8 distinct chains, `delta_p0_samechain_oct == 0` identically.
- **Deterministic 2-pass Sidon filter:** The first `P0_TAKE = 34,078,720` surviving octads (`8 * P0_TAKE = 272,629,760` points) are gathered to node `(0, 0)`, which stages the signed pair-sum table $\{X_a \pm X_b : a < b\}$ ($2 \binom{272{,}629{,}760}{2} = 7.4327 \times 10^{16}$ entries, `1,056.250 PiB = 1.0315 EiB` at `16 B`/entry) inside its private `8.000 EiB` `HH_TABLE` region before `zero_zva_2048` clears `HH_TABLE` for the main phase, computes all pair sums via batched affine addition and radix sort, and deterministically deletes one octad per 2-term, distinct 3-term, repeated-index 3-term, or distinct 4-term relation (total cost `<< P0_SID_FILTER_WC = 2^72`, providing `> 127,000` instructions per `(a, b)` pair and `> 63,500` per signed entry).

## 3. Unconditional Zero-Weil-Sum Proofs (`ledger.py`)

### Lemma P1 (2-Wise Concentration of $f_0$ Across $K = 128$ Coarse Blocks)

Partition $[0, K W_{\mathrm{blk}})$ into $K = 128$ blocks of width $W_{\mathrm{blk}} = q_{\mathrm{blk}} B_{\mathrm{low}}$ ($q_{\mathrm{blk}} = \lfloor q_p / K \rfloor$), leaving top strip $R_{\mathrm{top}} = [K W_{\mathrm{blk}}, p)$. With $\varepsilon_0 = 2^{-20}$ and $\eta_0 = 2^{-40}$, call $u \in [0, B_{\mathrm{low}})$ *good* ($u \in G_{\mathrm{bin}}(f_0)$) if both $u$ and $u' = (-u) \bmod B_{\mathrm{low}}$ have full-bin and all $K$ block-cell counts within $1 \pm \varepsilon_0$ of their means, and let $G_{f_0}$ hold iff $|G_{\mathrm{bin}}(f_0)| \ge (1 - \eta_0) B_{\mathrm{low}}$ and all $K$ coarse prefixes and suffixes lie within $1 \pm \varepsilon_0$ of their means. By pairwise variance $\mathrm{Var}_{f_0}(N(S, f_0)) \le 2 \mu(S)$, Chebyshev, and Markov,
$$\Pr[\neg G_{f_0}] \;\le\; \delta_{\mathrm{p0}, f_0} \;\le\; 2.2739 \times 10^{-13}.$$

### Lemma P2 (Expected Surviving Octad Count via Exact Closed-Form Rational Holder Bound)

Fix $f_0 \in G_{f_0}$. Let $\mathcal{T}$ be the set of unordered 4-tuples of pairs $\tau = \{(a_1, b_1), \dots, (a_4, b_4)\}$ lying on **8 distinct chains** ($|\mathcal{T}| = \big(C_{\mathrm{side}}(C_{\mathrm{side}}-1)(C_{\mathrm{side}}-2)(C_{\mathrm{side}}-3) L_0^4\big)^2 / 24$). Define $I_\tau = 1$ iff ($E_\tau$) all 4 pairs land in 4 distinct good bins $u_1, \dots, u_4 \in G_{\mathrm{bin}}(f_0)$, share a common exact sum $s \in \mathcal{S}$, and have 8 distinct $x$-coordinates; ($A_\tau$) no other point hits $\{u_1, \dots, u_4\}$ on $L_0$ or $\{u'_1, \dots, u'_4\}$ on $L_1$; and ($B_\tau$) no other pair hits exact sum $s$. Every octad counted by $H_{\mathrm{good}} := \sum_{\tau \in \mathcal{T}} I_\tau$ passes Stage B (including the deterministic 8-distinct-chain check) with probability 1.

1. **Exact rational Holder lower bound on $\sum_{s \in \mathcal{S}} (p_s^{\mathrm{good}})^4$:** Define the rational weight $w(s) := (m / q_p)^3$ for $s = m B_{\mathrm{low}}$ ($w = 0$) and $w(s) := ((q_p - j) / q_p)^3$ for $s = j B_{\mathrm{low}} + (B_{\mathrm{low}} - r_p)$ ($w = 1$). Then $w(s)^{4/3} = (m / q_p)^4$ sums in exact closed rational form (zero irrational roots):
   $$\sum_{s \in \mathcal{S}} w(s)^{4/3} = \frac{2}{q_p^4} \sum_{m=1}^{q_p} m^4 = \frac{(q_p + 1)(2 q_p + 1)(3 q_p^2 + 3 q_p - 1)}{15 q_p^3}.$$
   By Holder's inequality ($\sum p_s w(s) \le (\sum p_s^4)^{1/4} (\sum w(s)^{4/3})^{3/4}$), summing the guaranteed coarse-block weight over $a_t + b_t \le K - 2$ ($w = 0$) and $a_t + b_t \ge K + 1$ ($w = 1$) gives `E_w_lb` and $\sum_s (p_s^{\mathrm{good}})^4 \ge (\mathrm{E\_w\_lb})^4 / (\sum w^{4/3})^3$. Subtracting the exact same-bin diagonal ($48 q_{\mathrm{good}}^{\mathrm{ub}} q_u^{\mathrm{ub}} / r^3$), within-pair same-$x$ diagonal ($128 q_{\mathrm{bin,abs}} / r^4$), and cross-pair same-$x$ diagonal ($384 q_{\mathrm{good}}^{\mathrm{ub}} / r^4$) yields `sum_p4_lb > 0`.
2. **Pure 2-lift upper bound `sum_p4_ub` and `sum_p4_all_ub`:** Summing `(p_cap(a_t + b_t))^3` across all $(a_t, b_t)$ plus the deterministic 2-lift bound on $R_{\mathrm{top}}$ (`8 / r^3`) and the at most $\eta_0 B_{\mathrm{low}}$ bad bins gives exact `sum_p4_ub` and `sum_p4_all_ub`.
3. **Unconditional isolation factor `p_AB_lb`:** External $2(C_{\mathrm{side}} - 4)$ independent chains use $x_{c,\mathrm{ub}} = 4 L_0 q_u^{\mathrm{ub}}$ and 2-wise Bonferroni-2 $x_{c,\mathrm{lb}} = 4 L_0 q_u^{\mathrm{lb}} - 8 L_0^2 r_{\mathrm{pair}} (q_u^{\mathrm{ub}})^2$; subtracting same-8-chain Stage-A (`32 (L_0 - 1) r_pair q_u_ub`), same-8-chain Stage-B (`16 (L_0 - 1) M_L r_pair / r + 64 (L_0 - 1)^2 r_pair^2 / r`), and external Stage-B (`2 M_L^2 / r`) union bounds yields **`mu_oct_lb >= 149190738.4`** versus `p0_target = 34,340,866` (**`4.34x` margin**).

### Lemma P3 (Opposite-Sign Efron-Stein Variance & Receive-Cap Chebyshev)

1. **Octad count concentration (`delta_p0_count <= 1.2667e-06`):** Deleting one chain $c$ gives $H_{\mathrm{good}} - H_{\mathrm{good}}^{(-c)} = D_c - C_{A,c} - C_{B,c}$ with $D_c, C_{A,c}, C_{B,c} \ge 0$, so Efron-Stein gives $\mathrm{Var}(H_{\mathrm{good}}) \le \sum_c (\mathbb{E}[D_c^2] + 2 \mathbb{E}[C_{A,c}^2] + 2 \mathbb{E}[C_{B,c}^2])$:
   - $\sum_c \mathbb{E}[D_c^2] \le 8 \mu_{\mathrm{oct}}^{\mathrm{ub}} + \mathrm{p0\_chain\_share\_ub}$, where $\mathrm{p0\_chain\_share\_ub} = (32 L_0 / M_L) r_{\mathrm{pair}}^8 (\mu_{\mathrm{all,raw}}^{\mathrm{ub}})^2$ (strictly 2-wise: each $\tau_1, \tau_2$ has 8 distinct chains, so $\tau_1 \cup \tau_2$ has at most 2 points per chain).
   - $\sum_c \mathbb{E}[C_{A,c}^2]$: the case $(\tau_1 \neq \tau_2, z_1 = z_2)$ is deterministically empty (sharing a Stage-A bin in $H_{\mathrm{good}}^{(-c)}$ forces sharing its unique pair and exact-size-4 Stage-B bin, hence $\tau_1 = \tau_2$); diagonal contributes $8 \lambda_{\mathrm{ub}} \mu_{\mathrm{oct}}^{(-c),\mathrm{ub}}$ and off-diagonal ($z_1 \neq z_2$, 2-wise) contributes $(32 L_0 / M_L) \lambda_{\mathrm{ub}}^2 r_{\mathrm{pair}} (\mu_{\mathrm{raw}}^{\mathrm{ub}} + r_{\mathrm{pair}}^8 (\mu_{\mathrm{raw}}^{\mathrm{ub}})^2)$.
   - $\sum_c \mathbb{E}[C_{B,c}^2]$: strictly 2-wise 3-case decomposition: diagonal `4 M_L^2 / r * mu_raw_ub`, distinct $z_1 \neq z_2$ `8 C_side L_0^2 M_L^2 / r^2 * r_pair * (mu_raw_ub + r_pair^8 mu_raw_ub^2)`, shared $z_1 = z_2$ Subcase (a) `16 M_L^3 / r^2 * r_pair^9 mu_raw_ub^2`, and Subcase (b) both $w_1, w_2$ on the at most 8 opposite-side chains of $\tau_1 \cup \tau_2$: $(4 M_L / r)(8 L_0)^2 r_{\mathrm{pair}}^8 (\mu_{\mathrm{raw}}^{\mathrm{ub}})^2 = 256 M_L L_0^2 / r \cdot r_{\mathrm{pair}}^8 (\mu_{\mathrm{raw}}^{\mathrm{ub}})^2$.
2. **Stage-A/B receive caps (`delta_p0_recv_loss <= 4.3420e-11`):** Reserving `8 * P0_CHAIN_LEN` slots at each of $\tau$'s 8 Stage-A nodes and its Stage-B node out of `P0_RECV_CAP = 2^48` and applying 2-wise Chebyshev + non-circular Efron-Stein on the remaining $2 C_{\mathrm{side}} - 8$ chains + Markov over `P0_RECV_SLACK = 2^18`.

### Lemma P4 (Unconditioned Full-Pool Sidon Bound on 8-Point Octads)

Because Stage B deterministically enforces 8 distinct chains on every emitted octad (`delta_p0_samechain_oct == 0`), off the pairwise chain-sharing event $E_{\mathrm{share}}$ ($\Pr[E_{\mathrm{share}}] \le \mathrm{p0\_chain\_share\_ub} \le 1.7706e-08$), **every** $h \in \{1, 2, 3, 4\}$ distinct emitted octads lie on $8 h$ pairwise distinct chains, hence $8 h$ mutually independent uniform points on $E(\mathbb{F}_p)$:

- **$h \in \{2, 3, 4\}$ single-point fixed (`oct_1pt_fixed = (M_L^8 / 24) * q_bin_abs * (8 / r^4)`):** Conditioning on $h - 1$ octads fixes the lone point $Z^*$ (prob $1/r$); its Stage-A partner hits mod $B_{\mathrm{low}}$ ($q_{\mathrm{bin,abs}}$), fixing $s$, and the remaining 3 pairs hit $s$ ($(2/r)^3 = 8/r^3$).
- **Degree-4 2-point pair relation (`oct_deg4_2pt = (M_L^8 / 24) * q_bin_abs * (16 / r^4)`):** $h_W(a_1) = x(a_1) + x(W - a_1)$ has degree `4` (`<= 4/r^2`), times `(2/r)^2` for the other 2 pairs (`16 / r^4`).
- **Degree-10 repeated-index 3-term inside $h = 1$ (`oct_deg10_2pt = (M_L^8 / 24) * q_bin_abs * (40 / r^4)`):** $g_W(a_1) = x(a_1) + x(W + 2 a_1)$ has degree `10` (`<= 10/r^2`), times `(2/r)^2` (`40 / r^4`).
- Summing over all 8-point combinatorics (`8^4, 8^3, C(8,2)=28, C(8,3)=56, C(8,4)=70, 8*7=56`) and charging `4` removals per relation via Markov over `P0_SID_SLACK = 2^19` gives `delta_p0_sidon <= 1.7706e-08`.

## 4. Certified Phase-0 Summary Table (`ledger.py`)

| Quantity | Certified Pure-`Fraction` Bound |
|---|---:|
| Lower bound on surviving 8-chain octads `mu_oct_lb` | `>= 149190738.4` (`4.34x` over `p0_target = 34,340,866`) |
| Affine-map $f_0$ concentration `delta_p0_f0` | `<= 2.2739e-13` |
| Unconditional Efron-Stein count failure `delta_p0_count` | `<= 1.2667e-06` |
| Repeated-chain octad exclusion `delta_p0_samechain_oct` | `= 0` (deterministic Stage-B 8-distinct-chain check) |
| Pairwise octad chain-sharing exclusion `p0_chain_share_ub` | `<= 1.7706e-08` |
| Stage-A/B `P0_RECV_CAP = 2^48` overflow loss `delta_p0_recv_loss` | `<= 4.3420e-11` |
| Full-pool unconditioned Sidon failure `delta_p0_sidon` | `<= 1.7706e-08` |
| **Total Phase-0 failure `delta_phase0`** | **`<= 1.2845e-06`** |
| **Total Phase-0 work (`row_phase0 / E_inc_open`)** | **`<= 0.8585` insns/inc (`0.201%` of `E_run`)** |
