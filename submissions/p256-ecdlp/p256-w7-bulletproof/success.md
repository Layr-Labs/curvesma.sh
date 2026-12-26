# Success Probability, Guard Envelope, and Gate Proof (`p256-w7-bulletproof`)

- **Threshold:** `THRESH = 39/100 = 0.39`. `c_ext in [-5, +5]`. `G_GUARD = 24`, `KEYBITS = 36`, `TAG_BITS = 168`.
- **Failure Budget:** `p_no_coll <= 6.144e-06`, `p_phase0_fail <= 3.100e-21`, `p_d_p2 <= 3.029e-28`, `p_d_cl <= 6.245e-17`, `p_d_rq <= 3.029e-28`, `p_d_f <= 3.196e-09`, `SQ_M2_ADD_BAD = 0`.
- **Gate:** `lo_run = 0.999993852543468`, `K_GATE = 132710938933894488146417192865995361380`, `p_gate = 0.390002397522786`, exact `p_gate * lo_run >= 39/100` and `(K_GATE-1)/2^128 * lo_run < 39/100` PASS.
- **Certified Score (incl. `+0.0005` mbit cushion):** **`123979500206711843/1000000000000000` = `123.979500206711843`** (`-249.122 mbit` vs `124.228622298747497`).
- **Disclosed `no-LS64` (`ARMv8.0-A`):** **`124.323451338900196`** (`+95.25` insns/inc).
