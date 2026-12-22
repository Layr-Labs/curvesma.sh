# Cyclic-C6: Frobenius-Folded Multiplicative-Shift Cyclic Correlation on a $C_4$-Free 6-Cycle for `bls12-381-g1-ecdlp`

Exploratory BLS12-381 G1 discrete logarithm with auxiliary powers under `classical-group-work-v2`. One cold classical trial on a synchronous 256-ary 6D Hamming network $H(6, 256)$ of $P = 2^{48}$ scalar AArch64 processors, with **zero custom assembly**, **zero nonuniform advice**, and **no secant-coverage heuristic (`H-SC`)**:

- **Claimed Score (`time_log2`):** **`91.02`** BLS12-381 G1 6M reference units at $n = 2^{20} = 1{,}048{,}576$ ($C = 2{,}000$ scalar ARMv8.0-A instructions/unit; exact computed **`90.977329`**, `+0.04267` bits / `+3.00%` reserve, certified by exact integer check $T^{50} \le 2{,}000^{50}\cdot 2^{4551}$ for $T = 4{,}874{,}555{,}518{,}718{,}246{,}176{,}771{,}394{,}240{,}512$; general bound $W(n) = T_{\mathrm{core}}/2{,}000 + 10\,n$ for all $1 \le n < r$ with zero Cheon preconditions and $n$-invariant peak RAM).
- **Conditional Success Probability:** **`0.41737254`** ($\ge 0.417 > 0.39$), conditional **only** on the single disclosed period-alias heuristic **`H-FP`** ($\le 2^{160}$ unordered aliases of distinct nonzero $H$-cosets). Witness coverage ($\ge 0.417387$) and every routing, hashing, and truncation loss are proved **unconditionally** in exact rational arithmetic—eliminating the `H-SC` secant-coverage heuristic required by single-list rational-series attacks.
- **Preprocessing (`preprocessing_log2`):** **`79.858190`** G1 reference units (included inside `time_log2`; cold-start base-$u$ comb build + tree broadcast + retained local NTT twiddles + initial pairing/prime checks).
- **Peak Total Storage (`memory_log2_bytes`):** **`94.651586`** (`100.537 TiB` per processor $< 256\text{ TiB} = 2^{48}\text{ B}$ native ARMv8.0-A 48-bit user VA; aggregate storage is physically unrealizable).
- **Nonuniform Advice (`nonuniform_advice_log2_bytes`):** **`0.000000`** (all primes, roots, Kummer basis maps, and CRT constants are constructed online from public $(p, r)$ and charged in setup).

This is an analytical instruction-equivalent cost model, not a measured production break.

---

## Attribution & Novelty

This submission directly ports and adapts **Juho Hanhimäki's** multiplicative-shift cyclic-correlation framework (*Multiplicative-Shift Cyclic Correlation and Bipartite Fourier Grids for Pairing Target-Group Discrete Logarithms*, Dec. 2026; `github.com/juho-hanhimaki/cyclic-correlation-gaussian-period-dlp`)—specifically multiplicative-shift cyclic cross-correlation (Thm 3.1), universal Frobenius-folded CRT-diagonalization with 3-level splitting (Thm 3.2), $\le 14$-mul Kummer $\sigma^2$-eigenbasis conversion (Prop 3.3), $C_4$-free bipartite Paley–Zygmund coverage (Thm 3.5), signed base-$u$ Frobenius combs (Lem 3.8), and Comb-Frobenius Torsor-BSGS (Lem 3.9)—to the CurveSmash `classical-group-work-v2` scalar AArch64 model.

Prior foundations: **Robert Gallant** (ePrint 2010/370) for Type-2 multiplicative-orbit distinguishers and Theorem 9 Gaussian-period characterization; **Gautam Botrel** (`github.com/gbotrel/orbit-batch`, CurveSmash orbit v2–v8) for Frobenius-descended Gaussian periods, distributed CurveSmash cost architecture, and fixed-map `H-FP` calibration; **`grittygrease`** (CurveSmash `67c44011`, `cf03a845`) for the $H(6, 256)$ routing convention and 32-byte hashed record design; and our prior CurveSmash submissions (`witness35` `0fbb91ac`, `secant1` `1810bd54`, `secant-quotient` `b690e97a`, `secant-digit` `e003ed7c`) for the 8th-moment $H(6, 256)$ routing overflow certificate and exact rational verification harness.

**Why this beats the current `91.38` record under strictly weaker assumptions:** Replacing Botrel's $\Theta(r^{1/3}(\log r)^{4/3})$ binary subproduct tree + Newton reciprocal + 12-block overlap-add streaming with Hanhimäki's $\Theta(r^{1/3}\log r)$ 3-level Frobenius-folded cyclic correlation on the $C_4$-free bipartite 6-cycle $C_6$ ($D = 9$ disjoint edge pairs, 6 forward + 6 inverse NTTs) eliminates subproduct trees and Newton inversion completely, drops the `H-SC` secant-coverage heuristic via an unconditional Paley–Zygmund lower bound (`0.417387`), pairs cleanly with 14 deterministic 62-bit Harvey-Shoup Proth primes ($q_s = 9 k_s\cdot 2^{50} + 1 < 2^{62}$, 3-instruction scalar multiply, zero custom assembly), and uses an exact 2-transpose $H(6, 256)$ distributed schedule (`6` byte-hops per inner NTT, `0` outer network hops).

