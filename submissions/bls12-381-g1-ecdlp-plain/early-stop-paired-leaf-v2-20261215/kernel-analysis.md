# BLS12-381 G1 kernel analysis (v2 ledger, repriced)

CIOS Montgomery multiplication, 6x64 limbs (verify_fp.py checks output
a*b*R^-1 mod p on random inputs).

Pricing basis: reference count. Reference blst base-field multiply is
383 instructions; compiled C in this package (fp_mont.c -> fp_mont.s)
counts 677 dynamic instructions including prologue/spills. Priced
M=S=383, canonicalisation 150. The earlier hand budget M=333/S=315
with canonicalisation 128 rested in part on a 4-instruction
limb-product carry sequence that is algebraically wrong: the incoming
carry was never added to the low limb. A correct straightforward
sequence is 6 instructions per limb product. No hand-assembly saving
is claimed.

Canonicalisation priced 150/leaf (itemised estimate 128: beta x via
64-bit chunk tables built in-run and charged 86, beta^2 x subtraction
18, min of three 24; priced at 150 for margin).

Per-leaf ledger: batch inversion 575 (1.5M, M=383) + lambda 383 +
lambda^2 383 + overhead 50 + canonicalisation 150 + expected probing
12 + shard routing/transfer/ack/coordination 24 + preprocessing
amortised 12 = **1589 instructions/leaf**.

Success model: 6-fold classes, per-channel derivation in proof.md,
s(L)=1-exp(-5L^2/(12N)), cap 5sqrt(N), expected leaves cold
0.53572sqrt(N) = 2^125.236. Score = 125.236 + log2(1589/2000) =
**124.903**, claimed **124.96** (margin 0.057).

Sensitivity: hand kernel M=333/S=315 with canonicalisation 128 if
established would give 1374/leaf, score about 124.69; M=S=450 and
canonicalisation 170 gives 1843/leaf, score about 125.12. Expected
probing 12/leaf: 1.05 expected probes integrated over the stopping
load distribution at 6/probe plus 4 insert. Probe cap 4096; abort
probability below 2^-5435 per run under random-hashing Chernoff/KL
bound at max load 0.172. Worst-case opened-run work 2^132.20 units.
Table sharded over 2^73 home nodes x 2^58 slots = 2^63 bytes/node;
generator nodes at most 2^20, early-stop overshoot at most 2^41
leaves.
