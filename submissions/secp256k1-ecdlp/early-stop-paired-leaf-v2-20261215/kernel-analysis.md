# secp256k1 kernel analysis (v2 ledger, repriced)

Normal-form schoolbook product plus special reduction
2^256 = 2^32 + 977 (verify_secp.py checks the algorithm and
canonicalisation consistency on random inputs).

Pricing basis: compiled count. Compiled C (secp_mul_models.c -> .s)
counts 129 instructions including prologue/loads/stores for special
reduction, 180 for sparse Montgomery (dense p'). No separate compiled
squaring count is supplied, so squaring is priced at the same count:
M=S=129. The earlier hand budget M=103/S=90 rested on a 4-instruction
limb-product carry sequence that is algebraically wrong: the incoming
carry was never added to the low limb. A correct straightforward
sequence is 6 instructions per limb product. No hand-assembly saving
is claimed.

Canonicalisation 76/leaf: beta x via 64-bit chunk tables built in-run
and charged (48), beta^2 x = -x-beta x (12), min of three (16).

Per-leaf ledger: batch inversion 194 (1.5M, M=129) + lambda 129 +
lambda^2 129 + overhead 35 + canonicalisation 76 + expected probing
12 + shard routing/transfer/ack/coordination 24 + preprocessing
amortised 9 = **608 instructions/leaf**.

Success model: 6-fold classes, per-channel derivation in proof.md,
s(L)=1-exp(-5L^2/(12N)), cap 5sqrt(N), expected leaves cold
0.53572sqrt(N) = 2^125.807. Score = 125.807 + log2(608/1000) =
**125.088**, claimed **125.15** (margin 0.062).

Sensitivity: hand kernel M=103/S=90 if established would give
504/leaf, score about 124.82; M=S=150 and canonicalisation 90 gives
695/leaf, score about 125.28. Expected probing 12/leaf: 1.08 expected
probes integrated over the stopping load distribution at 6/probe plus
4 insert. Probe cap 4096; abort probability below 2^-3629 per run
under random-hashing Chernoff/KL bound at max load 0.255. Worst-case
opened-run work 2^133.75 units. Table sharded over 2^73 home nodes x
2^58 slots = 2^63 bytes/node; generator nodes at most 2^20,
early-stop overshoot at most 2^41 leaves.
