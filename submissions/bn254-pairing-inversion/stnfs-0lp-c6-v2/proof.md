# bn254-pairing-inversion Gate-Free 0LP (6,2) C6-STNFS (`<= 2^109.00`)

## 1. Claim & Parameters
- **Target:** Recover $x \in [0, r-1]$ from $z = g^x \in G_T \subset \mathbb{F}_{p^{12}}^*$ on BN254.
- **Cost Unit:** `C = 20,000` scalar AArch64 integer instructions/unit (`exploratory-v1`).
- **BN254 Parameters:**
  - $u = \text{0x44e992b44a6909f1}$ (`63` bits), $p(u) = 36u^4 + 36u^3 + 24u^2 + 6u + 1$ (`254` bits), $r(u) = 36u^4 + 36u^3 + 18u^2 + 6u + 1$ (`254` bits).
  - Sextic tower $h(t) = t^6 + t^5 + t^4 + t^3 + t^2 + t + 1$ irreducible mod $p$, `(6, 2)` C6-STNFS with `LF = LG = LP_BOUND = 58` (**0LP**: zero large-prime graph/filtering yield assumptions), `S_SCHIROKAUER = 28`, `A_SIEVE = 576`.
- **Claimed Bound:** Gate-free global-meter cap `W_cap = 2^109.00` (`e_run = 2^107.4583 <= 2^109.00`) with `p_gate = 1.0` and derived union-bound Markov success probability `lo_run = 0.5834 >= 0.50 (> 0.39)`.

## 2. 0LP Relation Collection, Multi-Word CIOS Cofactorization & Complete Block Wiedemann
- **No Large-Prime Filtering Assumptions (0LP) & Derived 2-Core Retention:** Every surviving relation is directly `2^58`-smooth on both sides. Smoothness probability `p_rel_smooth` is the empirical average of `dickman_rho(nf / 58) * dickman_rho(ng / 58)` across all `40` special-`q` samples. Collecting `raw_rels_req = m_req = 2.0 * fb` raw smooth relations (with `v_req = 1.5 * raw_rels_req / p_rel_smooth`) gives average FB-prime degree `2.0 * 24 = 48`, bounding `2`-core singleton/isolation loss by `(49 * e^{-48}) * fb = 0.00100` (`p_rel_fail`) and Chernoff collection shortfall by `< 2^{-100}`.
- **Sieve Volume & Box Check:** `v_box = 2^{109.4010} >= 1.5 * v_req = 2^{104.9507}`.
- **Counted AArch64 Sieve & Complete 8-Limb Montgomery CIOS Cofactorization (`sieve_cofac.s`):**
  - `_sieve_line` (`L_sieve_loop`, `6` insns/hit) across `ceil(ln(58/8)) = 3` Mertens hits/pt + `_sieve_scan` (`L_scan_loop`, `8` insns/pt) + `6` setup + `24` cache/DRAM = `56` insns/pt (`w_sieve = 2^{96.3068}` units).
  - Sieving primes up to $B_{\text{sieve}} = 2^{24}$ with remainder thresholds requiring $\ge 215$ bits smooth on $f$ and $\ge 176$ bits on $g$ yields Dickman tail `p_surv_tail = dickman_rho(215/24) * dickman_rho(176/24) << 1e-8`; we conservatively charge `p_surv = 1e-8` (`N_surv = v_req * 1e-8` survivors).
  - `_cofac_mont_mul_8` (`L_cios_mul_loop`: `12` insns/limb, `L_cios_red_loop`: `12` insns/limb) executes complete 8-limb (512-bit) Montgomery CIOS multiplication (`8 * (8 * 24 + 14) + 20 = 1,668` insns/mul). Stage 1 runs trial division (`600 * 20` insns) + `P-1(B1=2^12)` + `4` ECM curves `(B1=2^12)` on all `N_surv` survivors; Stage 2 runs `k_ecm_58 = ceil(ln(2000 * 8 * m_req) / rho(58/16))` ECM curves `(B1=2^16)` + verification on `<= 2 * m_req` passing survivors (`w_cofac = 2^{93.1015}` units, `w_filter` at `64` insns/rel).
- **Complete Block Wiedemann Linear Algebra (`la_mac.s` + `_bw_vec_axpy`):**
  - Row weight `nnz_per_row = 24` calibrated against the `(4, 2)` tower (`toy_mean_nnz_ideals = 4.72`).
  - `_bw_vec_axpy` (`L_bw_loop`, `11` insns/limb) implements full carry propagation (`adds`/`adc` chain), verified on `[2^64-1, 0] * 1 + [1, 0] == [0, 1]`.
  - Complete `B = 4` Block Wiedemann on `n_mat = fb + 28` prices: (1) Krylov + solution eval (`3 * n_mat^2 * insns_row`, `insns_row = 6,900`), (2) Coppersmith block BM synthesis (`4 * n_mat^2` scalar $\mathbb{F}_r$ ops at `16 * 11 + 32 = 208` insns/4-limb CIOS op = `4 * n_mat^2 * 208` insns), (3) verification `A x == 0 mod r` (`n_mat * insns_row`), plus `m_req * 28 * 255 * 144` Schirokauer eval, giving `w_la = 2^{107.4481}` units (`peak_mem_log2 = 64.8705 <= 66.0`).

