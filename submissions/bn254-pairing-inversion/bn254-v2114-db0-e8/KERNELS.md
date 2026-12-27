# BN254 bn254-v2114-db0-e8 Freestanding Scalar ARMv8.7-A+LS64 Kernel Inventory

All seven assembly files assemble cleanly with zero warnings under:
`clang --target=aarch64-linux-gnu -march=armv8.7-a+ls64 -mgeneral-regs-only -Wall -Wextra -Werror -c`

Strict ISA & ABI compliance across all seven ELF `.o` objects: zero SIMD/FP/SVE instructions or vector registers, zero `x18`/`w18`, zero `ADRP`/GOT/PLT/libc references, zero `.rodata`/`.data`/`.bss` bytes, strict ARMv8.7-A C6.2.155 `ld64b`/`st64b` non-overlap.

| File | Source Bytes | Functions | `.text` Bytes | `.text` SHA-256 (16 hex) | `.rela.text` | Role |
|---|---:|---:|---:|---|---:|---|
| `kernels_desc.s` | 54378 | 21 | 18892 | `c7ae296e0cc9886a` | 0 | Stage-4 FP/PT descent, E8 sweep, S2 prered LLL |
| `kernels_pt.s` | 57384 | 35 | 26924 | `31458899ae864233` | 0 | W19 FB roots + W20 full norm f/g + W21 tile-8 B1.5 build + W21 rem3-sweep fill & cost_q38 |
| `kernels_v32.s` | 54477 | 15 | 586200 | `3d37ea7875e1a798` | 3 | Stage-2 upper workflow, W18 2-sided B1 sector, W19 LA/SM |
| `kernels_w11_boot_ecm.s` | 65517 | 71 | 24868 | `a8c69376c596f502` | 77 | Stage-4 bootstrap LLL/SVP + Suyama-12 ECM |
| `kernels_w11_cof_b15.s` | 61400 | 30 | 1279496 | `de1576d2d6b20e6b` | 0 | W10-W17 NTT/COF + W20 B1.5 unfolded P2 + W20 scanzero |
| `kernels_w11_dmr.s` | 61626 | 21 | 875924 | `4f97761e7017597f` | 0 | W21 13-tier uniform BR=9 centrosymmetric DL3 + T6_DAG/T6_END/T11_END/T3_END + drain_r256 + W20 SRT leaves |
| `kernels_w11_s4.s` | 61874 | 35 | 134884 | `1518a1b9350fb725` | 0 | Stage-4 Q2 ellipse + W20 S4 PP3/P2 wheel |

## Wave-21 Live-Parsed Constants (`v20_lat_b2.verify_w20_dmr_asm`)
- `W20_DL3_SYM` 13 tiers (12 unique uniform `BR=9` shapes covering `[41.5, 66.5]` + `8k` test tier): `max_nb = 27`, `max_cells_mir = 134217728` (`138.5 GB << 4,096 GiB = A8`), `a_dl3 = 27.2423` (`no_ls64 = 33.5423`), `u_up = 21.0945` (`no_ls64 = 24.2445`)
- `W21_T6_DAG_BODY` / `W21_T6_END_BODY` / `W21_T11_END_BODY` / `W21_T3_END_BODY`: dispatch `c6 = 4` (`no_ls64 = 10`), `c6e = 2` (`no_ls64 = 5`), `c11e = 4` (`no_ls64 = 10`), `c3e = 1`, `pp3i_emit = 4`
- `w15_e8_owner_drain` (`.rept 256` unroll, `w21_e8_drain_r256`): `dr_lo = 1.254`, `dr_hi = 1.257`, `dr_nols64_add = +0.375`
- `w21_pt_build_rem3_fill_ls64_asm`: `.Lpf_b64 = 18` ops / 64 entries (`8 x st64b` = `0.28125 Ir/entry`)
- `w21_pt_build_cost_q38_batch_asm`: `.Lcq_loop = 18` static ops, zero `isqrt`/division
- `w21_b15_build_batch_{fwd,rev}_ls64` (`W21_T8F`/`W21_T8R`): `t8_ls64 = 1.5173 <= 1.5173` (`no_ls64 = 2.354 <= 2.36`)
