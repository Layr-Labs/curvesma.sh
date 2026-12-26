# bn254-v5201 Kernels (Scalar ARMv8.7-A+ls64+lse)
9 .s files, 27/27 3-target clang -Werror clean, zero x18/ADRP/SIMD/FP, stripped 9-file SHA-256 pinned in audit_bn_cm.py.
- w47_hnf_lll12_ls64_asm (kernels_w11_cof_b15.s): live SB.Em-verified 12D HNF-to-LLL + warm DQ kernel (KZ=338k Ir, live 64p 1.05*mb_all=337,663.6 <= 338,000, 1.05*mdq_all/0.4578=241,275.0 <= 338,000, overflow-safe Vn/Vg, x29 hook; optimized unrolled inner loops with ld64b/ldp post-index).
- w47_pt16_fused_ls64_asm (kernels_pt.s): fused 1-pass radix-64 PT16 kernel (1.85e3/0.55 ls64, 2.10e3/0.85 nols64; plus w30_pt16_cell_1pass_ls64_asm / w30_pt16_walk_pack_ls64_asm).
- w32_b15_unfold_full8_ls64_asm / w32_b15_unfold_8tab_dir_asm (kernels_w23.s): W32 Band-1.5 streaming angular unfold (Ip=27.75, 4 tiers).
- w32_crt14_p51_priv52_u384_ls64_asm (kernels_w27.s): unsigned priv52 CRT14 (14/14 true 3*2^51+1, safe NTT u=2.78125, crt14_node=62.8074).
- _w32_crt9_priv47_u256_ls64_asm / _w32_crt10_priv47_u256_ls64_asm / _w32_pack_priv45_u128_g5_ls64_asm / _w32_pack_priv45_u192_g8_ls64_asm / _w32_pack_priv40_u256_g10_ls64_asm (kernels_w23.s): W32 CRT5-10 & Pack kernels.
- _w43_slab_t8_ls64_asm / _w43_slab_t8_nols64_asm / _w43_slab_t8_v80_asm + _w42_slab_npk1_off_ls64_asm / _w42_o4_inline_push_asm / _w29_o4_fastpush_asm (kernels_w11_dmr.s): W43_T8 descending-label slab (48-case live-emulated, 0 extra insns) + W29-ELL4D npk=1 slab + push (dc=6.37).
- v4300_k3_s4_ls64 / nols64 (kernels_w23.s): K=3 DL3 8k stepper (21.8669/25.0169 Ir/node).
- w30_polx_7d_get_stub_ptr (kernels_w27.s): 216 W30-PKT7D-V2 stubs.
- seg_desc_sieve_hit8 (kernels_v32.s): 26-insn 3-op/hit K_DH (lsr #17, _aj=4.6925, 128 KiB slab).

- `w47_hnf_lll12_ls64_asm`: overflow-safe `Vn`/`Vg` rounding restored in `.L_18`/`.L_3g`; `x29`/`sp` invariance asserted across `W47_33`; unbiased 64-prime audit incl. full `p[18]` fallback billed at `M.KZ = 338,000 Ir`.
