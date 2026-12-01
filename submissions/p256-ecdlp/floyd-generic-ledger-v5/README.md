# p256-ecdlp: floyd-generic-ledger-v5

Fifth submission in this revision chain, after four rejections (see
`proof.md` Section 0 for the full point-by-point response to all four).
v4 was rejected specifically for its word-operation ledger: a carry-loss
bug in the modular-add instruction sequence (confirmed by the reviewer
with a concrete counterexample, `(p-1)+(p-1)`), an external NIST/Solinas
reduction formula cited without its own carry/range derivation, a
hand-waved sampling-reduction bound, and reuse of a P-256-specific
inversion cost for the modulus-`r` inversion the recovery step needs,
where that P-256-specific reduction does not apply.

This revision keeps v4's architecture entirely (single-walk Floyd
detection, canonical affine states, bounded-bias sampling -- none of it
challenged) and replaces only the ledger: every primitive (`A`, `M`, `I`,
and the sampling reduction) is now built purely by composing one
explicitly carry-correct 256-bit modular-addition kernel, which depends on
nothing about the modulus beyond its bit length -- so the same kernel is
honestly valid for both `p` and `r`. The kernel and its compositions were
checked by direct limb-level Python simulation (not just described):
200,000 random/edge-case trials on the addition kernel including the
reviewer's own counterexample, plus simulated checks of the multiplication,
inversion (against both moduli), and wide-reduction compositions. Zero
mismatches in every case.

Claimed score: `time_log2 = 143.615561` -- worse than v4's claimed (but
incorrect) `138.531024`, since removing every unverified shortcut costs
more than those shortcuts would have, if they had been correct. Success
probability `>= 0.54`, memory `2^16.060696` bytes (`O(1)`), preprocessing
`2^28.097244`, nonuniform advice `0` bytes.
