# BN254 `bn254-v2114-db0-e8` Storage & Arena Bound (`bn254-pairing-inversion`)

- **Claim:** `71.269763198` (`exact = 71.269763196`, `K_gate = 7194244577235879602`)
- **Sieve Operating Point:** `(lf, lg) = (66.0, 66.5)`, `exc = 0.00562`, `W = 13.7`, `A3 = 39.0`, `p_lat = 41.5`, `log2_V = 84.609540`, `NC27 = 1.20e-8`
- **Machine Storage Bound (`stor_bound.main`, all Wave-21 flags enabled):**
  - `ok = True`
  - `emitter_log2 = 63.570024 < 64.0`
  - `list_node_log2 = 63.918882`
  - `machine_total_log2 = 98.054420`
- **Band-2 Centrosymmetric Mirrored `DL3` Arena (`W20_DL3_SYM`, 13 uniform `BR=9` tiers):**
  - Maximum mirrored tier `(B2, B1, B0, BR) = (6, 6, 6, 9)` -> `NB = 27`, `2^27 = 134,217,728` mirrored cells x `1,032 B/cell` = `138.51 GB << 4,096 GiB = A8` (`2^42 B`, `31.7x` headroom).
  - Bit-width safety: `(BR+1) + B0 + B1 <= 10 + 6 + 6 = 22 <= 32` bits (zero `extr w3` truncation).
  - Hoisted-`isqrt` `rem3`-sweep `PT_BUILD` (`w21_pt_build_rem3_fill_ls64_asm` + `w21_pt_build_cost_q38_batch_asm`) writes strictly inside the active tier's mirrored arena; zero extra persistent RAM.
- **LA Memory Bound:** `mem_1own = 59.2788 < 59.4541` (180-run RTX 5090 H3 ladder `m184_z6_66.00_66.50_e0.00562_W137_25..33`).
