# Callbacks, Phase Flow, and Overflow Handlers (`p256-w5c-ship`)

- `p256-w5c-ship` replaces `G_SUB_CONST` with the 3rd `K8_01[2]` 54-bit window `(101, 101, 54)` directly inside `T_SPEC["K8_01"]`.
1. **Startup Gate (`gate_p256`):** 6-insn constant-time `mrs rndr` coin flip (`<= 256` insns).
2. **Table Build (`kernels_tbld.s`):** `tbld_sq_p256`, `tbld_sq_m01_p256`, `tbld_qt_p256` (`c_ext in [-5,+5]`), `tbld_x3b_p256` (96 tables/pool), `tbld_k8_p256` (48-col `K8_01` + `K8_15`) + barriers.
3. **Zeroing (`zero_zva_2048`):** `DC ZVA` 2048-B aligned zeroing across `HH_INLINE` and `HH_OVF`.
4. **Phase-0 Mining (`xemit_sum_p0_p256`):** Unfiltered Equal-Sum Octad emitter (`B1 = 112`) + `hh_ovf_clr_p256`.
5. **Archive Sharing (`yalloc_b_p256`):** Lock-free `G -> B` frame allocation.
6. **Octad Pipeline (`fwd64_one -> fe_inv -> K_SQ^-1 -> k8_prep_qs -> u_pair_2b -> octad_r4_core -> l_pair_2b -> c1bsplit_l2`):**
   - `octad_r4_core_p256` latches `(t_0, t_1, t_2)` to `X3B_TRIG_APERTURE` and sums 9 raw `X3B_ACT` rows + `t_3` per pair `m`.
   - `c1bsplit_l2_p256` emits `(z_even, c_even in [-5,+4])` and `(z_odd, c_odd in [-5,+5])` directly to `eo_inc_hot_p256`.
7. **Hot Leaf Emission & Collision Overflow (`eo_inc_hot_p256`):** `st64b` + `cas` fast path reusing `x19 == 0`; cold overflow handlers `L_eoh_ovf_p` (`6` insns) / `L_eoh_ovf_m` (`5` insns) allocate `32 B` via `ldadd`.
8. **Overflow Scan & Guarded Match (`ovf_scan_step_p256`, `ovf_scan_inl_check_p256`):** `SWP` chain insert + guarded comparison `(w_inl ^ q_incoming) >> 24 == 0` (`G_GUARD = 24`, `TAG_BITS = 168`).
9. **Phase-4 Request/Reply (`reqh_p256`, `dlvq_p256`, `sendh_p256`):** Direct `H <-> G` resolution.
