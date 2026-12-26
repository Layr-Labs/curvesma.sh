# Callbacks, Phase Flow, and Overflow Handlers (`p256-w7-bulletproof`)

1. `gate_p256` (`6` insns), `zero_zva_2048`, `xemit_sum_p0_p256`, `hh_ovf_clr_p256`, `yalloc_b_p256`.
2. `kernels_tbld.s`: `K8_01` (`48` cols), `K8_15` (`8` octad cols), `X3B` (`72` tables/pool), `SQ_0..2/M0..2`, `Q_TBL_TOOM3`.
3. `p256_yprep_f448_cu` (64-B stride) + standard-domain `p256_expand_k8_powers` (`x_Y^1..x_Y^8`).
4. `k8_gather_octad_p256` (`691` dynamic insns) -> `fwd64_one_p256` (`1753`).
5. `batch_inv_fwd_step_p256` (`98`) -> `p256_fe_inv_ct` + `qs_mul_br_p256` -> `batch_inv_bwd_step_p256` (`198`) -> `k8_prep_qs_p256` (`1415`).
6. `u_pair_2b_p256` (`54` insns, AArch64 `x_Y^2` add) + composed `bwd_octad_p256` (`2245` steps incl. `ret`).
7. `L_eoh_ovf_p(8)` / `L_eoh_ovf_m(7)` (leaf-dependent `s1`, `EO_OVF_MAX = 8` billed in Row 16) -> `ovf_scan_step_p256` -> `ovf_scan_inl_check_p256` -> `reqh`/`dlvq`/`sendh`.
