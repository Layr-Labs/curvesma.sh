# `bn254-pairing-inversion`: Special Tower NFS (`LF = LG = 58`, `1LP` Boot) (`<= 2^133.25`)

## 1. Objective & Headline Claim

Given fixed `g = e(P_0, Q_0)` and `z = g^x in G_T`, recover `x` via STNFS and return `(P, Q) = ([x]P_0, Q_0)`.

- **Claimed `time_log2`:** **`133.25`** (`13325 / 100`, reference unit `C = 20,000` scalar 64-bit AArch64 instructions under `classical-group-work-v2`).
- **Randomized Run Gate (`FIX-U`):** `lo_run = 0.95`, `K_GATE = 7,572,873,882,891,289,611`, `p_gate = K_GATE / 2^64 = 0.41052631578947`, satisfying exact rational `p_gate * lo_run >= 39 / 100`.
- **Peak memory:** **`2^66.08`** bytes (`<= 2^68` bytes, including `32`-byte `4x64` mod-`r` Block Wiedemann vectors).

## 2. Defining Polynomials, Empirical Tower Prime-Ideal LLL Bound & Norm Derivation

- **Polynomials:** `h(y) = Phi_7(y)`, `g(x, y) = x^2 - u(y + 2)`, `f(x, y) = 36x^8 + 36(y+2)x^6 + 24(y+2)^2 x^4 + 6(y+2)^3 x^2 + (y+2)^4`.
- **Empirical Tower Prime-Ideal 12D LLL Bound (`R52`):** `experiment.py` constructs `16` actual degree-1 tower prime-ideal lattices `I = (q, y - r_y, x - r_x)` over `Phi_7(y)` and `g(x, y) = x^2 - u(y+2)`, reduces each with exact `Fraction` 12D LLL, and measures `max_j sum_i |b_{i,j}| / q^(1/12)` (`mean = 4.911`, `max = 5.953` <= `2^2.62`).
- **Analytic Resultant Bounds:** `N_f(A) <= 48 * l_a + 104` bits and `N_g(A) <= 12 * l_a + 6 * log2(|u|) + 12 - log2(q)` bits. `experiment.py` verifies `40/40` special-`q` divisibility samples across two production `(Q1, Q2)` quantiles.

## 3. Schirokauer Maps (`K_f`, `K_g`) & Block Wiedemann (`B = 32`, `32` B/entry)

- **Schirokauer maps on both `K_f` and `K_g`:** `23 + 5 = 28` Schirokauer columns `lambda_i(A) = (A^M - 1) / r mod r^2`.
- **Block Wiedemann Storage (`R52`):** All 4 block vectors of width `B = 32` store full `254`-bit (`4 x 64`-bit = `32`-byte) mod-`r` entries: `4 * 32 * n_mat * 32 = 4,096 * n_mat` bytes (`peak_mem_log2 = 66.08 <= 68.0`).
- **Nonzero Kernel Sanity Check (`R51`):** `experiment.py` solves `M * ell = 0 mod 1009` on `20` random `120 x 100` sparse+dense relation matrices (`rank == 99`, `nullity == 1`) and recovers the planted virtual-log vector `ell`.

## 4. Initial-Splitting (`24`-Coord `F_{p^12}` `u/v` Boot), Descent & Reconstruction (`R52`)

1. **24-Coordinate `u/v in F_{p^12}` Rational Reconstruction:** Randomize `z' = z^s * g^t` (`s in [1, r-1]`, `t in [0, r-1]`), form the `24`-dim `12`-congruence lattice `u - z'*v = 0 mod (p, h, g)` yielding `||u||_inf, ||v||_inf <= O(p^(1/2))` (`6 * log2(p)`-bit norms `N_g(u), N_g(v)`). `experiment.py` verifies exact `24`-coord `u/v` reconstruction over `F_{p_toy^12}`.
2. **Joint Semismoothness (`p_u * p_v`):** Requires BOTH `N_g(u)` and `N_g(v)` to be `(B_BOOT, LP_BOOT)`-smooth in the same candidate (`p_boot_joint = p_1lp^2`, `w_boot = 2^123.48`).
3. **Two-Sided Descent (`DESCENT_LEVELS = [(240.0, 250.0), (170.0, 180.0), (120.0, 130.0), (84.0, 92.0), (58.0, 58.0)]`):** Screens `22 / p_lv` candidates with `58`-bit FB sieving (`96` itemized insns/pt) + ECM (`b_next > 58`), and `58`-bit FB sieving alone at `b_next = 58`.
4. **Reconstruction:** `x = (log(u) - log(v) - t) * s^-1 mod r`, verified in `G_T`.

## 5. Itemized Sieve Cost & `lo_run = 0.95`

- **Itemized Sieve Cost (`R52`):** `8 (bucket_setup) + 24 (bucket_sieve) + 16 (log_check) + 48 (cofactor_trial_div_and_lp) = 96` insns/pt.
- **`lo_run >= 0.95` (`exploratory-v1`):** `<= 0.03` Markov truncation (`100x` stage caps) + standard NFS independence heuristic for `box_lv >= 22 / p_lv` and `0.2 * FB` excess rows.

## 6. Reproducible Verification

```sh
echo '{"seed": 20261214}' | python3 experiment.py
```
