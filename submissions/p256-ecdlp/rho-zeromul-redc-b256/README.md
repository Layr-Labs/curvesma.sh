# p256-ecdlp — rho-zeromul-redc-b256

Native 64-bit zero-`MUL` Montgomery `REDC` (`56` insns) + symmetric `4x4` squaring (`132` insns) + honest `M=4096` batch inversion + explicit `H(6)` routing (`1,204` insns/leaf, computed `2^126.7383 <= 2^126.80`).
