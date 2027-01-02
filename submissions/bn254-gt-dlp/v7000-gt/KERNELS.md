# v7000-honest-9dslab scalar ARM64 kernels

All three replacement kernels are scalar general-register AArch64 in
`kernels_w27.s`. They assemble with `--target=aarch64-linux-gnu`,
`-mgeneral-regs-only`, `-Wall -Wextra -Werror`, and fatal assembler warnings.
There are no vector, floating-point, compiler-runtime, or external-call
dependencies.

| Kernel | Differential coverage | Worst Ir |
|---|---|---:|
| `opt2_cone3_exact_asm` | 3,118 points, 527 orbits, zero misses/dupes/mismatches | 204 |
| `box3d_lookup_asm` | 176 signed, face, corner, radius, and miss cases | 17 |
| `slab9d_inner_asm` | 2,948 cases over 8 q-shells and 16 subshells | 35 |

The cone constructs all six signed C3 images and selects the signed
lexicographic maximum. The box performs explicit two-sided `i-r`/`i+r`
loads only after both signed boundary checks. The slab kernel performs the
byte hit and exact previous/next strip rule; invalid q, row, subshell,
stride, width, and strip values return a miss. Prologue, epilogue, branches,
and returns are included in the measured instruction counts.

The live model charges 204 per cone basis, `17/(2*k3*k4*k5)` per amortized
box lookup, and `35/(2*16)` per amortized slab byte-hit component. The audit
recomputes these maxima from the shipped source. Benign `orr xzr,xzr,xzr`
insertions retain behavior; arithmetic corruptions must fail emulation even
when the normalized source hash is repinned.

The 14 winning 9D-slab shell witnesses and seven 9D-eb witnesses are
regenerated independently with four samples per case. The audit compares
all costs and positive Gram-norm sums to `c6_witnesses.b85`. There is no
hardcoded -35.08 mbit shortcut and no weighted-Gram best-of increment.

The preserved W59/w5170 kernel inventory includes
`_w29_o4_fastpush_asm`, `w30_polx_7d_get_stub_ptr`,
`_w42_slab_npk1_off_ls64_asm`, `_w43_slab_t8_ls64_asm`,
`v5050_dl3_s4_ls64`, `w5220_h3_chord_setup_ls64_asm`,
`w32_crt14_p51_priv52_u384_ls64_asm`,
`w32_b15_unfold_full8_ls64_asm`,
`_w32_crt10_priv47_u256_ls64_asm`,
`_w32_pack_priv40_u256_g10_ls64_asm`, `w48_hnf_lll12_ls64_asm`,
`w49_pt16_fused_ls64_asm`, `_w20_srt_leaf_198_asm`,
`_w20_srt_leaf_383_asm`, `w52_ntt_r64_lo_ls64_asm`,
`w58_ntt_leaf64_lo_ls64_asm`, `w52_b15_unfold_z12_1span_dir_asm`,
`w5170_la_unit4_ls64_asm`, `w5170_la_row_tail_z6_ls64_asm`,
`_w20_srt_leaf_472_asm`, and `w55_ntt_r64_mid158_ls64_asm`.
`w5170` retains `Nr=16`; #5360 retains recorded-map and Gram rank 115/115.
