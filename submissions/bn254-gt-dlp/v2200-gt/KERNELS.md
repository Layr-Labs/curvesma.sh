# BN254 v2200 Scalar ARMv8.7-A+LS64+LSE Kernel Inventory
Dual-target `clang -Werror` clean (`arm64-apple-macos14` & `aarch64-unknown-linux-gnu`, `-march=armv8.7-a+ls64+lse -mgeneral-regs-only`): 0 SIMD/FP/SVE, 0 `x18`/`w18`, 0 `ADRP`/GOT/PLT/libc, strict C6.2.155 `ld64b`/`st64b` non-overlap. `no_ls64_scalar` & `no_lse_scalar` verified in `audit_bn_cm.py`.

|File|Src B|`.text` B|`.text` SHA256|Rela|Role|
|---|---:|---:|---|---:|---|
|`kernels_desc.s`|52957|18892|`c7ae296e0cc9886a`|0|S4 FP/PT descent, E8 sweep, S2 LLL|
|`kernels_pt.s`|51901|23164|`44a1e0e8ce81d1bc`|0|W22 Priv2x30 CRT14, W19 FB/pack, W20 norm, W21 tile8/rem3|
|`kernels_v32.s`|51018|586200|`3d37ea7875e1a798`|3|S2 upper, W18 2-sided B1, W19 LA/SM|
|`kernels_w11_boot_ecm.s`|60206|24868|`a8c69376c596f502`|77|S4 boot LLL/SVP, Suyama-12 ECM|
|`kernels_w11_cof_b15.s`|59094|1279496|`de1576d2d6b20e6b`|0|W10-W17 NTT/COF, W20 B1.5 unfold/scanzero|
|`kernels_w11_dmr.s`|52972|871912|`0ee04572e9c25f5e`|0|W22 14T `W22_DL3_FAST`, T6/T11/T3, drain_r256, W20 SRT|
|`kernels_w11_s4.s`|59212|134884|`1518a1b9350fb725`|0|S4 Q2 ellipse, W20 S4 PP3/P2 wheel|

## Wave-22 Emulated Constants
- `W22_DL3_FAST` (13 `W22_G_CFGS_OPT` shapes + `8k`): `max_nb=29`, `2^30*1032 B=1.11 TB<<4096 GiB=A8`; `Em` bit-exact (`113/113`, `0` err, `8/8` carry, `dyn=21.587 raw`), `a_dl3=23.7326<=24.50` (`no_ls64=26.8826`), `b_dl3=31.50`, `u_up=21.0945<=21.20`.
- `_w22_crt14_priv2x30_u384_ls64_asm`: 14-limb (836b) `2x30b` Priv-RAM CRT14 (`58 ld64b`/word, Q56 `#32`); `Em` bit-exact (`32/32`, `0` err), `673.0 Ir/word` -> billed `+5%` `708.0` (`no_ls64=891.0`).
- W21 `T6`/`T11`/`T3`, `w15_e8_owner_drain` (`dr_lo=1.254`, `dr_hi=1.257`), `w21_b15_build_batch_{fwd,rev}_ls64` (`1.5173<=1.53`), `w21_pt_build_rem3_fill_ls64_asm` (`18` ops/64) live-verified.
