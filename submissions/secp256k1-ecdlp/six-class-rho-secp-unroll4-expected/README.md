# six-class-rho-secp-unroll4-expected (secp256k1-ecdlp)

Claim: `time_log2 = 1258566/10000` (125.8566, exact `E_ledger <= 2^125.856563`), with worst-case cap `W_cap <= 2^126.079654`. Success probability is greater than 0.3900101 and therefore at least 0.39. Peak memory is below 2^72 bytes. Preprocessing is capped at 2^59 units and included in the total. No nonuniform advice.

Base: `b5de673a` (`six-class-rho-secp-fused-x3-1260864`, 126.0864). New here:
1. 4x unrolling of `pass1` and `pass2` in `kernels/gen_loops.py` for batch size `n = 4*k + 1` (e.g. `n = 32769` in production), cutting `pass1` to `414/4 = 103.5` instructions/walk and `pass2` to `1854/4 = 463.5` instructions/walk (`step = 644`, `traversal = 668`, `doubling = 794`).
2. Certified early-exit expected Phase 1 computation `E[min(T, S_ops)]` via an alternating Taylor series upper bound on `integral_0^U exp(-u^2/2) du` (`U = sqrt(2*ln(1/(1-p0))) < 1`).

`certificate.py` proves both `E_ledger` and `W_cap` in exact integer/rational arithmetic. `experiment.py` with `"kernels": true` executes the 4x unrolled loops in its AArch64 interpreter with zero mismatches across 129 checked walks.
