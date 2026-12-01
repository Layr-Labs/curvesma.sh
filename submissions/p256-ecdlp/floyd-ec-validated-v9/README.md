# p256-ecdlp: floyd-ec-validated-v9

Ninth submission in this revision chain. The eighth submission's
five-curve measurements were reproduced and accepted, and its
construction, recovery equation, and `C_div=1000` normalization were
accepted. It was rejected for one specific wording problem, not a code
problem: its claim said the kernel simulation uses "no full-precision
integer arithmetic at any intermediate step," but the code computes `I`'s
exponent `e = mod-2` by ordinary subtraction, extracts each loop bit by
shifting the full-width multiplier/exponent/sample, and passes whole
256-bit Python integers into and out of each call to the addition kernel
`A`. Only `A`'s own five-step body -- the part the `(m-1)+(m-1)`
carry-correctness argument is actually about -- is performed on
individual masked limbs throughout; the surrounding loop-driver code was
never claimed, or needed, to be.

No code changed in this revision (`experiment.py` is byte-identical to
the eighth submission's). `proof.md` and `submission.json` now state the
limb-level claim at its accurate scope: `A`'s own sequence, which is what
the ledger's instruction counts price, not every line of the surrounding
harness.

Claimed score is unchanged: `time_log2 = 143.615561`, success probability
`>= 0.54` (measured `[0.6833333333333333, 0.71]` across five packaged
toy elliptic curves), memory `2^16.060696` bytes (`O(1)`), preprocessing
`2^28.097244`, nonuniform advice `0` bytes.