---

## 1. Track Reduction & Input/Output Contract

Use the target profile's signed seed $u = -\text{0xd201000000010000}$, primes $r = u^4 - u^2 + 1$ and $p = (u - 1)^2 r / 3 + u \equiv 7 \pmod{12}$, generators $P_0 \in \mathbb{G}_1$, $Q_0 \in \mathbb{G}_2$, and stipulated `py_ecc` v8.0.0 pairing $e(P, Q) = \texttt{pairing}(Q, P, \texttt{final\_exponentiate=True})$ in $\mathbb{F}_{p^{12}} = \mathbb{F}_p[w]/(w^{12} - 2w^6 + 2)$ with $u_2 = w^6 - 1$.

1. Single-pass $O(1)$-RAM UTF-8 JSON stream over `{"n": n, "A": A, "T": T}` ($1 \le n < r$, charged at $20{,}000\,n$ Ir $= 10\,n$ G1 reference units so $W(n) = T_{\mathrm{core}}/2{,}000 + 10\,n$ holds even under full-sequence reading; auxiliary entries $A_2,\dots,A_n$ are not needed and no Cheon divisibility condition is imposed). Decode `T = A_1` canonically, rejecting duplicate keys, noncanonical encodings, $T = \infty$, off-curve points, or $[r]T \neq \infty$.
2. Compute $g = e(P_0, Q_0) = \texttt{pairing}(Q_0, P_0, \texttt{final\_exponentiate=True})$ and $z = e(T, Q_0) = \texttt{pairing}(Q_0, T, \texttt{final\_exponentiate=True})$. By nondegeneracy, $g$ has exact prime order $r$ and $z = g^s$ for the unique secret $s \in \{1, \dots, r - 1\}$.
3. Recover $s$ via `Cyclic-C6` below.
4. Verify $1 \le s < r$ and $[s]P_0 = T$, and return `{"s": "<64 lowercase hex>"}`. All input decoding, pairings, checks, and output serialization fit inside the `setup` allocation ($< 2^{40}$ Ir).

---

## 2. Algorithm: `Cyclic-C6`

### 2.1 Subgroup, 3-Level Split, and 14 Deterministic Harvey-Shoup Primes
Select the divisor of $r - 1$:
$$d \;=\; 2^{31} \cdot 3 \cdot 19 \cdot 2{,}508{,}409 \cdot 52{,}437{,}899 \;=\; 16{,}100{,}833{,}327{,}870{,}196{,}135{,}755{,}776 \;\approx\; 2^{83.735338}.$$
Let $H = \langle \omega \rangle \le \mathbb{F}_r^\times$ ($\omega = 7^{(r-1)/d} \bmod r$, exact order $d$ certified in `verify.py`). Since $12 = \operatorname{ord}_r(p) \mid d$ and $p \equiv u \pmod r$, the Frobenius $\sigma(x) = x^p$ permutes $H$ and the Gaussian period $T_H(x) = \sum_{h \in H} x^h$ lands in $\mathbb{F}_p$. Set:
- $n = d / 12 = n_1 \cdot n_2$ with $n_1 = 2^{29}$ (exact power of 2) and $n_2 = 19 \cdot 2{,}508{,}409 \cdot 52{,}437{,}899 = 2{,}499{,}178{,}258{,}061{,}129$,
- $P_2 = 9 \cdot 2^{49} = 5{,}066{,}549{,}580{,}791{,}808 \ge 2 n_2 - 1$ (padding factor $P_2 / n_2 = 2.0273$; exact divisibility $n_1 P_2 = 9 \cdot 2^{78} = (9 \cdot 2^{30})\cdot P$ across $P = 2^{48}$ processors).

Construct 14 distinct 62-bit Proth primes $q_s = 9 k_s \cdot 2^{50} + 1 < 2^{62}$ (`PRIMES14` in `verify.py`, each with deterministic Proth witness $a_s^{(q_s-1)/2} \equiv -1 \pmod{q_s}$ and $9 k_s < 2^{12} \ll 2^{50}$). Every $q_s$ satisfies:
1. $4 q_s < 2^{64}$ (Harvey `[0, 4q)` lazy representation fits in unsigned 64-bit registers),
2. $12 \mid (q_s - 1)$, $9 \mid (q_s - 1)$, and $2^{50} \mid (q_s - 1)$ (supports size-12 DFT, length-$n_1 = 2^{29}$ cyclic NTT, and length-$P_2 = 9\cdot 2^{49}$ padded NTT with zero Rader primes),
3. $Q_{\mathrm{CRT}} = \prod_{s=1}^{14} q_s \approx 2^{861.398} > 1000 \cdot d (p - 1)^2$ (**16.26 bits** of deterministic headroom over the exact centered-lift bound $\frac{1}{2} d (p - 1)^2 \approx 2^{844.14}$).

