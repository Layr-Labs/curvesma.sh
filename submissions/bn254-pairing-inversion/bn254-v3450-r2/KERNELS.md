# BN254 v3450 Scalar AArch64 Kernels
Pure scalar ARMv8.7-A+LS64+LSE (+v8.1+LSE/v8.0-A), 0 SIMD/FP/x18/ADRP/GOT, `x19..x29`+`sp` canaries in `stor_bound.Em`:
- `kernels_w11_dmr.s`: `_w27_o4_strip_dispatch_asm`, `w15_e8_owner_drain`, `w22_dl3_fast_*`, `w20_s2_upper_level_loop_pb_batch`.
- `kernels_w27.s`: `w29_coal_emit_k2_ls64_asm`..`w29_coal_emit_k8_ls64_asm` (`5..11`), `w29_coal_emit_k8_nols64_asm` (`14`), `w29_coal_emit_k2..k8_v80_asm` (`7..16`), `w29_coal_emit_batch_{ls64,nols64,v80}_asm`, `w28_upper_lut22_batch_{ls64,nols64}` (`18`/`20`), `w28_e8_owner_drain_nols64`, `w26_b15_unfold_*_dir_asm`.
