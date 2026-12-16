# six-class-rho-secp-gated-1258841 (secp256k1-ecdlp)

Claim: `time_log2 = 1258841/10000` (125.8841). Success probability is at least
0.3900010 and therefore at least 0.39. Peak memory is below 2^72 bytes.
Preprocessing is capped at 2^59 units and included in the total. No advice.

Base: `six-class-rho-secp-nogate-12608633` (`a86993b3`, 126.08635).
Upgrade: Optimal `FIX-U` 64-bit pre-walk gate (`K_GATE = 10064211529000545077`,
`P_GATE = K_GATE / 2^64 = 0.545582`) paired with `P0 = 0.715` (`tau = 1.25527`)
and `DP_BITS = 65` (preserving `D_cap = ceil(2^63.83)` and `< 2^72` B store),
certified in exact integer arithmetic by `certificate.py` (`W_ledger = 2^125.884067272`).