### 2.2 Bipartite 6-Cycle $C_6$ & Multiplicative-Shift Cyclic Cross-Correlation
Sample 6 independent uniform nonzero scalars $\alpha_0, \alpha_1, \alpha_2, \beta_0, \beta_1, \beta_2 \in \mathbb{F}_r^\times$ (64-attempt rejection sampling from 255-bit coins per scalar). Reject if any $\alpha_{u_1}^d \equiv \alpha_{u_2}^d$ ($u_1 \neq u_2$) or $\beta_{v_1}^d \equiv \beta_{v_2}^d$ ($v_1 \neq v_2$) mod $r$. Define the $C_4$-free bipartite 6-cycle $C_6$ with 6 edges (tiles):
$$E(C_6) \;=\; \bigl\{(0,0),\; (0,1),\; (1,1),\; (1,2),\; (2,2),\; (2,0)\bigr\}.$$
For each edge $(u_i, v_i) \in E(C_6)$, define the length-$d$ orbit sequences $A_{u_i}[m] = g^{\alpha_{u_i} \omega^m}$ and $Z_{v_i}[m] = z^{\beta_{v_i} \omega^m}$ ($m \in \mathbb{Z}/d\mathbb{Z}$). By Hanhimäki Theorem 3.1,
$$C_{u_i, v_i}[j] \;:=\; T_H\!\left(g^{\alpha_{u_i} + \beta_{v_i} a \omega^j}\right) \;=\; \sum_{m=0}^{d-1} A_{u_i}[m] \cdot Z_{v_i}[(m + j) \bmod d] \;\in\; \mathbb{F}_p.$$
Each of the 6 vertices requires only its $n = d/12$ Frobenius-orbit representatives $A_{u_i}[0..n-1]$ or $Z_{v_i}[0..n-1]$ (Hanhimäki Theorem 3.2).

### 2.3 Leaf Generation: Tree-Broadcast Base-$u$ Signed Comb & 13-Mul Kummer $\sigma^2$-Eigenbasis
- **Base-$u$ signed comb (Hanhimäki Lemma 3.8):** On BLS12-381, $p \equiv u = -|u| \pmod r$ with $|u| = \text{0xd201000000010000}$ and $r = |u|^4 - |u|^2 + 1$. Any $e \in [0, r-1]$ decomposes in balanced base $|u|$ as $e = \sum_{i=0}^3 c_i |u|^i + c_4 |u|^4$ with $|c_i| \le |u|/2$ and $c_4 \in \{0, 1\}$; folding $|u|^4 \equiv |u|^2 - 1 \pmod r$ and setting $e_i = (-1)^i c_i$ gives $e \equiv \sum_{i=0}^3 e_i u^i \pmod r$ with $|e_i| \le |u|/2 + 1$. Splitting each $e_i = d_{i,0} + 2^{32} d_{i,1}$ yields $|d_{i,0}| \le 2^{31}$ and $|d_{i,1}| \le \text{0x69008000} < 2^{30.72}$ (verified in `verify.py` on 517 boundary + random exponents).
  Node 0 builds the two shared tables $T_0[0..2^{31}]$, $T_1[0..\text{0x69008000}]$ for $g$ and for $z$ ($2\times 3{,}909{,}124{,}096$ $\mathbb{F}_{p^{12}}$ multiplications; $4.10\text{ TiB}$ total) and broadcasts them via a 6-stage $H(6, 256)$ spanning tree to all $P = 2^{48}$ nodes. Each leaf evaluates $g^e = \prod_{i=0}^3 \sigma^i(g^{d_{i,0}} g^{2^{32} d_{i,1}})$ using **7 dense $\mathbb{F}_{p^{12}}$ multiplications**, free cyclotomic inversion ($x^{-1} = \sigma^6(x)$), and 3 Frobenius maps $\sigma^1, \sigma^2, \sigma^3$.
- **13-mul ($\le 14$-mul) Kummer $\sigma^2$-eigenbasis conversion (Hanhimäki Proposition 3.3):** Convert profile polynomial coordinates $\sum_{j=0}^{11} c_j w^j$ to $\mathbb{F}_{p^2}[w]/(w^6 - \xi)$ ($\xi = 1 + u_2$) via $X_{j,0} = c_j + c_{j+6}$, $X_{j,1} = c_{j+6}$ (0 muls). With $\delta = \xi^{(p-1)/6} \in \mathbb{F}_{p^2}^\times$ ($\sigma(w) = \delta w$) and $\gamma = \delta^{p+1} \in \mathbb{F}_p^\times$ (exact order 6), choose normal element $\theta = \sum_{j=0}^5 \alpha_j w^j$ ($\alpha_j = 1 + u_2$ when $\delta^j \in \mathbb{F}_p$, which holds for $j \in \{0, 3\}$, and $\alpha_j = 1$ otherwise). Solving the five $j \ge 1$ $2\times 2$ systems takes $1 + 2 + 2 + 2 + 2 = 9$ $\mathbb{F}_p$-muls plus two 2-mul Good–Thomas $2\times 3$ Winograd size-6 DFTs ($4$ muls) = **13 $\mathbb{F}_p$-muls** for both primal and trace-dual conversions (absorbing $1/6$ into the dual basis; bit-exact verified on actual BLS12-381 $\mathbb{F}_{p^{12}}$ in `verify.py`).

