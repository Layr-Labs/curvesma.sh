# Success Probability, Guard Envelope, and Gate Proof (`p256-w6b-ship`)

- **Required Threshold:** `THRESH = 39/100 = 0.39`.
- **Carry-Extended Range:** `c_ext in [-5, +5]` (`11` signed values; Toom-3 banks `(u96, s99, s98, s99, s68)`).
- **Guarded Comparison (`Lemma V-192`):** `diff192 in [-5, +11]` ULPs; `G_GUARD = 24`, `KEYBITS = 36`, `TAG_BITS = 168`; `p_guard_cross <= 6.557e-07`, `p_bucket_cross <= 1.908e-17`.
- **Exact Failure Budget (`fractions.Fraction`):**
  - `p_no_coll <= 6.144e-06`
  - `p_phase0_fail <= 3.100e-21`
  - `p_d_p2 <= 3.029e-28`, `p_d_cl <= 6.245e-17`, `p_d_rq <= 3.029e-28`, `p_d_f <= 3.196e-09`
  - `SQ_M2_ADD_BAD = 0`
- **Lower Bound & Exact Gate (`gate_p256`):**
  - `lo_run = 0.999993852543468`
  - `K_GATE = 132710938933894488146417192865995361380`
  - `p_gate = K_GATE / 2^128 = 0.390002397522786`
  - Exact rational checks: `p_gate * lo_run >= 39/100` and `(K_GATE - 1)/2^128 * lo_run < 39/100` both PASS.
- **Certified Score:**
  - `+ls64` (`ARMv8.7-A`): **`123917502349549231/1000000000000000` = `123.917502349549231`** (`-311.120 mbit` vs `124.228622298747497`).
  - `no-LS64` (`ARMv8.0-A`): **`124.258537666323173`** (`+90.38` insns/inc, disclosed transparently).
