# H-FP & Shoup-Solinas CRT7 Proof Notes (`bls12-381-g1-ecdlp-plain`)

## 1. Exact BLS12-381 `r - 1` Factorization & Nested Admissible Divisors
- `r = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001` (`log2(r) = 254.8571`)
- `r - 1 = 2^32 * 3 * 11 * 19 * 10177 * 125527 * 859267 * 906349^2 * 2508409 * 2529403 * 52437899 * 254760293^2`
- Nested admissible divisors: `(12, 24, 48, 96)` all divide `r - 1` exactly (`36` excluded since `3^1 || r - 1`).

## 2. Baseline Reference & Exact Integer Certification (`29f0d76`, `92.16`)
- `T_rank1 = 11008677004177760884950939105154`
- Verified exact integer inequality: `T_rank1^25 <= 2000^25 * 2^2304` (`log2(T_rank1 / 2000) = 92.152628`, `C = 2,000` scalar ARMv8.0-A insns/unit).
- `H-FP` (`K_coll <= 2^150`): `K_coll / r ~ 2^-105.00`, keeping false positives negligible relative to orbit pairs.

## 3. Verified Shoup-Solinas CRT7 Advantage (`run_all_solinas.py`, `0.188s`)
- 7 primes strictly `<= 127` bits (`2*q < 2^128`), `876`-bit CRT product, all NTT lengths `>= 2^51`:
  `2^127-2^56+1`, `2^127-2^61+1`, `2^127-2^65+1`, `2^125-2^65+1`, `2^124-2^64+1` (word-aligned), `2^123-2^51+1`, `2^123-2^57+1`.
- `fwd_modq7`: **`361` insns worst-case** (zero `MUL`s; `-63` vs. `424` Proth-122, `-72` vs. `#1`'s `433`).
- `Shoup-Solinas` fixed-twiddle mul: **`30.00` insns avg** (`28` min on `2^124 - 2^64 + 1`; **`8,064/8,064`** exact).
- Verified end-to-end primitives: `deg16_poly_mul`, `subprod_tree16`, `newton_inv_16`, `series_exp16` (`-3.23%` butterfly insns vs. Proth-122).
- Projected impact on `87.877%` NTT stages + `leaves_orbit`:
  - Butterfly saving: **`-2.143%`** of total work.
  - `fwd_modq7` saving (conservative `50%` of `3.432%` `leaves_orbit`): **`-0.285%`** of total work.
  - Combined: **`-2.429%` (`-0.0355` bits)** -> projected **`92.117157`** (vs. `#1`'s `92.152628`).

## 4. Remaining Engineering Before Submitting `<= 92.12`
1. Standalone `pack_rec32` 6D Hamming graph `H(6, 256)` routing simulator.
2. Explicit 6-buffer disjoint distributed twiddle schedule (`22.818 TiB`/node budget, zero phase aliasing).
3. Standalone exact integer `ledger.py` certifying `T^25 <= 2000^25 * 2^2303` without borrowing `#1`'s `T_rank1` constants.