### 2.4 Universal Frobenius-Folded 3-Level NTT & Exact 2-Transpose $H(6, 256)$ Schedule
Let $\kappa \in (\mathbb{Z}/12\mathbb{Z})^\times$ satisfy $p \equiv \omega^{\kappa n} \pmod r$ and $\bar\kappa = \kappa^{-1} \bmod 12$. For each vertex, centered-lift the 12 normal (resp. dual) $\mathbb{F}_p$ coordinates into $[-\frac{p-1}{2}, \frac{p-1}{2}]$, reduce mod each of the 14 primes $q_s$, apply the size-12 channel DFT (forward $\zeta_{12}$ on $A$, scaling $i \neq 0$ by $\gamma_w = \zeta_{12}^{-w\bar\kappa}$ to form $A_w^{\mathrm{rev}}$; conjugate $\zeta_{12}^{-1}$ on $Z$), and store all 6 vertices across all 14 primes in local node RAM (`35.36 TiB/node`; **zero leaf regeneration**).

Index the 2D array $(i_1, i_2) \in [0, n_1) \times [0, P_2)$ with $n_1 = 2^{29}$ and $P_2 = 9 \cdot 2^{49}$ across $P = 2^{48}$ nodes by $p_{\mathrm{node}} = i_2 \bmod 2^{48}$, so each node initially holds $i_1 \in [0, 2^{29})$ and $k_{\mathrm{loc}} \in [0, 18)$ ($i_2 = p_{\mathrm{node}} + k_{\mathrm{loc}} \cdot 2^{48}$; at most $\lceil n_2 / 2^{48} \rceil = 9$ active columns before zero-padding). Process **one CRT prime $q_s$ at a time** across **all 6 edges of $C_6$**, allocating **3 active 1-prime FFT buffers** (`B0, B1, B2`; `2.53 TiB/node`) and **6 simultaneous Explicit-CRT accumulators** (`15.82 TiB/node`): pin column-vertex $0$'s forward spectrum in `B0`, load row-vertex $0$ into `B1`, compute edge $(0,0)$ into `B2`, and then walk $(0,1) \to (1,1) \to (1,2) \to (2,2) \to (2,0)$ by loading each new vertex into the free buffer and multiplying in place into the departing vertex's buffer (`B1` for $(0,1)$ overwriting dead row $0$, `B2` for $(1,1)$ overwriting dead col $1$, `B1` for $(1,2)$ overwriting dead row $1$, `B2` for $(2,2)$ overwriting dead col $2$, and `B0` for $(2,0)$). Every vertex spectrum is computed **once** and reused across both incident edges, yielding exactly 6 forward + 6 inverse = 12 transforms per prime with zero recomputation. For each channel $w \in \{0,\dots,11\}$:

1. **Outer cyclic length-$n_1 = 2^{29}$ twisted NTT (100% local, 0 network hops):** On each active $i_2 < n_2$, twist by $\eta_w^{i_1}$ ($\eta_w^{n_1} = \gamma_w^{-1}$) and run 9 radix-8 stages + 1 radix-4 stage locally.
2. **Inner padded length-$P_2 = 9\cdot 2^{49}$ NTT (exact 2-transpose schedule, 6 byte-hops total):**
   - *Step 2a (3 byte-hops):* Swap the low 24 bits of local $i_1$ with the low 24 bits of $p_{\mathrm{node}} = (p_{\mathrm{hi}}, p_{\mathrm{lo}})$ across 3 dimensions of $H(6, 256)$. Each node now holds $2^5$ values of $i_1$ and $18 \cdot 2^{24} = 9 \cdot 2^{25}$ consecutive stride-$2^{24}$ elements of $i_2$; run 2 radix-3 stages + 8 radix-8 stages + 1 radix-2 stage locally.
   - *Step 2b (3 byte-hops):* Swap the local 24-bit $p_{\mathrm{lo}}$ coordinate directly with $p_{\mathrm{hi}}$ across the remaining 3 dimensions of $H(6, 256)$. Each node now holds all $2^{24}$ values of $p_{\mathrm{hi}}$ locally; run the final 8 radix-8 stages locally.
   - *Pointwise multiply* the two incident vertex spectra into `B2` for $(0,0)$ and in place into the departing vertex's buffer for the remaining 5 edges in cycle order.
   - *Inverse inner NTT:* Run inverse 8 radix-8 stages locally, reverse Step 2b (3 byte-hops), run inverse 25-bit + 2 radix-3 stages locally, reverse Step 2a (3 byte-hops) back to exact initial layout (`verify.py` checks this bijection exhaustively on a scaled toy layout).
