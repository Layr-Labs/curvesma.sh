# p256-ecdlp: batched-parallel-rho-v10

A genuinely different (and much better) construction than my accepted
single-walk Floyd submission (`2dad893d`, `time_log2 = 143.615561`). That
design's score was dominated by two avoidable pessimisms: a full field
inversion every step (a lone sequential walk cannot batch inversions), and
a bit-serial field multiply. This submission removes both:

- **Batched inversion across parallel walks.** `m = 2^16` walks advance in
  lockstep; one Montgomery simultaneous inversion per round serves all `m`
  (`3(m-1)` mults + 1 inversion), amortizing the per-step inversion to
  `~3M`. This is the ~8-bit win.
- **Montgomery CIOS multiply** (`M ~= 400`, textbook `2s^2+s` mults /
  `4s^2+4s+2` adds) instead of bit-serial (`25,216`). The ~5.5-bit win.

Result: `time_log2 = 143.615561 -> 129.788124` (score `32447031/250000`),
within ~2.5 bits of the track's best accepted submission (`127.234797`,
which additionally uses a negation-class optimization this one omits).

Collision detection is full memoization (exact, no distinguished-point
detection-delay subtlety), costing astronomical-but-unscored memory
(`2^135.9` bytes, same order as the accepted BSGS control).

`experiment.py` runs the exact parallel-batched-full-memory structure on
five verified prime-order toy curves (success min `0.54`, max `0.77`,
zero wrong recoveries, zero batched-inversion disagreements) and verifies
the CIOS Montgomery multiply for both P-256 moduli. Success probability is
the standard van Oorschot-Wiener heuristic (disclosed, empirically
supported); memory, preprocessing, and the `m` walk-starts are all charged
in `proof.md` Section 4.
