# BN254 `bn254-v2112-orb128` Adaptive Cost & Sensitivity Summary (`bn254-pairing-inversion`)

- **Track:** `bn254-pairing-inversion` (`BN254` `MONIC_M1`, `h(t) = t^6 - 2t^5 + t^4 + 2t^3 - 4t + 3`, `disc = -184,832`)
- **Declared Claim (`FIX-U`, `use_db=True`):** `71.415155751` (`exact = 71.415155749`, `exp_run = 72.773606834 <= 72.773606835`, `K_gate = 7194244577235879602`, `p_succ > 0.39`)
- **Live 260-Lattice x 128-Node Band-2 `W21_CLAT` Calibration (`33,280` samples, `216-df` stratified SE, `grand_miss = 0`):**
  - `[41.5, 66.5]`: `mu = 4.40131 +- 0.01421 -> u3 = 4.44394 <= 4.44395` (`no_ls64 = 4.99971`)
  - `[41.0, 66.5]`: `mu = 4.38621 +- 0.01387 -> u3 = 4.42783 <= 4.42784`
  - `[39.0, 66.5]`: `mu = 4.33337 +- 0.01272 -> u3 = 4.37151 <= 4.37152`
- **W21_B15_BLD:** `1.5173` (`W21_B15_BLD_NOLS64 = 2.36`).
- **Hardware-Model Sensitivity (`no_ls64_scalar`, zero `+ls64`):** Removing `ld64b`/`st64b` raises `clat_415_u3` from `4.44394` to `4.99971` and `W21_B15_BLD` from `1.5173` to `2.36`.
