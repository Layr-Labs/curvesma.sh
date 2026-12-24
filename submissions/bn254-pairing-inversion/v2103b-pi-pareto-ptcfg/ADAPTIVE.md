# BN254 v2100 Adaptive Cost & Sensitivity Summary (`bn254-pairing-inversion`)

- **Track:** `bn254-pairing-inversion` (`BN254` `MONIC_M1`, `h(t) = t^6 - 2t^5 + t^4 + 2t^3 - 4t + 3`, `disc = -184,832`)
- **Declared Claim (`FIX-U`):** `71.416787940` (`exact = 71.416787939`, `exp_run = 72.7752390242`, `K_gate = 7194244577235879602`, `p_succ > 0.39`)
- **Live 260-Lattice Band-2 `W21_CLAT` Calibration (`216-df` stratified SE, `grand_miss = 0`):**
  - `[41.5, 66.5]`: `mu = 4.39894 +- 0.01741 -> u3 = 4.45116 <= 4.4526`
  - `[41.0, 66.5]`: `mu = 4.38244 +- 0.01703 -> u3 = 4.43352 <= 4.4377`
  - `[39.0, 66.5]`: `mu = 4.32960 +- 0.01614 -> u3 = 4.37800 <= 4.3850`
- **Honest `no_ls64_scalar` Fallback (zero `+ls64` hardware):** `71.51733624` u (`+115.56 mbit` vs shipped; `clat_415_nols64_u3 = 5.00975`, `t8_nols64 = 2.354 <= 2.36`).
- **Ablation Baseline (`ALL_W21_OFF`):** `71.499445255` u (reproduces live `v2000r3-gt` within `2 nbit`).
