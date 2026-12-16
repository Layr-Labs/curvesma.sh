# bn254-pairing-inversion Gate-Free 0LP (6,2) C6-STNFS (`<= 2^108.50`)

## 1. Claim & Parameters
- **Target:** Given $P_0 \in G_1$ and $z \in G_T \subset \mathbb{F}_{p^{12}}^*$ on BN254, recover $Q \in G_2$ with $e(P_0, Q) = z$ by computing $g = e(P_0, Q_0)$, solving $g^x = z$ via `(6, 2)` C6-STNFS, and returning $Q = [x] Q_0$ (`w_verify = 6,000` units covering setup pairing, $G_2$ scalar mul, and verification pairing).
- **Cost Unit:** `C = 20,000` scalar AArch64 integer instructions/unit (`exploratory-v1`).
- **BN254 Parameters:**
  - $u = \text{0x44e992b44a6909f1}$ (`63` bits), $p(u) = 36u^4 + 36u^3 + 24u^2 + 6u + 1$ (`254` bits), $r(u) = 36u^4 + 36u^3 + 18u^2 + 6u + 1$ (`254` bits).
  - Sextic tower $h(t) = t^6 + t^5 + t^4 + t^3 + t^2 + t + 1$ irreducible mod $p$, `(6, 2)` C6-STNFS with `LF = LG = LP_BOUND = 58` (**0LP**: zero large-prime graph/filtering yield assumptions), `S_SCHIROKAUER = 28`, `A_SIEVE = 576`.
- **Claimed Bound:** Gate-free global-meter cap `W_cap = 2^108.50` (`e_run = 2^106.8580 <= 2^108.50`) with `p_gate = 1.0` and Markov/union-bound success probability `lo_run = 0.6474 >= 0.45 > 0.39`.

## 2. 0LP Relation Collection, Cofactorization & Linear Algebra
- **No Large-Prime Filtering Assumptions (0LP):** Every surviving relation is directly `2^58`-smooth on both sides (`pf = dickman_rho(cof_nf / 58)`, `pg = dickman_rho(cof_ng / 58)`). Thus `raw_rels_req = m_req = 1.2 * fb` (20% oversampling over `fb = 2^{53.17}`), requiring zero 1LP collision-graph conversion assumptions.
- **Sieve Volume & Box Check:** `v_box = 2^{109.4010} >= 1.5 * v_req = 2^{106.5103}`.
- **Explicit Itemized Pricing:**
  - `insns_sieve = 6 (setup) + 3 * ceil(ln(58/8)) (Mertens log-sieve = 6) + 9 (norm-bound test) + 24 (cache/DRAM) = 45` insns/pt (`w_sieve = 2^{97.1295}` units).
  - Survivor cofactorization is charged **separately** at `400` insns/candidate across `1.5 * m_req` candidates (`w_cofac`), plus `48` insns/relation deduplication (`w_filter`).
  - **Counted Linear Algebra (`la_mac.s`):** Block Wiedemann (`B = 4`) on `n_mat = fb + 28` rows/cols with `24` nonzeros/row: `24 * (33 [la_mac.s] + 18 [idx/load]) + 12 [reduce] + 28 * 196 = 6,724` insns/row plus `m_req * 28 * 255 * 144` Schirokauer evaluation, giving `w_la = 2^{106.7690}` units. All `S = 28` Schirokauer residues are stored in RAM (`peak_mem_log2 = 64.1912 <= 66.0`).

## 3. Complete Special-q Descent to Factor Base (`2^58`)
- **Production-Bit Boot LLL:** Exact integer LLL on full 254-bit `P_VAL` outputs `measured_boot_norm_bits = 1922.21` (verified via exact unimodular `det_exact_int`). ECM at `B_BOOT = 180` factors into primes `<= 2^180` (`w_boot = 2^{99.0153}` units).
- **Multi-Level Descent (`DESCENT_LEVELS = [110, 78, 58]`):**
  - Two-sided descent LLL runs at `58b`, `78b`, `110b` (`descent_cf_offset = 236.74`, `descent_cg_offset = 400.10`).
  - Every level uses pure `dickman_rho(nf_lv / b_next) * dickman_rho(ng_lv / b_next)` and `tf = ceil(ln(1000 * nodes))` trials per node so the union bound across the entire descent tree is `p_desc_fail < 0.004`.
  - The final level terminates at `b_next = 58 = LF = LG`, so every terminal prime ideal lies directly in the solved factor base (`<= 2^58`). `w_descent = 2^{101.5347}` units (`2 * (w_boot + w_descent)` charged for two-sided target + generator descent).

## 4. Gate-Free Global Markov Success (`>= 0.6474 > 0.39`)
- **No `K_GATE` Scaling:** `k_gate = 2^64`, `p_gate = 1.0`.
- **Global-Meter Markov Bound:** With `W_cap = 2^108.50` and `E[W_run] = 2^106.8580`, Markov's inequality bounds timeout failure at `E[W_run] / W_cap = 0.3204`. Together with `p_boot_fail = 0.03` and `p_desc_fail <= 0.0022`, `lo_run = 0.6474 >= 0.45 > 0.39`.

## 5. Executable Verification Summary (`experiment.py`)
Running `python3 -B experiment.py` verifies:
1. BN254 `p`, `r`, irreducible `h(t)` and `g(y)`, and exact 254-bit Bareiss LLL boot norm (`1922.21` bits).
2. `40` special-q norm divisibility samples and `2`-sided descent LLL offsets (`236.74`, `400.10`).
3. Real toy `Phi_7` tower relation collection (`B_toy = 97`, `37` smooth relations), 2-core singleton pruning (`34` rows, `10` cols), and exact `F_65521` Gaussian-elimination rank (`9 = 10 - 1`).
4. `20/20` trials of `120 x 100` homogeneous sparse + Schirokauer `GF(p)` matrices achieving full `n_cols - 1` rank, `la_mac.s` 33-insn inner loop audit, and exact 0LP ledger (`e_run_log2 = 106.8580 <= 108.50`, `peak_mem_log2 = 64.1912 <= 66.0`, `lo_run = 0.6474`).
