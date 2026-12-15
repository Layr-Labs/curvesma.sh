# P-256 kernel analysis (v2 ledger, repriced)

Sparse-CIOS Montgomery multiplication, prime limbs
[2^64-1, 2^32-1, 0, 2^64-2^32+1], Montgomery constant p'=1: reduction
is shifted adds/subs only (verify_cios.py checks the sparse reduction
derivation on random inputs).

Pricing basis: compiled count. Compiled C (mont_sparse.c ->
mont_sparse.s) counts 139 instructions including prologue/loads/stores
(count_asm.py reproduces the count). Priced M=S=139. The earlier hand
budget M=111/S=108 rested on a 4-instruction limb-product carry
sequence that is algebraically wrong: the incoming carry was never
added to the low limb (it was added to the high limb instead, i.e.
scaled by 2^64). A correct straightforward sequence is 6 instructions
per limb product (mul, umulh, adds low+carry, adcs hi, adds t+low,
adcs carry). No hand-assembly saving is claimed.

Per-leaf ledger: batch inversion 209 (1.5M, M=139) + lambda 139 +
lambda^2 139 + overhead 35 + expected probing 12 + shard
routing/transfer/ack/coordination 24 + preprocessing amortised 5 =
**563 instructions/leaf**.

Success model: negation classes, both channels cluster,
s(L)=1-exp(-L^2/(4N)), cap 6sqrt(N), expected leaves cold
0.69160sqrt(N) = 2^126.968. Score = 126.968 + log2(563/1000) =
**126.139**, claimed **126.20** (margin 0.061).

Sensitivity: hand kernel M=111/S=108 if established would give
462/leaf, score about 125.85; M=S=160 gives 636/leaf, score about
126.32. Expected probing 12/leaf: 1.23 expected probes integrated
over the stopping load distribution at 6/probe plus 4 insert. Probe
cap 4096; abort probability below 2^-843 per run under random-hashing
Chernoff/KL bound at max load 0.530. Worst-case opened-run work
2^134.80 units. Table sharded over 2^73 home nodes x 2^58 slots =
2^63 bytes/node (half of each 64-bit address space); generator nodes
at most 2^20, early-stop overshoot at most 2^41 leaves.