3. **Twisted folding & inverse outer NTT:** Shift upper indices $i_2 \in [n_2, 2n_2 - 1)$ by $-n_2$ across $H(6, 256)$ ($\le 6$ byte-hops) and fold $\bmod\,(Y^{n_2} - \eta_w \omega_{n_1}^{m_a})$. Run the inverse outer length-$2^{29}$ twisted NTT locally (0 hops), size-12 IDFT locally, and accumulate into edge $(u_i, v_i)$'s dedicated 50-byte packed Explicit-CRT accumulator (48 B sum $\bmod p$ + 2 B signed Q4.12 quotient; deterministic worst-case rounding error $\le 14 / (2 \cdot 4096) = 0.001709 \ll 0.25$ across all 14 primes), finalizing $C_{u_i, v_i}[j] \bmod p$ on $s = 14$.

### 2.5 Routing, Full-Run Pair Enumeration, and Deterministic Stage-2 Recovery
Hash each of the $6d$ base-field outputs $C_{u_i, v_i}[j] \in \mathbb{F}_p$ with an independent random polynomial hash $\bmod\, q_h = (2^{64}-63)\cdot 2^{128} + 1$ truncated to 168 bits. Pack each record into **32 bytes** (168-bit hash + 88-bit `(tile_id, j)` index; top 48 hash bits select the destination node on $H(6, 256)$). Route all $6d$ records in 6 lockstep Histogram + Pointer-Scatter stages (caps $\lceil 1.01 m_{\mathrm{rec}} \rceil$ per node, $\lceil 11 m_{\mathrm{rec}} / 2560 \rceil$ per outgoing port) and run local 8-pass 16-bit LSD radix sort.

Scan every contiguous equal-168-bit-hash run of length $r_{\mathrm{run}} \ge 2$ locally, computing $c_{\mathrm{run}} = r_{\mathrm{run}}(r_{\mathrm{run}} - 1)/2$ **before** enumerating pairs and accumulating the local saturating count $c_u = \min(\sum c_{\mathrm{run}}, \texttt{VERIFY\_CAP} + 1)$. Run a 6-stage saturating sum-reduction $C_{\mathrm{tot}} = \sum_u c_u$ and abort if $C_{\mathrm{tot}} > \texttt{VERIFY\_CAP} = 2^{20}$; otherwise emit **every unordered pair** $\binom{r_{\mathrm{run}}}{2}$ in every equal-hash run (so alias records sorting between genuine coset records can never hide a true witness).

Gather the $\le 2^{20}$ candidate pairs on Node 0 (freeing all Stage-1 vertex, FFT, CRT, and routing buffers). For each pair $((u_1, v_1, j_1), (u_2, v_2, j_2))$, form $U_1 = g^{\alpha_{u_1}} z^{\beta_{v_1}\omega^{j_1}}$ and $U_2 = g^{\alpha_{u_2}} z^{\beta_{v_2}\omega^{j_2}}$ via the comb tables already in RAM, and run deterministic **Comb-Frobenius Torsor-BSGS** (Hanhimäki Lemma 3.9) with $m_{\mathrm{baby}} = 2^{37}$ and **full 608-byte exact canonical entries** (576 B canonical $\mathbb{F}_{p^{12}}$ coordinates + 8 B baby index + 24 B alignment = `76.00 TiB` on Node 0, sorted locally by radix sort; `80.10 TiB` total with comb tables $< 256\text{ TiB}$) and $m_{\mathrm{giant}} = \lceil n / 2^{37} \rceil = 9{,}762{,}415{,}070{,}552 \approx 2^{43.15}$, using $w^1$-pivot Frobenius canonicalization (falling back to full 12-conjugate comparison if $c_1 = 0$). Whenever $U_1 = U_2^h$ ($h \in H$) and $\Delta = \beta_{v_1}\omega^{j_1} - h\beta_{v_2}\omega^{j_2} \not\equiv 0 \pmod r$, compute $a = (h\alpha_{u_2} - \alpha_{u_1})\Delta^{-1} \bmod r$, verify $g^a = z$, verify $1 \le a < r$ and $[a]P_0 = T$, and return $s = a$ in 64 lowercase hex digits.

---

## 3. Exact Probability Analysis & Disclosed Heuristic

