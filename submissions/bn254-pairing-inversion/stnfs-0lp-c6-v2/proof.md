# bn254-pairing-inversion: Gate-Free 0LP (6,2) C6-STNFS (`<= 2^109.75`)

## 1. Claim & Parameters
- **Target:** Invert fixed-argument BN254 pairing via G_T discrete logarithm recovery on z = e(P0, Q0)^x.
- **Cost Unit:** `C = 20,000` scalar AArch64 integer instructions/unit (`exploratory-v1`).
- **Claimed Bound:** Gate-free global-meter cap `W_cap = 2^109.75` (`10975 / 100`, `e_run = 2^107.9497 <= 2^109.75`) with `p_gate = 1.0` and derived union-bound Markov success `lo_run = 0.6593 >= 0.45 (> 0.39)`.

## 2. Joint Sieve-Threshold Model (`sieve_model.py`), 8-Limb Cofactorization & Mod-`r` Rank
- **Joint Exact-DP Sieve Threshold (`B_SIEVE = 2^46`, `Tf = 360`, `Tg = 220`):** `sieve_model.exact_s_dist` computes the exact dyadic-shell Poisson/Mertens bit-sum distribution unconditionally (`p_surv = 6.674e-10`) and under the Dickman saddle-point tilt for `2^58`-smooth `519`-bit `f`-norms and `305`-bit `g`-norms (`ret_sieve = 0.2181`). Required volume `v_req = (1.5 * raw_rels_req) / (p_rel_smooth * ret_sieve) = 2^107.9626` leaves `2.86x` margin inside `v_box = 2^109.4790`.
- **Unfiltered Full ECM on 100% of Survivors:** Eliminating any Stage-1/Stage-2 cutoff, full `k_ecm_58` ECM (`B1 = 2^16`) runs on all `n_surv = v_req * p_surv` survivors using the verified flag-safe unrolled **8-limb CIOS kernel `_cofac_mont_mul_8` (`1,787` insns/mul)** (`w_cofac = 2^105.9189`). Bucket-sieve routing (`+32` insns/hit) and `2^46` prime-table setup/memory are fully charged (`w_sieve = 2^100.5817`, `peak_mem_log2 = 64.8705 <= 66.0`).
- **Block Wiedemann & Mod-`r` Rank Check:** `la_mac.s` (`33` insns), `_bw_vec_axpy` (`11` insns/limb), and verified 4-limb `_la_mont_mul_4` (`499` insns/mul) give `w_la = 2^107.5240`. `sieve_model.check_mod_r_rank` verifies exact `144/144` full column rank mod `R_VAL` on `256 x (128 + 16)` `1/p`-degree + Schirokauer rows alongside the `scale = 2048` `2`-core audit (`4096x2048 -> 4088x2039`).
- **Derived Failure Budget:** `p_rel_fail = 2^-30`, `p_rank_fail = (fb + S_SCHIROKAUER)/R_VAL + 2^-30 = 9.31e-10`, `p_fac_fail = 0.0321`, `2*(p_boot_fail + p_desc_fail) = 0.0214`, Markov timeout `0.2871`, giving `lo_run = 0.6593`.
