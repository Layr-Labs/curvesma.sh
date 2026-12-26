# bn254-v4600 Kernels (Scalar ARMv8.7-A+ls64+lse)
9 .s files, 27/27 3-target clang -Werror clean, zero x18/ADRP/SIMD/FP, stripped 9-file SHA-256 pinned in audit_bn_cm.py.
- _w42_slab_npk1_off_ls64_asm / _w42_o4_inline_push_asm / _w29_o4_fastpush_asm (kernels_w11_dmr.s): W29-ELL4D npk=1 direct slab + inline push (dc=6.37), emulated in pt_pop._Zb.
- v4300_k3_s4_ls64 / nols64 (kernels_w23.s): K=3 DL3 8k stepper (21.8669/25.0169 Ir/node), df bit-exact.
- w30_polx_7d_get_stub_ptr (kernels_w27.s): 216 W30-PKT7D-V2 stubs + w22_dl3_fast_w9 E2E.
- w30_pt16_cell_1pass_ls64_asm / w30_pt16_walk_pack_ls64_asm (kernels_pt.s): 1-pass radix-64 PT16.
- w41_crt14_p51_priv53_u384_ls64_asm (kernels_w27.s): unsigned priv53 2-group CRT14 (410.71 raw / 431.25 billed; w41_r8_dit11_u4_ls64_asm removed, reverted to safe u=2.78125).
- seg_desc_sieve_hit8 (kernels_v32.s): 26-insn 3-op/hit K_DH (lsr #17, _aj=4.6925, 128 KiB Chernoff slab).