### 3.1 Unconditional Witness Coverage (Zero `H-SC`)
Let $X_{\mathrm{disj}}$ count genuine vertex-disjoint collisions $e_{u_1, v_1, j_1} \equiv h\, e_{u_2, v_2, j_2} \pmod r$ ($h \in H$, nonzero) across the $D = 9$ unordered vertex-disjoint edge pairs of $C_6$.
- **Exact mean:** Each triple $((e_1, e_2), j_1, j_2, h)$ touches 4 independent uniform scalars $(\alpha_{u_1}, \beta_{v_1}, \alpha_{u_2}, \beta_{v_2}) \in (\mathbb{F}_r^\times)^4$, giving $\mathbb{E}[X_{\mathrm{disj}}] = \frac{9 d^3}{r - 1}\bigl(\frac{r - 2}{r - 1}\bigr)^2 = 0.71640537\ldots$.
- **Exact second moment (Hanhimäki Theorem 3.5(2)):** Every distinct pair of witness triples $(\tau, \tau')$ touches $k_{\tau,\tau'} \le 8$ variables and enforces a $2 \times k_{\tau,\tau'}$ homogeneous linear system. Because $C_6$ is **$C_4$-free**, two distinct edge pairs cannot share the same 4-vertex support, so **every** distinct pair $(\tau, \tau')$ has exact rank 2 (zero even-$d$ mirror twins!). Thus each pair has $\le r^{k_{\tau,\tau'} - 2}$ solutions in $(\mathbb{F}_r^\times)^{k_{\tau,\tau'}}$, giving $\mathbb{E}[X_{\mathrm{disj}}^2] \le \mathbb{E}[X_{\mathrm{disj}}] + \bigl(\frac{9 d^3}{r-1}\bigr)^2 \bigl(\frac{r}{r-1}\bigr)^6$.
- **Paley–Zygmund lower bound:**
  $$\Pr[X_{\mathrm{disj}} \ge 1] \;\ge\; \frac{\mathbb{E}[X_{\mathrm{disj}}]^2}{\mathbb{E}[X_{\mathrm{disj}}^2]} \;=\; \mathbf{0.41738717}\ldots$$
- **Guaranteed non-degenerate recovery:** Rejecting $\alpha_{u_1}^d = \alpha_{u_2}^d$ or $\beta_{v_1}^d = \beta_{v_2}^d$ (probability $\le 6d/(r-1) < 1.9 \times 10^{-51}$) makes $\beta_{v_1}\omega^{j_1} - h\beta_{v_2}\omega^{j_2} = 0$ impossible for every disjoint collision.

### 3.2 Sole Disclosed Heuristic: `H-FP` (Period Aliases)
- **Statement (`H-FP`):** For BLS12-381's fixed $(p, r)$ and $d = 16{,}100{,}833{,}327{,}870{,}196{,}135{,}755{,}776$ ($N_C = (r-1)/d \approx 2^{171.12}$), at most $K_{\mathrm{coll}} \le 2^{160}$ unordered pairs of distinct nonzero $H$-cosets collide in $T_H \bmod p$.
- **Scope & motivation:** The base $g = e(P_0, Q_0)$ is fixed across all challenges, so $K_{\mathrm{coll}}$ is a fixed constant of BLS12-381. Over $\mathbb{C}$ all $N_C$ Gaussian periods are distinct; over $\mathbb{F}_p$, random-map heuristics predict $N_C(N_C - 1)/(2p) \approx 2^{-39.5}$ colliding pairs ($2^{199.5}\times$ below our cap $2^{160}$). Under Hanhimäki Proposition 2.2, $K_{\mathrm{coll}} \le v_p([\mathcal{O}_{K_H} : \mathbb{Z}[\eta_1]])$.
- **Limitations & falsifiability:** This is an unproved fixed-instance assumption on the modular reduction of $\eta_c \bmod p$ at $d \approx 2^{83.74}$. A structured modular degeneracy at this specific $d$ yielding $> 2^{160}$ colliding coset pairs would invalidate the Markov candidate-cap bound. `verify.py` calibrates `H-FP` across 10 exhaustive degree-12 finite-field censuses (observing `388` collisions vs `380.605` random-map baseline, ratio `1.0194`); this tests small fields, not the production $d$.
- **Exact pairwise distinct-coset uniformity across all $\binom{6d}{2}$ pairs:** For vertex-disjoint pairs, $e_1, e_2$ are independent uniform in $\mathbb{F}_r^\times$; for shared-vertex $P_3$ pairs, conditioning on the shared vertex makes the two endpoints independent uniform on $\mathbb{F}_r \setminus \{\text{shared}\}$; for within-tile $K_{1,1}$ pairs, $t = \alpha_u/(\beta_v a)$ maps through the Möbius bijection $t \mapsto (t + \omega^{j_1})/(t + \omega^{j_2})$ independently of the uniform coset shift $\beta_v a$. In all three cases, every ordered distinct-coset pair $(c_1, c_2)$ occurs with probability $\le \frac{1}{N_C^2}\bigl(\frac{r}{r-1}\bigr)^2$, bounding expected period aliases across all $\binom{6d}{2}$ pairs by `0.001286`.

