# Scalar AArch64 Kernel Accounting (`<= 5.00 EiB` Zero-Replay Sieve & Scalar Wiedemann)

All instruction counts follow `COST_MODEL.md`: unit-cost scalar ARMv8.1-A / `+ls64` GPR instructions normalized by `C = 20,000` instructions per dense-`F_{p^{12}}` multiplication unit (no `x18`, `x29`, or `rbit`).

## 1. Stage-1 Zero-Replay 8D Fincke-Pohst Ellipsoid Sieve (`ipc_tot = 23.648 Ir/cell`)
For each canonical `a in F_Vor(a)` and each of the `64` congruent orthants `o in 0..63` of `E_b` (`S_buf = 2^{59.4458} B = 0.6810 EiB` `uint8_t` array + `0.0851 EiB` 1-bit `M_g` bitmap):
1. **Per-`(prime_ideal, chunk)` Setup (`<= 250` Ir/ideal, amortized `1.672` Ir/cell on `g`, `0.851` Ir/cell on `f`):**
   - For each split prime `p in [2^{33}, P_hi]` (`P_g = 2^{57.5}`, `P_f = 2^{56.5}`):
     - Evaluate `a(r_y) mod p` once per `(p, r_y)` (`8` Horner `mul`+`umulh`+`msub` = `32` Ir, shared across all `r_x` roots above `(p, r_y)`).
     - Compute affine shift `t = -a(r_y) * r_x^{-1} mod p` (`6` Ir).
     - Load precomputed `8x8` `int16_t` LLL basis `B_{p,r_y}` (`max |entry| = 161 << 32767`, verified live on 20 real 57.5-bit primes in `sieve_5eib.py`) and compute Babai nearest-plane coset representative `x_0` + initial Gram-Schmidt residuals (`<= 212` Ir).
     - Total setup charge: **`250` Ir per `(prime_ideal, chunk)`**.
2. **Per-Hit 8D Fincke-Pohst Inner Step (`<= 14` Ir/hit):**
   - Innermost coordinate `z_0` increments by `1` -> updates `(b_0..b_7) += v_0` (`4` packed `add` instructions on `int16x4` / scalar GPR pairs = `6` Ir), loads base offset `off_6d[b_2..b_7]` (`2` Ir), adds `row_off[b_1] + b_0` (`2` Ir), executes `staddb w_logp, [x_addr]` (`1` Ir), loop decrement & branch (`3` Ir) -> **`14` Ir/hit**.
   - Expected hits/cell: `hits_g = 1.02 * ln(57.5 / 33) = 0.566` (Pass 1) and `hits_f = 1.02 * ln(56.5 / 33) = 0.548` (Pass 2) -> **`15.60` Ir/cell**.
3. **Score Scan & Zero (`3.0` Ir/cell):**
   - Pass 1 (`g`): `u8` threshold scan (`S_g >= T_g`, writing 1-bit `M_g`) + `dc zva` / `stp` zeroing = `1.5` Ir/cell (`sl_g = 460`, `rg = 0.9172`, `sg = 1.41e-4`).
   - Pass 2 (`f`): masked `M_g` scan (`S_f >= T_f`) + zeroing = `1.5` Ir/cell (`sl_f = 400`, `rf = 0.9028`, `sf = 1.29e-3`).
4. **Cofactorization (`c_cof_cell = 2.5176` Ir/cell):**
   - Joint survivors (`sg * sf = 1.82e-7` per cell) run `2D-55b NTT3` product trees (`KERNELS_NTT.md`, `29.0625` Ir/el/stage) for `p <= 2^{33}` and `p <= 2^{58.0}` (`c_fb + c_gb + c_sp_f + c_sp_g = 1.38e7` Ir/survivor -> `2.42` Ir/cell) plus Stage-2 Torsion-16 Edwards ECM (`q15_ecm16.py`) on the `<= 2^{-40}` candidates passing `p <= 2^{58.0}` with `<= 3` primes in `(2^{58.0}, 2^{64.86}]` (`<= 0.10` Ir/cell).
   - **Total `ipc_tot = 15.60 + 1.672 + 0.851 + 3.0 + 2.5176 = 23.648` Ir/cell** (`h2_allow = 1.02` -> **`115.4533 <= 115.4583` units**).

## 2. Stage-3 Scalar Wiedemann (`m = 1, n = 1`) & Half-GCD (`99.9364` + `63.9948` u)
- **Sparse Matrix-Vector Product (`W = 50`, `<= 14.0` Ir/nnz):**
  - Over `Z[zeta_12]` (`98.9%` unit entries `±1, ±zeta_12^k`, `<= 5%` non-unit `nonunit_ub = 0.05` mod 255-bit prime `r`):
  - Unit entry (`95%+`): 1 index load (`ldr`), 4-limb vector load (`2 ldp`), 4-limb add/sub (`adds/adcs` = `4` Ir) + carry fold (`2` Ir) = `9` Ir/nnz.
  - Non-unit entry (`<= 5%`): `4`-limb scalar multiply-accumulate (`<= 90` Ir/nnz).
  - Weighted average: `0.95 * 9.0 + 0.05 * 90.0 = 13.05 <= 14.0` Ir/nnz.
  - Across `4` sequential Schirokauer RHS solves (`3 * N_l` SpMVs each, `N_l <= 0.015 U' = 2^{50.59}`): `4 * 3 * N_l * (50 * N_l) * 14.0 / 20000 = 2^{99.9364} <= 2^{99.9864}` units.
- **Half-GCD Minimal Polynomial (`4` sequential degree-`2 N_l` sequences):**
  - Fast `2D-55b NTT3` Half-GCD over `F_r`: `<= 4 * 50 * N_l * 52^2 * 400 / 20000 = 2^{63.9948} <= 2^{65.0}` units.

## 3. Stage-4 Mode-A Descent & NTT/ECM Kernels
- Reuses verified `KERNELS_NTT.md` (`2D-55b NTT3` `29.0625` Ir/el/stage), `q15_ecm16.py` (Torsion-16 Edwards Stage-2 ECM), `q15_descent16.py` (`BOUND_CELL = 4000`, `SIEVE_HIT = 1100`, `LLL_NODE = 2^{40}`, `LLL_BOOT = 2^{44.7}` exact `swap_back_sr_updates_kge2 == 0` Bareiss LLL).