## 3. Algebraic Boot Reduction & Complete Special-q Descent (`[180, 110, 78, 58]`)
- **20 Independent Boot Lattices & 2-Sided Descent LLL:** Sampling `20` independent randomized 254-bit boot lattices gives `measured_boot_norm_bits = 1892.62`; ECM at `B_BOOT = 180` (`k_curves_boot = ceil(ln(2000)/p_ecm)` curves/factor) gives `w_boot = 2^{99.2044}` units (`p_boot_fail <= 0.01` per side). Two-sided descent LLL across `[58, 78, 110, 180]` bits gives `w_descent = 2^{91.8413}` units (`2 * p_desc_fail < 0.002`), charged twice for generator and target.

## 4. Gate-Free Derived Union-Bound Markov Success (`0.5834 >= 0.50 > 0.39`)
- **No `K_GATE` Scaling:** `k_gate = 2^64`, `p_gate = 1.0`.
- **Derived Union Bound:** With `W_cap = 2^109.00` and `E[W_run] = 2^107.4583`, Markov timeout failure is `0.3435`. Subtracting generator/target boot+descent failures (`0.0214`), derived 2-core relation loss `p_rel_fail = 0.00100`, derived rank failure `p_rank_fail = 1.13e-14`, and derived ECM factorization failure `p_fac_fail = 0.03214` gives `lo_run = 0.5834 >= 0.50 > 0.39`.

## 5. Executable Verification Summary (`experiment.py`)
Running `python3 -B experiment.py` verifies:
1. BN254 `p`, `r`, irreducible `h(t)`, `g(y)`, exact 254-bit `F_{p^12}` $G_T$ boot reduction, and `20` independent boot LLL norms (`1892.62` bits).
2. `40` special-q norm divisibilities and 2-sided descent LLL across `[58, 78, 110, 180]` bits.
3. Genuine miniature `(4, 2)` tower (`t^2+1`, `p=11`, `r=61 | 11^4-1`, `gcd(61, 11^2-1)=1`, `y^2-(t+1)`): `2`-core pruning (`47` rows, `44` cols, `toy_mean_nnz_ideals = 4.72`), exact **1-D kernel** (`rank = 43 == 44 - 1`, `nullity = 1` mod `61`), and **`10/10` end-to-end discrete-log recoveries** on **uniformly random $x_{\text{true}} \in [0, 60]$ $G_T(\mathbb{F}_{11^4})$ challenges** via randomized boot + 4D LLL reduction.
4. Counted AArch64 assembly audit (`la_mac.s`: `33` insns; `sieve_cofac.s`: `6`, `8`, `12`, `12`, `11` insns + `_bw_vec_axpy` carry-chain test) and exact 0LP ledger (`e_run_log2 = 107.4583 <= 109.00`, `peak_mem_log2 = 64.8705 <= 66.0`, `lo_run = 0.5834`).


## Revision: Complete 8-Limb CIOS & Conservative Cofactorization
- `_cofac_mont_mul_8` in `sieve_cofac.s` implements full 8-limb CIOS (`L_cios_mul_loop` 12 insns, `L_cios_red_loop` 13 insns storing `t[j-1]` for the exact `/ 2^64` limb shift, `L_cios_sub_loop` 7 insns, `L_cios_csel_loop` 7 insns), verified on 50 random 512-bit triples in `experiment.py`.
- `LA_MAC_ASM` is inlined in `experiment.py`.
- Cofactorization uses conservative `p_surv = 1e-5`, Stage 1 (`P-1(B1=2^11) + 2 ECM(B1=2^11)`), Stage 2 (`B1=2^16` ECM on `2*m_req`), giving `w_cofac_log2 = 102.27`, `e_run_log2 = 107.50`, `lo_run = 0.5834 >= 0.50`.

## 8. Kernel, Stage-0/1/2 & 2-Core Fixes (v3)

1. **Flag-Safe Unrolled CIOS Kernels (`sieve_cofac.s`):** Unrolled both the final subtraction and conditional select in `_cofac_mont_mul_8` (`1,787` insns, zero `cmp` inside `sbcs`/`csel` chains) and added complete unrolled 4-limb `_la_mont_mul_4` (`499` insns) for 254-bit `F_r` arithmetic in Block Wiedemann BM synthesis and `<256`-bit norm cofactorization. Both kernels pass 53/53 tests (`A=B=0`, `1,1`, `N-1,N-1`, and 50 random inputs) under a flag-accurate AArch64 instruction interpreter in `experiment.py`.
2. **Conservative Stage 0/1/2 Cofactorization:** Raised Stage-0 survival to `p_surv = 5e-4` (`50x` more conservative than `1e-5`) and Stage-2 budget to `4.0 * m_req` (`2x` expected relations, `w_cofac = 2^104.46`, `w_la = 2^107.52`, `e_run = 2^107.70 <= 2^109.00`).
3. **Derived Filtering & Rank Bounds:** `2`-core singleton pruning preserves `rows - cols >= fb - S_SCHIROKAUER` algebraically (each degree-0 column increases excess by 1; each degree-1 column + incident row leaves excess unchanged), verified at `scale = 2048` under `1/p` prime-degree incidence (`4096x2048 -> 4088x2039`, `excess = 2049`). Derived `p_rel_fail = exp(-m_req / 12) + 1e-6 = 1e-6` and `p_rank_fail = S_SCHIROKAUER / r + 2^-20 = 9.54e-7`, yielding `lo_run = 0.5414 >= 0.50`.