### 3.3 Exact Loss Budget (Certified in `verify.py`)
| Event | Exact Rational Upper Bound |
|---|---:|
| Unconditional Paley–Zygmund witness floor $\Pr[X_{\mathrm{disj}} \ge 1]$ | `0.41738717` |
| Degenerate $\alpha^d / \beta^d$ rejection ($\le 6d/(r-1)$) | `1.842e-51` |
| Zero-entry exclusion ($\le 6d/(r-1)$) | `1.842e-51` |
| Markov abort ($C_{\mathrm{tot}} \ge 2^{20}$; $\mathbb{E}[\text{hash FP}] = 12.472$, $\mathbb{E}[\text{period FP}] = 0.0013$, $\mathbb{E}[\text{true}] \le 2.86$) | `1.463e-05` |
| 8th-moment $H(6, 256)$ routing overflow (6 stages, exact Stirling numbers) | `1.496e-09` |
| Bounded 64-try rejection sampling failure | `1.412e-65` |
| **Net conditional success probability lower bound** | **`0.41737254`** ($\ge 0.39$) |

---

## 4. Zero-Omission Scalar ARMv8.0-A Instruction & Memory Budget

All work is summed across all $P = 2^{48}$ scalar ARMv8.0-A processors with zero custom assembly and conservative margins on every kernel:

1. **62-bit Harvey-Shoup arithmetic ($4q_s < 2^{64}$):** One multiply $y = x w \bmod q_s \in [0, 2q_s)$ for $x \in [0, 4q_s)$ takes **3 scalar instructions** (`mul lo, x, w`; `umulh qh, x, w_sh`; `msub y, qh, q, lo`, verified over 5,376 cases across all 14 primes in `verify.py`).
   - *Radix-8 (8 elems, 3 bits):* 24 add/sub + 12 lazy $2q$-clamps (`24` Ir) + 9 Shoup muls (`27` Ir) + 15 paired loads/stores + loop (`25` Ir) = `100` Ir exact $\to$ charged **`120` Ir** (+20% margin = `5.0` Ir/elem/bit).
   - *Radix-4 (4 elems, 2 bits):* `44` Ir exact $\to$ charged **`56` Ir** (+27% margin = `7.0` Ir/elem/bit).
   - *Radix-3 (3 elems):* `18` Ir exact $\to$ charged **`36` Ir** (+100% margin = `12` Ir/elem).
   - *Radix-2 (2 elems, 1 bit):* `14` Ir exact $\to$ charged **`20` Ir** (+43% margin = `10` Ir/elem).
2. **Outer cyclic NTT ($n_1 = 2^{29}$, local):** `27*5 + 2*7 + 12 (twist) + 24 (loop) = 185 Ir/elem/prime` across $12 n_2 n_1$ elements, 14 primes, 12 transforms (6 fwd + 6 inv).
3. **Inner padded NTT ($P_2 = 9\cdot 2^{49}$, distributed):** `24 (2×radix-3) + 48*5 (16×radix-8) + 10 (radix-2) + 96 (6 byte-hops × 16 Ir) + 24 (loop) = 394 Ir/elem/prime` across $12 n_1 P_2$ elements, 14 primes, 12 transforms.
4. **Pointwise multiply & twisted folding:** `18 Ir/bin` across $6\cdot 12 n_1 P_2\cdot 14$ frequency bins; `120 Ir/elem` (6-hop shift + mul/add) across $6\cdot 12 n\cdot 14$ folded elements.
5. **Leaf generation ($6n$ leaves):** `7` dense $\mathbb{F}_{p^{12}}$ muls $\times 20{,}000$ Ir (stipulated reference price) + `15,000` Ir (all 3 Frobenius maps: $\sigma, \sigma^3$ each 4 nontrivial $\mathbb{F}_{p^2}$ constant muls $= 4\cdot 3\cdot 383 = 4{,}596$ Ir, $\sigma^2$ 5 $\mathbb{F}_p$-scalings $= 5\cdot 2\cdot 383 = 3{,}830$ Ir $\implies 13{,}022$ Ir + loads/conjugations) + `2,000` Ir (base-$u$ decomposition & sign handling) + `7,500` Ir (13-mul Kummer $\sigma^2$-eigenbasis @ 383 Ir/$\mathbb{F}_p$-mul) + `8,000` Ir (12 centered lifts mod 14 primes) + `2,500` Ir (14 size-12 Good–Thomas DFTs) = `175,000` Ir $\to$ charged **`180,000` Ir/leaf**.
6. **IDFT, Explicit-CRT, and `P168` hash ($6d$ outputs):** `250` Ir (size-12 IDFT) + `1,800` Ir (14-prime Q4.12 Explicit-CRT + mod $p$) + `450` Ir (`P168` mod $q_h$) = **`2,500` Ir/output**.
7. **Routing & local sort ($6d$ 32B records):** 6 stages of $H(6, 256)$ Histogram + Pointer-Scatter + 8-pass 16-bit local LSD radix sort + full-run pair-count scan = **`3,200` Ir/record**.
8. **Setup & Stage-2 recovery:** Node-0 comb build (`7.82e9` $\mathbb{F}_{p^{12}}$ muls) + 6-stage tree broadcast (`4.10 TiB` to $2^{48}$ nodes) + retained local twiddles = `2^{76.536}` $\mathbb{F}_{p^{12}}$ units (`0.045%` of total). Stage-2 Node-0 exact-key Comb-Frobenius BSGS (`VERIFY_CAP = 2^{20}`, `m_baby = 2^{37}` $\times$ 608 B + local sort + `m_giant = 2^{43.15}`) = `2^{67.61}` $\mathbb{F}_{p^{12}}$ units (`< 10^{-6}` of total).

