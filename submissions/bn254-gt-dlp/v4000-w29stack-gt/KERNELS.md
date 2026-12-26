# v4000 Kernels (AArch64 ARMv8.7-A+ls64+lse)
9 assembly files, 18/18 dual-target clang -Werror clean, zero x18/ADRP/SIMD/FP, stripped SHA-256 pinned in audit_bn_cm.py.
- _w29_o4_fastpush_asm (kernels_w11_dmr.s): 4-insn W29-ELL4D O4 push, emulated in v20_lat_b2.verify_w29_ell4d.
- w9_polx_7d_get_stub_ptr (kernels_w27.s): 168 PolX 7D stubs + w22_dl3_fast_8k E2E.
- seg_desc_sieve_hit8 (kernels_v32.s): 26-insn 3-op fused K_DH (_aj=7.85).
