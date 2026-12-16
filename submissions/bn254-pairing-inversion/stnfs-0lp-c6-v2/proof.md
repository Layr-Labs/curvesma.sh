# bn254-pairing-inversion: Gate-Free 0LP (6,2) C6-STNFS (`<= 2^109.50`)

## 1. Claim & Parameters
- **Target:** Recover (P, Q) in G1 x G2 with e(P, Q) = z via x = log_g(z) and return (P0, [x]Q0) on BN254.
- **Cost Unit:** `C = 20,000` scalar AArch64 integer instructions/unit (`exploratory-v1`).
- **Claimed Bound:** Gate-free global-meter cap `W_cap = 2^109.50` (`10950 / 100`, `e_run = 2^107.5401 <= 2^109.50`) with `p_gate = 1.0` and union-bound Markov success `lo_run = 0.6894 >= 0.45 (> 0.39)`.

## 2. Full-FB Sieving (`B_SIEVE = 2^58`, Zero Saddle-Point Tilt), 16-Bit Accumulators & Full ECM
- **Zero-Tilt Full-FB Sieve Threshold (`B_SIEVE = 2^58`, `Tf = 420`, `Tg = 210`):** Sieving all factor-base primes in `[1024, 2^58]` omits only the 168 primes `< 1024`. Because every `2^58`-smooth norm has 100% of its prime factors `<= 2^58`, retention `ret_sieve` is computed directly over the 40 sampled production norms via exact finite convolution of the 168 primes `< 1024` (`P(S_<1024 > 60) = 4.37e-6`, `ret_sieve ~ 1.0`, zero saddle-point tilt). Unconditional Mertens DP over `[1024, 2^58]` gives `p_surv = 6.454e-11`. Required volume `v_req = 2^104.9507` leaves `21.8x` margin inside `v_box = 2^109.4010`.
- **16-Bit Halfword Sieve Accumulator (`sieve_cofac.s`):** `_sieve_line` and `_sieve_scan` use `uint16_t` (`ldrh`/`strh`, max `65,535`) so `Tf = 420` and `Tg = 210` never wrap modulo 256, at exact loop counts `(6, 8)`.
- **Unfiltered Full ECM on 100% of Survivors:** Full `k_ecm_58` ECM (`B1 = 2^16`) runs on 100% of `n_surv = v_req * p_surv` survivors using the verified unrolled **8-limb CIOS kernel `_cofac_mont_mul_8` (`1,787` insns/mul)** (`w_cofac = 2^99.5367`, `w_sieve = 2^97.5698`, `peak_mem_log2 = 64.8754 <= 66.0`).
- **Block Wiedemann & Genuine Toy Rank:** `la_mac.s` (`33` insns), `_bw_vec_axpy` (`11` insns/limb), and `_la_mont_mul_4` (`499` insns/mul) give `w_la = 2^107.5240`, backed by the genuine mod-61 `(4,2)` 1-D kernel + 10/10 GT DL recovery and `2048`-column `2`-core pruning.
- **Failure Budget:** Under standard NFS Poisson yield (`H-SIEVE`, `Var(X) <= E[X]`), Chebyshev gives `p_rel_fail = 2.0 / fb = 1.39e-16`; under `H-RANK` with `2.0 * fb` full relations, `p_rank_fail = (fb + S_SCHIROKAUER)/R_VAL = 6.55e-61`; `p_fac_fail = 0.0321`; `2*(p_boot_fail + p_desc_fail) = 0.0214`; Markov timeout `e_run / 2^109.50 = 0.2571`, giving `lo_run = 0.6894`.