| Phase | G1 Reference Units ($C = 2{,}000$) | Share | $\log_2$ Units |
|---|---:|---:|---:|
| 3-Level Harvey-Shoup NTT (12 transforms × 14 primes) | `1.3305e+27` | 54.59% | `90.104` |
| Leaf generation (base-$u$ comb + 3 Frob + 13-mul Kummer + DFT12) | `7.2454e+26` | 29.73% | `89.227` |
| Routing & local LSD radix sort (`H(6, 256)`, 32B recs) | `1.5457e+26` | 6.34% | `86.998` |
| Size-12 IDFT + 14-prime Q4.12 Explicit-CRT + `P168` hash | `1.2076e+26` | 4.96% | `86.642` |
| Twisted folding mod $(Y^{n_2} - \eta)$ + shift | `8.1148e+25` | 3.33% | `86.069` |
| Pointwise frequency multiply | `2.4677e+25` | 1.01% | `84.351` |
| Cold setup (comb build + broadcast + twiddles) | `1.0956e+24` | 0.05% | `79.858` |
| Stage-2 Node-0 exact-key Comb-Frobenius Torsor-BSGS | `2.2537e+21` | 0.00% | `70.933` |
| Input JSON stream ($10\,n$ at $n = 2^{20}$) | `1.0486e+07` | 0.00% | `23.322` |
| **Total $W(2^{20})$ (exact)** | **`2.4373e+27`** | **100.00%** | **`90.977329`** |
| **Claimed Score (`4551 / 50`, +3.00% reserve)** | — | — | **`91.020000`** |

**Reconciled Peak Per-Node Storage (One Consistent Prime-by-Prime Schedule):** 6 stored vertices across all 14 primes (`35.36 TiB`) + 3 active 1-prime FFT buffers (`2.53 TiB`, rolling around $C_6$ with vertex 0 pinned) + 6 simultaneous Q4.12 Explicit-CRT accumulators (`15.82 TiB`) + base-$u$ comb (`4.10 TiB`) + retained local NTT twiddles across all 14 primes (`0.50 TiB`, $>2.9\times$ actual `0.17 TiB`) + double-buffered 32B routing buffers (`42.22 TiB`) = **`100.537 TiB`** (`< 39.3%` of 256 TiB 48-bit VA). Stage-2 Node-0 exact-key BSGS (`2^{37} \times 608\text{ B} = 76.00\text{ TiB}` + `4.10 TiB` comb = `80.10 TiB`, after freeing Stage-1 buffers) sits strictly below the Stage-1 peak. Total across $2^{48}$ nodes: $2^{94.6516}$ bytes.

---

## 5. Executable Verification Summary (`verify.py`)

Pure Python 3 stdlib (`checks_ok = true`, ~4.5 s):
1. Certifies exact BLS12-381 invariants, divisor $d$, order-$d$ generator $\omega$, all 14 deterministic Proth primes ($Q_{\mathrm{CRT}}$ 16.26-bit headroom), exact unconditional Paley–Zygmund witness floor (`0.417387`), and exact conditional success floor (`0.417373 > 0.39`).
2. Certifies the exact integer score inequality $T^{50} \le 2{,}000^{50} \cdot 2^{4551}$ and reconciled peak RAM bound (`100.537 TiB < 256 TiB`).
3. Verifies 3-instruction 62-bit Harvey-Shoup multiply (5,376 cases across all 14 primes), BLS12-381 base-$u$ signed $(32+31)$-bit decomposition (517 cases), 13-mul Kummer $\sigma^2$-eigenbasis primal & dual maps on actual BLS12-381 $\mathbb{F}_{p^{12}}$ (96 Frobenius traces), 14-prime Q4.12 Explicit-CRT on 381-bit BLS12-381 inner products (asserting sampled error $\le 14/8192 = 0.001709 \ll 0.25$ deterministic bound), and the 2-transpose distributed bijection.
4. Executes full **blind end-to-end `Cyclic-C6` discrete-log recovery** on the genuine degree-12 toy BLS12 curve $u = -56$ ($r = 9{,}831{,}361$, $p = 10{,}647{,}363{,}907$, same tower $\mathbb{F}_p[w]/(w^{12} - 2w^6 + 2)$, $d = 120 = 12\cdot 2\cdot 5$, $P_2 = 18$), matching all 720 correlation outputs bit-for-bit against direct Gaussian periods and recovering 4/4 blind secrets via Comb-Frobenius Torsor-BSGS.
5. Runs a 10-field exhaustive degree-12 `H-FP` calibration census (`388` observed vs `380.605` random baseline, ratio `1.0194`).
