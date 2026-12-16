# bn254-pairing-inversion Gate-Free 0LP (6,2) C6-STNFS (`<= 2^108.50`)

## 1. Claim & Parameters
- **Target:** Given $P \in E(\mathbb{F}_p)[r]$ and $z \in G_T$, invert the optimal Ate pairing (or recover $x$ for $z = e(P, Q)^x$) on BN254 (`w_verify = 6000.0` units).
- **Cost Unit:** `C = 20,000` scalar AArch64 integer instructions/unit (`exploratory-v1`).
- **BN254 Parameters:**
  - $u = \text{0x44e992b44a6909f1}$ (`63` bits), $p(u) = 36u^4 + 36u^3 + 24u^2 + 6u + 1$ (`254` bits), $r(u) = 36u^4 + 36u^3 + 18u^2 + 6u + 1$ (`254` bits).
  - Sextic tower $h(t) = t^6 + t^5 + t^4 + t^3 + t^2 + t + 1$ irreducible mod $p$, `(6, 2)` C6-STNFS with `LF = LG = LP_BOUND = 58` (**0LP**: zero large-prime graph/filtering yield assumptions), `S_SCHIROKAUER = 28`, `A_SIEVE = 576`.
- **Claimed Bound:** Gate-free global-meter cap `W_cap = 2^108.50` (`e_run = 2^107.3626 <= 2^108.50`) with `p_gate = 1.0` and Markov/union-bound success probability `lo_run = 0.5134 >= 0.45 > 0.39`.

## 2. 0LP Relation Collection, Cofactorization & Linear Algebra
- **No Large-Prime Filtering Assumptions (0LP):** Every surviving relation is directly `2^58`-smooth on both sides (`pf = dickman_rho(cof_nf / 58)`, `pg = dickman_rho(cof_ng / 58)`). Thus `raw_rels_req = m_req = 1.2 * fb` (20% oversampling over `fb = 2^{53.17}`), requiring zero 1LP collision-graph conversion assumptions.
- **Sieve Volume & Box Check:** `v_box = 2^{109.4790} >= 1.5 * v_req = 2^{105.4832}`.
- **Explicit Itemized Pricing:**
  - `insns_sieve = 6 (loop/base setup) + 3 * ceil(ln(58/8)) = 9 (Mertens log-sieve updates) + 9 (norm-bound threshold test) + 24 (L1/L2 cache & DRAM) = 48` insns/pt (`w_sieve = 2^{96.6874}` units).
  - Survivor cofactorization is charged **separately** at `1,200` insns/candidate (`300` trial division + `450` 64-bit Montgomery Pollard-rho/P-1 on `f`-side + `450` on `g`-side) across `1.5 * m_req` candidates (`w_cofac`), plus `48` insns/relation deduplication (`w_filter`).
  - **Counted Linear Algebra (`la_mac.s`):** Block Wiedemann (`B = 4`) on `n_mat = fb + 28` rows/cols with `24` nonzeros/row (Mertens' bound on `2^58`-smooth `f/g` norms): `24 * (33 [la_mac.s] + 18 [idx/load]) + 12 [reduce] + 28 * 196 = 6,724` insns/row across `3 * n_mat^2` SpMVs (`2*n_mat` Krylov + `1*n_mat` evaluation) plus `m_req * 28 * 255 * 144` Schirokauer evaluation, giving `w_la = 2^{107.3539}` units. All `S = 28` Schirokauer residues are stored in RAM (`peak_mem_log2 = 64.1912 <= 66.0`).

## 3. Algebraic Boot Reduction & Complete Special-q Descent (`[180, 110, 78, 58]`)
- **End-to-End Boot Reduction:** Given arbitrary $z = g^x \in G_T \subset \mathbb{F}_{p^{12}}^*$ and uniform $k \in [0, r-1]$, $w = z \cdot g^k = w_0(t) + w_1(t) y$ projects to $q_{\text{boot}}(t) = w_0(t) w_1(t)^{-1} \in \mathbb{F}_{p^6}$ (since $\gcd(r, p^6 - 1) = 1$, $w_1(t) \in \mathbb{F}_{p^6}^*$ has zero virtual log mod $r$). 12D LLL on $\{A(t) \equiv B(t) q_{\text{boot}}(t) \pmod{p, h(t)}\}$ produces short $(A, B)$ with $(A + By)^{p^6 - 1} = w^{p^6 - 1}$ in $\mathbb{F}_{p^{12}}^*$, verified explicitly in 254-bit arithmetic. Running $T_{\text{boot}} = \lceil \ln(1/0.03) / p_{\text{smooth}} \rceil$ independent $k$ trials bounds boot failure at $(1 - p_{\text{smooth}})^{T_{\text{boot}}} \le 0.03$.
- **Production-Bit Boot & Descent LLL:** Exact 254-bit boot LLL outputs `measured_boot_norm_bits = 1916.05`; ECM at `B_BOOT = 180` gives `w_boot = 2^{98.8062}` units. Two-sided descent LLL is measured across **all** descent levels `[58, 78, 110, 180]` (`descent_cf_offset = 153.62`, `descent_cg_offset = 403.59`), with `tf = ceil(ln(1000 * nodes))` trials per node (`p_desc_fail < 0.004`, `w_descent = 2^{93.0153}` units, charged twice for generator + target).

## 4. Gate-Free Global Markov Success (`0.5134 > 0.39`)
- **No `K_GATE` Scaling:** `k_gate = 2^64`, `p_gate = 1.0`.
- **Global-Meter Markov Bound:** With `W_cap = 2^108.50` and `E[W_run] = 2^107.3626`, Markov's inequality bounds timeout failure at `E[W_run] / W_cap = 0.4546`. Combined with `p_boot_fail <= 0.03` and `p_desc_fail <= 0.0020`, `lo_run = 0.5134 >= 0.45 > 0.39`.

## 5. Executable Verification Summary (`experiment.py`)
Running `python3 -B experiment.py` (with inlined `LA_MAC_ASM` fallback) verifies:
1. BN254 `p`, `r`, irreducible `h(t)`, `g(y)`, exact 254-bit `F_{p^12}` $G_T$ boot reduction `(A + B*y)^(p^6-1) == (z*g^k)^(p^6-1)`, and boot LLL norm (`1916.05` bits).
2. `40` special-q norm divisibilities and 2-sided descent LLL across `[58, 78, 110, 180]` bits (`153.62`, `403.59`).
3. Genuine miniature `(4, 2)` tower `(f, g)` relation collection (`79` smooth relations), prime-ideal splitting + Schirokauer columns mod `17`, 2-core pruning (`79` rows, `46` cols, rank `29` mod `17`), plus `20/20` trials of `120 x 100` homogeneous sparse (`24` nnz/row) + `S = 28` Schirokauer `GF(65521)` matrices achieving full `99 = 100 - 1` rank.
4. `la_mac.s` 33-insn inner loop audit and exact 0LP ledger (`e_run_log2 = 107.3626 <= 108.50`, `peak_mem_log2 = 64.1912 <= 66.0`, `lo_run = 0.5134`).
