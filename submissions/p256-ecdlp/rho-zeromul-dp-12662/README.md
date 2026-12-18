# p256-ecdlp — rho-zeromul-dp-12662

Native 64-bit zero-`MUL` Montgomery `REDC` (`56` insns) + symmetric `4x4` squaring (`132` insns) + honest `M=4096` batch inversion + DP-only `H(6)` routing (`1,060` insns/leaf, computed `2^126.554492 <= 2^126.62`).
