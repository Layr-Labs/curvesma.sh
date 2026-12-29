# six-class-rho-secp-madd-f1-1260797 (secp256k1-ecdlp)

Claim: `time_log2 = 1260797/10000` (126.0797). Success probability is greater
than 0.3900101 and therefore at least 0.39. Peak memory is below 2^72 bytes.
Preprocessing is capped at 2^59 units and included in the total. No advice.

Six-class (negation + GLV) parallel Pollard rho on secp256k1 with R = 2^20,
checkpoint-only cycle detection, rare-event field kernels, and a **fused**
formation of `x3 = λ² - x_W - x_T` (15 instructions vs two `fe_sub` at 18).
The ordinary step is **644 instructions** (105 + 465 counted AArch64
instructions + 74 analytic rows), doubling **791** and traversal **668**.

Base: b5de673a `six-class-rho-secp-fused-x3-1260864` (126.0864). New here:
the F1 truncated-product canonical-index row accumulates its four low-half
products with three scalar AArch64 `madd` instructions (one `mul` + three
`madd` instead of four `mul` + three `add`), cutting the F1 row from 17 to 14
and the analytic rows from 77 to 74. `certificate.py` proves the bound in exact
integer arithmetic. `experiment.py` with `"kernels": true` executes the loops
with zero mismatches.
