# BN254 bn254-v5200-r2 Scalar AArch64 Kernels

All 9 `.s` translation units compile cleanly (`27/27 PASS`) under `-mgeneral-regs-only -ffixed-x18 -Werror` across `aarch64-linux-gnu` (`+ls64`, `+ls64+lse`) and `arm64-apple-darwin` (`+ls64`), with 0 SIMD/FP/x18/ADRP/libc instructions and full `SB.Em` live verification in `pt_pop.py::Fl()` and `audit_bn_cm.py`.

## Active Certified Kernel Stack (Zero W48, Zero W32-COF612)
- **`kernels_w23.s`:**
  - `_w23_cof_gap_filter_asm`: `BP = 202 <= 3*lf = 202.5` (`cmp x3, #1024`), live-verified at `1<<202 -> 3` and `(1<<202)+1 -> 1`.
  - `v5050_dl3_s4_ls64` / `v5050_dl3_s4_nols64` (plus 19 `w5_dl3_*` shapes incl. `443_8`, `433_8`, `333_8`, `332_7`, `322_7`, `222_7`): exact 8-branch sum yields `20.6443125 <= HT = 20.6444` (ls64) and `23.7943125 <= Gl = 23.7944` (nols64); certified `v5000` chord setup `M5 = 27.30` / `KV = 29.40` retained verbatim (zero 8-word stub).
  - `_w32_crt10_priv47_u256_ls64_asm`, `_w32_pack_priv40_u256_g10_ls64_asm`, `v4300_k3_s4_ls64`.
- **`kernels_w11_dmr.s`:**
  - `W22_DL3_FAST` (20 shapes matching aligned `IM6` / `FD`), `_w29_o4_fastpush_asm`, `_w42_slab_npk1_off_ls64_asm` (7-to-1 packet fast-push, `ds8`).
- **`kernels_pt.s` (unchanged certified `bn254-v5000`):**
  - `w21_b15_build_batch_fwd_ls64` / `rev_ls64` (`W21_T8F`, honest `W21_B15_BLD = 1.5173`, `HA = 2.36`, `a2 <= PP.W21_B15_BLD` enforced).
  - `w47_pt16_fused_ls64_asm` (`1.85e3 / 0.55`, live-verified in `Fl()` across ALL 5 bucket sizes `sb = 8, 9, 10, 11, 12` up to `nb = 4096` including forced high-bucket items at `1536` and `3072`).
- **`kernels_w27.s` (unchanged certified `bn254-v5000`):**
  - `w32_crt14_p51_priv52_u384_ls64_asm` (unsigned `priv52 CRT14`, 14/14 true `3*2^51+1` primes, `di[13] = 187*3*2^51+1`, safe NTT `u = 2.78125`).
  - `w32_b15_unfold_full8_ls64_asm` (`W32_U_F8 = 0.8480` on `[27.75, 36.25]` multi-sector angular tiers; honest single-table `dp = 2.20`, `dm = 2.04` on `[36.25, 39.50]`).
  - `w30_polx_7d_get_stub_ptr`, `w27_scanzero_12x8_ls64_asm`.
- **`kernels_w11_cof_b15.s` (unchanged certified `bn254-v5000`):**
  - `w47_hnf_lll12_ls64_asm` (honest Bareiss 12D LLL at `KZ = 295,000`).
- **`kernels_v32.s`, `kernels_desc.s`, `kernels_w11_boot_ecm.s`, `kernels_w11_s4.s` (unchanged certified `bn254-v5000`):**
  - `seg_desc_sieve_hit8` (`K_DH _aj = 4.6925`), `W20_CA`/`W20_CB`, 6-gate `boot_dp`, `w18_b1_row_sec_2sided_reg`.
