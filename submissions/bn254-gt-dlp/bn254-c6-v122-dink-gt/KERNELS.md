# KERNELS.md: scalar ARMv8.7-A `+ls64` kernels

`kernels_v32.s`/`kernels_pt.s` (`.arch armv8.7-a+ls64`, GPRs `x0..x30` except `x18`, `simd=0`) compile with Clang `-mgeneral-regs-only -Wall -Wextra -Werror` (`0/0`); parsed/live-emulated hot loops have `0` errs/`isa_violations=0`.

## 1. Sieve, NTT, CRT and Broadcast Kernels

Bounds: `proof.md` §2.

## 2. Descent Kernels, `+ls64 _bareiss_swap_gen`, Flow-Exact Bareiss LLL & T2 ECM

Bounds: `proof.md` §§3–4.

## 3. `kernels_pt.s`: 2-Tier PT, Theorems A–B & Deterministic `E_min` `C_LAT_EXC`

Bounds: `proof.md` §6.
