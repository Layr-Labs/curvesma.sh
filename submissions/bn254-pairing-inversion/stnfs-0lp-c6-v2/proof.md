# bn254-pairing-inversion: Gate-Free 0LP (6,2) C6-STNFS (`<= 2^109.75`)

## 1. Claim & Parameters
- **Target:** Invert fixed-argument BN254 pairing via G_T discrete logarithm recovery on z = e(P0, Q0)^x.
- **Cost Unit:** `C = 20,000` scalar AArch64 integer instructions/unit (`exploratory-v1`).
- **BN254 Parameters:**
  - $u = \text{0x44e992b44a6909f1}$ (`63` bits), $p(u) = 36u^4 + 36u^3 + 24u^2 + 6u + 1$ (`254` bits), $r(u) = 36u^4 + 36u^3 + 18u^2 + 6u + 1$ (`254` bits).
  - Sextic tower $h(t) = t^6 + t^5 + t^4 + t^3 + t^2 + t + 1$ irreducible mod $p$, `(6, 2)` C6-STNFS with `LF = LG = LP_BOUND = 58` (`0LP`, zero large primes), `S_SCHIROKAUER = 28`.
- **Claimed Bound:** Gate-free global-meter cap `W_cap = 2^109.75` (`10975 / 100`, `e_run = 2^108.4229 <= 2^109.75`) with `p_gate = 1.0` and derived union-bound Markov success probability `lo_run = 0.5079 >= 0.45 (> 0.39)`.

## 2. 0LP Relation Collection, Sieve Retention, 8-Limb CIOS Cofactorization & Block Wiedemann
- **0LP Relation Collection & Sieve-Threshold Retention:** Every surviving relation is `2^58`-smooth on both sides. Smoothness probability `p_rel_smooth` is the average of `dickman_rho(nf / 58) * dickman_rho(ng / 58)` across `40` special-`q` samples. To account for `2^58`-smooth relations discarded by small-prime sieve thresholds (`ret_sieve = 0.50`), required sieve volume is doubled to `v_req = (1.5 * raw_rels_req) / (p_rel_smooth * ret_sieve) = 2^106.7656`, leaving `6.56x` margin inside `v_box = 2^109.4790`.
- **Counted AArch64 Sieve & Complete 8-Limb CIOS Cofactorization (`sieve_cofac.s`):**
  - `_sieve_line` (`6` insns/hit) + `_sieve_scan` (`8` insns/pt) + overhead = `56` insns/pt (`w_sieve = 2^97.9373`).
  - Conservative survivor fraction `p_surv = 5e-4` gives `n_surv = v_req * 5e-4` Stage-1 candidates; Stage 2 runs on `<= 4.0 * m_req` passing survivors.
  - Because a `519`-bit $f$-norm minus `215` smooth bits leaves up to a `304`-bit cofactor (`> 256` bits), both Stage 1 and Stage 2 charge the verified flag-safe unrolled **8-limb (512-bit) CIOS kernel `_cofac_mont_mul_8` (`1,787` insns/mul)**, giving `w_cofac = 2^107.3012`.
- **Complete Block Wiedemann Linear Algebra (`la_mac.s` + `_la_mont_mul_4` + `_bw_vec_axpy`):**
  - `la_mac.s` (`33` insns/nonzero), `_bw_vec_axpy` (`11` insns/limb), and flag-safe unrolled 4-limb (256-bit) `_la_mont_mul_4` (`499` insns/op for `F_r` BM synthesis) give `w_la = 2^107.5240` (`peak_mem_log2 = 64.8705 <= 66.0`).
  - Both `_cofac_mont_mul_8` (`1,787` insns) and `_la_mont_mul_4` (`499` insns) pass 53/53 cases (`0,0`, `1,1`, `N-1,N-1`, and 50 random inputs) under a flag-accurate AArch64 interpreter in `experiment.py`.

## 3. Boot Reduction, Descent & Conservative Failure Budget
- **Boot & Descent:** `20` independent 254-bit boot LLL lattices (`w_boot = 2^99.2251`) and 3-level `[110, 78, 58]` descent (`w_descent = 2^92.6157`), charged twice for generator and target.
- **2-Core Audit & Failure Budget:** At `scale = 2048` under `1/p` degree incidence, `2`-core pruning preserves `rows - cols >= fb` (`4096x2048 -> 4088x2039`, `excess = 2049`). Rather than extrapolating tight exponential tails, the ledger allocates explicit conservative allowances `p_rel_fail = 0.02` and `p_rank_fail = 0.02` alongside `p_fac_fail = 0.0321`, `2*(p_boot_fail + p_desc_fail) = 0.0214`, and Markov timeout `e_run / 2^109.75 = 0.3986`, yielding `lo_run = 0.5079 >= 0.45 (> 0.39)`.
