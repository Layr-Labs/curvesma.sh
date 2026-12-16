# bn254-pairing-inversion Gate-Free 0LP (6,2) C6-STNFS (`<= 2^108.60`)

## 1. Claim & Parameters
- **Target:** Recover $x \in [0, r-1]$ from $z = g^x \in G_T \subset \mathbb{F}_{p^{12}}^*$ on BN254.
- **Cost Unit:** `C = 20,000` scalar AArch64 integer instructions/unit (`exploratory-v1`).
- **BN254 Parameters:**
  - $u = \text{0x44e992b44a6909f1}$ (`63` bits), $p(u) = 36u^4 + 36u^3 + 24u^2 + 6u + 1$ (`254` bits), $r(u) = 36u^4 + 36u^3 + 18u^2 + 6u + 1$ (`254` bits).
  - Sextic tower $h(t) = t^6 + t^5 + t^4 + t^3 + t^2 + t + 1$ irreducible mod $p$, `(6, 2)` C6-STNFS with `LF = LG = LP_BOUND = 58` (**0LP**: zero large-prime graph/filtering yield assumptions), `S_SCHIROKAUER = 28`, `A_SIEVE = 576`.
- **Claimed Bound:** Gate-free global-meter cap `W_cap = 2^108.60` (`e_run = 2^107.3955 <= 2^108.60`) with `p_gate = 1.0` and 2-sided union-bound Markov success probability `lo_run = 0.5446 >= 0.50 (> 0.39)`.

## 2. 0LP Relation Collection, Cofactorization & Linear Algebra (Counted AArch64 Assembly)
- **No Large-Prime Filtering Assumptions (0LP):** Every surviving relation is directly `2^58`-smooth on both sides (`pf = dickman_rho(cof_nf / 58)`, `pg = dickman_rho(cof_ng / 58)`). Thus `raw_rels_req = m_req = 1.2 * fb` (20% oversampling over `fb = 2^{53.17}`), requiring zero 1LP collision-graph conversion assumptions.
- **Sieve Volume & Box Check:** `v_box = 2^{109.4790} >= 1.5 * v_req = 2^{105.4832}`.
- **Counted AArch64 Sieve & Cofactorization (`sieve_cofac.s`):**
  - `_sieve_line` (`L_sieve_loop`, `6` insns/hit) across `ceil(ln(58/8)) = 3` Mertens hits/pt + `_sieve_scan` (`L_scan_loop`, `8` insns/pt) + `6` setup + `24` cache/DRAM = `56` insns/pt (`w_sieve = 2^{96.8394}` units).
  - Survivor cofactorization is charged **separately** using `_cofac_rho_step` (`L_rho_loop`, `13` insns/step): `300` trial division + `2 * 40 * 13 = 1,040` 64-bit Montgomery Pollard-rho steps = `1,340` insns/candidate across `1.5 * m_req` candidates (`w_cofac`), plus `48` insns/relation deduplication (`w_filter`).
- **Counted Block Wiedemann Linear Algebra (`la_mac.s` + `_bw_vec_axpy`):**
  - Row weight `nnz_per_row = round(2 * (ln(58 * ln 2) + gamma + 1) + 13) = 24` derived from Mertens' sum over `2^58`-smooth `f/g` norms plus conditioned smoothness bias (calibrated on the genuine miniature `(4, 2)` tower, `toy_mean_nnz_ideals = 4.72`).
  - Block Wiedemann (`B = 4`) on `n_mat = fb + 28` rows/cols across `3 * n_mat^2` SpMVs (`2*n_mat` Krylov + `1*n_mat` evaluation): `24 * (33 [la_mac.s] + 18 [idx/load]) + 12 [reduce] + 28 * 196 + 16 * 9 [_bw_vec_axpy] = 6,868` insns/row plus `m_req * 28 * 255 * 144` Schirokauer evaluation, giving `w_la = 2^{107.3845}` units. All `S = 28` Schirokauer residues are stored in RAM (`peak_mem_log2 = 64.1912 <= 66.0`).

