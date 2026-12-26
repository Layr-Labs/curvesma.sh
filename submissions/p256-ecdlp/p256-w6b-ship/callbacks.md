# Callbacks, Phase Flow, and Overflow Handlers (`p256-w6b-ship`)

1. **Startup Gate (`gate_p256`):** 6-insn constant-time `mrs rndr` coin flip (`<= 256` insns).
2. **Table Build (`kernels_tbld.s`):** `tbld_sq_p256`, `tbld_sq_m01_p256`, `tbld_qt_p256` (`u96, s99, s98, s99, s68`, `c_ext in [-5,+5]`), `tbld_x3b_p256` (`72` tables/pool), `tbld_k8_p256` (48-col `K8_01[0..2]` + 15-bank `K8_15`).
3. **Zeroing (`zero_zva_2048`):** `DC ZVA` 2048-B aligned zeroing across `HH_INLINE` and `HH_OVF`.
4. **Phase-0 Mining (`xemit_sum_p0_p256`):** Unfiltered Equal-Sum Octad emitter (`B1 = 112`) + `hh_ovf_clr_p256`.
5. **Archive Sharing (`yalloc_b_p256`):** Lock-free `G -> B` frame allocation.
6. **Per-Y Prep (`kernels_yround.s`):** `p256_yprep_f448_cu` (64-B stride) + `p256_expand_k8_powers` (`x_Y^2..x_Y^8`).
7. **Pool Forward/Unwind (`fwd64_one -> fe_inv -> qs_mul_br -> k8_prep_qs -> 4x u_pair_2b`):** 19 nonzero K8 terms; `Q_0..Q_7` written directly to `tree_buf`; `u_pair_2b_p256` (`54` insns) adds live `x_Y^2` in real AArch64.
8. **Composed Hot Octad (`kernels_octad.s:bwd_octad_p256`):** Calls `octad_r4_core_p256` (`528`) -> `2x l_pair_2b_p256` (`42`) -> `4x c1bsplit_l2_p256` (`94`) -> `8x eo_inc_hot_p256` (`133` hot, `2245` dynamic steps incl. `ret`).
9. **32-B Collision Overflow (`L_eoh_ovf_p = 6`, `L_eoh_ovf_m = 5`):** Writes ALL 32 bytes `(w2, w3, q, s1)` via `stp x4/x12, x23, [x19, #16]`; `EO_OVF_MAX = 6` conservatively billed on every colliding leaf in Row 16 alongside `ovf_scan_step_p256` (`6`) + `ovf_scan_inl_check_p256` (`5`).
10. **Phase-4 (`reqh_p256`, `dlvq_p256`, `sendh_p256`).**
