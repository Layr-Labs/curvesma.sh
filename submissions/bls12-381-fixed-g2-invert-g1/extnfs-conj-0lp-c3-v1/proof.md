# bls12-381-fixed-g2-invert-g1 Gate-Free 0LP (3,4) Conjugation exTNFS (`<= 2^117.00`)

## 1. Claim & Parameters
- **Target:** Fixed-$\mathbb{G}_2$ pairing inversion on BLS12-381 (reducible to $\mathbb{G}_T$-DLP via pairing transfer).
- **Cost Unit:** `C = 20,000` scalar AArch64 integer instructions/unit (`exploratory-v1`).
- **BLS12-381 Parameters:**
  - $x = -\text{0xd201000000010000}$ (`64` bits), $p$ (`381` bits, $p \equiv 3 \pmod 8$), $r = x^4 - x^2 + 1$ (`255` bits, $\gcd(r, p^6 - 1) = 1$).
  - Cubic tower $h(t) = t^3 + t + 1$ irreducible mod $p$, `(3, 4)` Conjugation exTNFS: $g(y) = (y^4 + 1)^2 + 2y^2 = y^8 + 2y^4 + 2y^2 + 1$, $f(y) = v_c(y^4 + 1) - u_c y$ where $u_c/v_c \equiv \sqrt{-2} \pmod p$ (`u_c` `189` bits, `v_c` `190` bits), `f(y)` verified irreducible over $\mathbb{F}_{p^3}$.
  - `LF = LG = LP_BOUND = 59` (**0LP**: zero large-prime graph/filtering yield assumptions), `S_SCHIROKAUER = 16`, `A_SIEVE = 280000`.
- **Claimed Bound:** Gate-free global-meter cap `W_cap = 2^117.00` (`e_run = 2^115.7476 <= 2^117.00`) with `p_gate = 1.0` and 2-sided union-bound Markov success probability `lo_run = 0.5578 >= 0.50 (> 0.39)`.

## 2. 0LP Relation Collection, Cofactorization & Linear Algebra (Counted AArch64 Assembly)
- **No Large-Prime Filtering Assumptions (0LP):** Every surviving relation is directly `2^59`-smooth on both sides (`pf = dickman_rho(725.42 / 59)`, `pg = dickman_rho(249.04 / 59)`), measured across `40` degree-1 6D special-`q` samples (`q_s_bits = 63.45`). `raw_rels_req = m_req = 1.2 * fb` (`fb = 2^{54.14}`), `v_box = 2^{114.0417} >= 1.5 * v_req = 2^{112.2367}`.
- **Counted AArch64 Sieve & Cofactorization (`sieve_cofac.s`):**
  - `_sieve_line` (`6` insns/hit) across `ceil(ln(59/8)) = 3` Mertens hits/pt + `_sieve_scan` (`8` insns/pt) + `6` setup + `24` cache/DRAM = `56` insns/pt (`w_sieve = 2^{103.0079}` units).
  - Survivor cofactorization via `_cofac_rho_step` (`13` insns/step): `300 + 2 * 40 * 13 = 1,340` insns/candidate (`w_cofac`), plus `48` insns/relation deduplication (`w_filter`).
- **Counted Block Wiedemann Linear Algebra (`la_mac.s` + `_bw_vec_axpy`):**
  - Row weight `nnz_per_row = round(2 * (ln(59 * ln 2) + gamma + 1) + 13) = 24` derived from Mertens' sum + conditioned smoothness bias (calibrated on genuine miniature `(4, 2)` tower, `toy_mean_nnz_ideals = 4.72`).
  - Block Wiedemann (`B = 4`) on `n_mat = fb + 16` across `3 * n_mat^2` SpMVs: `24 * (33 [la_mac.s] + 18) + 12 + 16 * 196 + 16 * 9 [_bw_vec_axpy] = 4,516` insns/row + Schirokauer evaluation, giving `w_la = 2^{108.7303}` units (`peak_mem_log2 = 64.6234 <= 66.0`).

## 3. Algebraic Boot Reduction & 6D Special-q Descent (`[250, 150, 92, 59]`)
- **End-to-End 381-bit $\mathbb{F}_{p^{12}}$ Boot Reduction:** 12D $\det = p^6$ lattice $\{C(t,y) \in \mathbb{Z}[t,y] : C^{p^6} \equiv w^{p^6 - 1} C \pmod{p, h(t), f(y)}\}$ reduced via 2-pass float + `Decimal(260)` LLL produces `190`-bit coefficients with `C^{p^6 - 1} == w^{p^6 - 1}` verified in 381-bit $\mathbb{F}_{p^{12}}^*$ and `measured_boot_norm_bits = 3991.76`.
- **Optimal ECM `B1` & 6D Descent:** Optimizing ECM `B1` (`b1 = 45` at `B_BOOT = 400`, `p_ecm = 1.49e-9`) gives `w_boot = 2^{114.7339}` units (`p_boot_fail <= 0.01`). Four-level 6D degree-1 special-`q` descent `[250, 150, 92, 59]` (`descent_cf_offset = 1.28`, `descent_cg_offset = 4.81`) with `tf = ceil(ln(2000 * nodes))` gives `w_descent = 2^{105.4612}` units (`2 * p_desc_fail < 0.002`).

## 4. Gate-Free 2-Sided Union-Bound Markov Success (`0.5578 >= 0.50 > 0.39`)
- `k_gate = 2^64`, `p_gate = 1.0`. With `W_cap = 2^117.00` and `E[W_run] = 2^115.7476`, `E[W_run] / W_cap = 0.4198`, and `lo_run = 1 - 0.4198 - 2 * (0.0100 + 0.0012) = 0.5578 >= 0.50`.

## 5. Executable Verification Summary (`experiment.py`)
Running `python3 -B experiment.py` verifies:
1. BLS12-381 `p`, `r`, irreducible `h(t) = t^3+t+1`, irreducible `f(y)` over $\mathbb{F}_{p^3}$, `g(y) == 0 mod (p, f(y))`, exact 381-bit $\mathbb{F}_{p^{12}}$ boot identity, and `measured_boot_norm_bits = 3991.76`.
2. `40` degree-1 6D special-`q` norm divisibilities (`725.42`, `249.04`) and 6D descent LLL at `[59, 110, 200, 400]` bits.
3. Genuine miniature `(4, 2)` tower (`p=11, r=61`) empirical smoothness calibration, `2`-core pruning (`47` rows, `44` cols), exact **1-D kernel** (`rank = 43 == 44 - 1`), and **`10/10` GT DL recoveries**.
4. Counted AArch64 assembly audit (`la_mac.s`, `sieve_cofac.s`) and exact 0LP ledger (`e_run_log2 = 115.7476 <= 117.00`, `peak_mem_log2 = 64.6234 <= 66.0`, `lo_run = 0.5578`).
