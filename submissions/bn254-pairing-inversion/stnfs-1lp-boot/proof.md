# `bn254-pairing-inversion`: Special Tower NFS (`LF = LG = 60`, `1LP` Boot) (`<= 2^111.61`)

## 1. Objective & Headline Claim

Given fixed `g = e(P_0, Q_0)` and `z = g^x in G_T`, recover `x` via STNFS and return `(P, Q) = ([x]P_0, Q_0)`.

- **Claimed `time_log2`:** **`111.61`** (`11161 / 100`, reference unit `C = 20,000` scalar 64-bit AArch64 instructions under `classical-group-work-v2`).
- **Randomized Run Gate (`FIX-U`):** `lo_run = 0.95`, `K_GATE = 7,572,873,882,891,289,611`, `p_gate = K_GATE / 2^64 = 0.41052631578947`, satisfying exact rational `p_gate * lo_run >= 39 / 100`.
- **Peak memory:** `<= 2^68` bytes (`peak_mem_log2` verified by `experiment.py`).

## 2. Defining Polynomials, Exact 12D LLL Cube Bound & Norm Derivation

- **Polynomials:** `h(y) = Phi_7(y)`, `g(x, y) = x^2 - u(y + 2)`, `f(x, y) = 36x^8 + 36(y+2)x^6 + 24(y+2)^2 x^4 + 6(y+2)^3 x^2 + (y+2)^4`.
- **Exact 12D LLL Cube Bound (`R44`):** For lattice vector `A(x, y) = a_0(y) + x a_1(y)` in a `12`-dim `q`-lattice with `a in [-A_box, A_box]^12`, the triangle inequality gives `||A||_inf <= (max_i sum_i |b_{i,j}|) * A_box`. `experiment.py` executes exact `Fraction` 12D LLL on a production-scale 84-bit special-`q` lattice and 165-bit descent lattice and verifies column-wise `max_j sum_i |b_{i,j}| / q^(1/12) <= 2^2.45 = 5.46`.
- **Analytic Resultant Bounds:** `N_f(A) = Res(h, Res_x(A, f))` (`<= 48 * l_a + 45` bits) and `N_g(A) = Res(h, Res_x(A, g)) / q` (`<= 12 * l_a + 6 * log2(|u|) + 12 - log2(q)` bits). `experiment.py` verifies `40/40` special-`q` divisibility samples across two production `(Q1, Q2)` quantiles.

## 3. Schirokauer Maps (`K_f`, `K_g`) & Block Wiedemann (`B = 64`)

- **Schirokauer maps on both `K_f` and `K_g`:** `K_f` is degree-48 (`r_1 = 0, r_2 = 24`, unit rank `23`) and `K_g` is degree-12 (`r_1 = 0, r_2 = 6`, unit rank `5`), giving `23 + 5 = 28` Schirokauer columns `lambda_i(A) = (A^M - 1) / r mod r^2` (`M <= 12192` bits, full schoolbook powering `1.1e10` insns/relation stored in RAM).
- **Pure 0LP Filtering & Row Weight (`R45`):** `m_req = 1.2 * FB`, explicit weight filter keeping `w <= 32` prime ideals per row (Mertens `omega(N) ~ ln ln N` retains >99% of relations), `insns_row = 32 * 24 + 28 * 196`.
- **Nonzero Kernel Sanity Check (`R47`):** `experiment.py` solves `M * ell = 0 mod 1009` on `20` random `120 x 100` sparse+dense relation matrices (`m_req = 1.2 * n_mat`), asserting `rank == 99` (`nullity == 1`) and recovering the planted virtual-log vector `ell` with `M * ell = 0 mod 1009`.

## 4. Initial-Splitting (`F_{p^12}` Boot), Multi-Level Descent & Reconstruction (`R48`)

1. **Field Isomorphism (`F_{p^12} -> F_p[y, x] / (h(y), g(x, y))`):** Map the target `z in G_T subset F_{p^12}^*` via the explicit `F_p`-algebra isomorphism `psi: F_{p^12} -> F_p[y, x] / (h(y), g(x, y))` (`deg(h) = 6`, `deg_x(g) = 2`), and randomize `z' = psi(z^s * g^t)` with uniform `s in [1, r-1]`, `t in [0, r-1]`.
2. **Boot Lattice Lifting:** Construct the 12-dim `(p, h, g)`-lattice `L_boot` of degree-`<12` polynomials congruent to `z' * d(x, y) mod (p, h, g)` and apply LLL to obtain a rational representation `z' equiv u(x, y) / v(x, y) mod (p, h, g)` with `||u||_inf, ||v||_inf <= O(p^(1/2))` (`6 * log2(p)` bits).
3. **`1LP` Boot (`B_BOOT = 155.0`, `LP_BOOT = 215.0`):** Factor `N_g(u)` and `N_g(v)` via `K_max = ceil(8.0 / p_ecm)` ECM curves (`B1 = B_BOOT / 3.5`) until both are `(B_BOOT, LP_BOOT)`-smooth.
4. **Two-Sided Cubic-Box Descent (`DESCENT_LEVELS = [(155.0, 165.0), (110.0, 118.0), (78.0, 86.0), (60.0, 60.0)]`):** Descend each large prime `q` down to `FB` (`LF = 60`). At each level, screen `22 / p_lv` candidates with `LF`-bit FB sieving (`48` insns/pt) and charge `K_max` ECM curves on every candidate in the `22 / p_lv` box for `b_next > 60`, and `60`-bit FB sieving alone at `b_next = 60`.
5. **`log_g(z)` Reconstruction:** Substitute solved `FB` virtual logarithms from the Block Wiedemann kernel vector `w` (`M^T w = 0 mod r`) into `log(u) - log(v) mod r`, subtract `t` and divide by `s`, i.e. `x = (log(u) - log(v) - t) * s^-1 mod r`, and verify `g^x = z` directly in `G_T` (returning `([x]P_0, Q_0)` for `bn254-pairing-inversion`).

## 5. Peak Memory (`<= 2^68` B) & `lo_run = 0.95` Exploratory Budget

- **Peak Memory (`R45`):** `FB * 16 + m_req * (208 + 32*S) + 4 * 64 * n_mat * 8` bytes (including all four `64`-bit-wide Block Wiedemann block vectors).
- **Itemized Sieve Cost (`R45`):** `insns_sieve = 6 (setup) + 9 (bucket sieve) + 9 (log check) + 24 (cofactor check) = 48` insns/pt.
- **`lo_run >= 0.95` (`exploratory-v1`):** `<= 0.03` Markov truncation (`100x` stage caps) + standard NFS independence heuristic for descent domain exhaustion (`box_lv >= 22 / p_lv`) and Schirokauer matrix rank (`0.2 * FB` excess rows).

## 6. Reproducible Verification

```sh
echo '{"seed": 20261214}' | python3 experiment.py
```