## 3. Algebraic Boot Reduction & Complete Special-q Descent (`[180, 110, 78, 58]`)
- **End-to-End Boot Reduction:** Given arbitrary $z = g^x \in G_T \subset \mathbb{F}_{p^{12}}^*$ and uniform $k \in [0, r-1]$, $w = z \cdot g^k = w_0(t) + w_1(t) y$ projects to $q_{\text{boot}}(t) = w_0(t) w_1(t)^{-1} \in \mathbb{F}_{p^6}$ (since $\gcd(r, p^6 - 1) = 1$, $w_1(t) \in \mathbb{F}_{p^6}^*$ has zero virtual log mod $r$). 12D LLL on $\{A(t) \equiv B(t) q_{\text{boot}}(t) \pmod{p, h(t)}\}$ produces short $(A, B)$ with $(A + By)^{p^6 - 1} = w^{p^6 - 1}$ in $\mathbb{F}_{p^{12}}^*$, verified explicitly in 254-bit arithmetic. Running $T_{\text{boot}} = \lceil \ln(100) / p_{\text{smooth}} \rceil$ independent $k$ trials bounds boot failure at `p_boot_fail <= 0.01` per side (`2 * p_boot_fail <= 0.02`).
- **Production-Bit Boot & Descent LLL:** Exact 254-bit boot LLL outputs `measured_boot_norm_bits = 1916.05`; ECM at `B_BOOT = 180` gives `w_boot = 2^{99.1944}` units. Two-sided descent LLL is measured across **all** descent levels `[58, 78, 110, 180]` (`descent_cf_offset = 153.62`, `descent_cg_offset = 403.59`), with `tf = ceil(ln(2000 * nodes))` trials per node (`2 * p_desc_fail < 0.002`, `w_descent = 2^{93.1677}` units, charged twice for generator + target).

## 4. Gate-Free 2-Sided Union-Bound Markov Success (`0.5446 >= 0.50 > 0.39`)
- **No `K_GATE` Scaling:** `k_gate = 2^64`, `p_gate = 1.0`.
- **2-Sided Union Bound:** With `W_cap = 2^108.60` and `E[W_run] = 2^107.3955`, Markov's inequality bounds timeout failure at `E[W_run] / W_cap = 0.4339`. Subtracting `2 * (p_boot_fail + p_desc_fail)` for both generator and target sides gives `lo_run = 1 - 0.4339 - 2 * (0.0100 + 0.0007) = 0.5446 >= 0.50 > 0.39`.

## 5. Executable Verification Summary (`experiment.py`)
Running `python3 -B experiment.py` verifies:
1. BN254 `p`, `r`, irreducible `h(t)`, `g(y)`, exact 254-bit `F_{p^12}` $G_T$ boot reduction `(A + B*y)^(p^6-1) == (z*g^k)^(p^6-1)`, and boot LLL norm (`1916.05` bits).
2. `40` special-q norm divisibilities and 2-sided descent LLL across `[58, 78, 110, 180]` bits (`153.62`, `403.59`).
3. Genuine miniature `(4, 2)` tower (`t^2+1`, `p=11`, `r=61 | 11^4-1`, `gcd(61, 11^2-1)=1`, `y^2-(t+1)`): empirical joint smoothness calibration (`8.8e-5 >= 1.0e-6` Dickman), `2`-core pruning (`47` rows, `44` cols, `toy_mean_nnz_ideals = 4.72`), exact **1-D kernel** (`rank = 43 == 44 - 1`, `nullity = 1` mod `61`), and **`10/10` exact discrete-log recoveries** in $G_T(\mathbb{F}_{11^4})$.
4. Counted AArch64 assembly audit (`la_mac.s`: `33` insns; `sieve_cofac.s`: `6`, `8`, `13`, `9` insns) and exact 0LP ledger (`e_run_log2 = 107.3955 <= 108.60`, `peak_mem_log2 = 64.1912 <= 66.0`, `lo_run = 0.5446`).
