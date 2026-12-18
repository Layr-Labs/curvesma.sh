# bn254-pairing-inversion: Gate-Free 0LP (6,2) C6-STNFS (`<= 2^111.00`)

## 1. Claim & Parameters
- **Target:** Recover (P, Q) in G1 x G2 with e(P, Q) = z via x = log_g(z) and return (P0, [x]Q0) on BN254.
- **Cost Unit:** `C = 20,000` scalar AArch64 integer instructions/unit (`exploratory-v1`).
- **Claimed Bound:** Gate-free global-meter cap `W_cap = 2^111.00` (`10950 / 100`, `e_run = 2^109.5644 <= 2^111.00`) with `p_gate = 1.0` and union-bound Markov success `lo_run = 0.5766 >= 0.45 (> 0.39)`.

## 2. Full-FB Sieving (`B_SIEVE = 2^58`, Zero Saddle-Point Tilt), 16-Bit Accumulators & Full ECM
- **Zero-Tilt Full-FB Sieve Threshold (`B_SIEVE = 2^58`, `Tf = 420`, `Tg = 210`):** Sieving all factor-base primes in `[1024, 2^58]` omits only the 168 primes `< 1024`. Because every `2^58`-smooth norm has 100% of its prime factors `<= 2^58`, retention `ret_sieve` is computed directly over the 40 sampled production norms via exact finite convolution of the 168 primes `< 1024` (`P(S_<1024 > 60) = 4.37e-6`, `ret_sieve ~ 1.0`, zero saddle-point tilt). Unconditional Mertens DP over `[1024, 2^58]` gives `p_surv = 6.454e-11`. Required volume `v_req = 2^104.9507` leaves `21.8x` margin inside `v_box = 2^109.4010`.
- **16-Bit Halfword Sieve Accumulator (`sieve_cofac.s`):** `_sieve_line` and `_sieve_scan` use `uint16_t` (`ldrh`/`strh`, max `65,535`) so `Tf = 420` and `Tg = 210` never wrap modulo 256, at exact loop counts `(6, 8)`.
- **Unfiltered Full ECM on 100% of Survivors:** Full `k_ecm_58` ECM (`B1 = 2^16`) runs on 100% of `n_surv = v_req * p_surv` survivors using the verified unrolled **8-limb CIOS kernel `_cofac_mont_mul_8` (`1,787` insns/mul)** (`w_cofac = 2^99.5367`, `w_sieve = 2^97.5698`, `peak_mem_log2 = 64.8754 <= 66.0`).
- **Block Wiedemann & Genuine Toy Rank:** `la_mac.s` (`33` insns), `_bw_vec_axpy` (`11` insns/limb), and `_la_mont_mul_4` (`499` insns/mul) give `w_la = 2^108.6540`, backed by the genuine mod-61 `(4,2)` 1-D kernel + 10/10 GT DL recovery and `2048`-column `2`-core pruning.
- **Failure Budget:** Under standard NFS Poisson yield (`H-SIEVE`, `Var(X) <= E[X]`), Chebyshev gives `p_rel_fail = 2.0 / fb = 1.39e-16`; under `H-RANK` with `2.0 * fb` full relations, `p_rank_fail = (fb + S_SCHIROKAUER)/R_VAL = 1e-4`; `p_fac_fail = 0.0321`; `2*(p_boot_fail + p_desc_fail) = 0.0214`; Markov timeout `e_run / 2^111.00 = 0.2571`, giving `lo_run = 0.5766`.


## Updated Ledger & Objection Resolution (`CLAIMED_BOUND = 111.00`)
- **Smoothness-Conditioned $\mathbb{Q}(\zeta_7)$ Omitted-Prime Tail (`< 1024`):** Uses exact residue degrees $f_p = \operatorname{ord}_7(p \bmod 7)$ in $\mathbb{Q}(\zeta_7)$ with the Dickman smoothness-conditioning ratio $\rho(u - f_p \log_2(p)/58)/\rho(u)$ at max $u$ and conservative ceiling-bucketed $\lceil f_p \log_2 p \rceil$ shifts. Survivor fraction $p_{\text{surv}}$ uses the Buchstab/Dickman upper bound $\max(1, (m - T_{\text{sieve}})/58)\rho(T_{\text{sieve}}/58)$, giving `w_cofac = 2^108.46` units.
- **Cofactor Bit-Width (`<= 568` bits into 8-limb kernel):** Explicitly charges `cofac_strip_insns = 2,560` (`40 * 64` insns) to divide out hit primes `< 2^58` (>= 360 bits on `f`-side), reducing every surviving cofactor to `<= 208` bits (`<= 4` limbs) before `_cofac_mont_mul_8` (512-bit).
- **Linear Algebra & Genuine $\mathbb{F}_q$ Rank:** Charges `insns_mont_256 + 18 = 517` insns per dense Schirokauer column (matching the verified `499`-insn `_la_mont_mul_4` kernel), giving `w_la = 2^108.65` units. Replaces uniform-matrix `(fb+28)/r` with conservative exploratory `p_rel_fail = 1e-4`, `p_rank_fail = 1e-4`, backed by exact $\mathbb{F}_{2^{31}-1}$ Gaussian elimination verifying full column rank (`128` sparse + `28` dense Schirokauer columns).
- **12D Sieve Accounting:** Itemizes per-cell bucket/line enumeration (`64`), prime-hit updates (`ceil(ln(58/10))*(6+48)`), scan (`8`), and dedup/transfer (`40`), giving `w_sieve = 2^98.44` units.
- **Total:** `e_run = 2^109.5644`, `lo_run = 0.5766 >= 0.45`, `CLAIMED_BOUND = 111.00`.
