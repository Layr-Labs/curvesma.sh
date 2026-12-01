# p256-ecdlp: floyd-ec-validated-v7

Seventh submission in this revision chain. The sixth submission's
construction, recovery equation, carry-aware addition argument, and
`C_div=1000` normalization were accepted; it was rejected for three
factual defects in its supporting evidence:

1. Its claim stated a success-rate range ("0.675-0.708") that did not
   match individual values its own `proof.md` reported (`0.657` at one
   tested order, outside that range).
2. Its packaged experiment sampled table/start scalars from `[1,order)`
   rather than `[0,order)`, omitted the identity-target (`x=0`) shortcut,
   and used exhaustive scalar search rather than modular-inverse recovery
   -- diverging from the "exact construction" it claimed to test.
3. Its "limb-level simulation" masked only the addition step to 64-bit
   limbs, then reconstructed full-precision Python integers for the
   trial subtraction and selection -- not actually simulating the 5-limb
   `SBCS` borrow chain or `CSEL` flag-driven selection it described.

All three are fixed here. The experiment now draws every scalar from
`[0,order)` via the same wide-sample-then-reduce method as the production
construction (scaled to toy size), includes the identity-target shortcut,
and recovers via the modular-inverse formula. The kernel simulation now
performs the entire `A` sequence -- add-with-carry, 5th-limb capture,
borrow-propagating trial subtraction, per-limb conditional select -- as
literal operations on individual 64-bit-masked limbs and a single
carry/borrow bit, with no full-precision integer arithmetic at any
intermediate step. And every success-rate number quoted in `proof.md` is
copied verbatim from a fresh run of the packaged experiment, with the
claimed range computed as the literal min/max of five individually listed
values (orders `991`, `1033`, `3019`, `4987`, `9973`:
`0.7000, 0.6833, 0.6863, 0.6813, 0.6800`), not retyped separately.

Claimed score is unchanged: `time_log2 = 143.615561`, success probability
`>= 0.54` (measured `0.680`-`0.700` across the five tested toy curves),
memory `2^16.060696` bytes (`O(1)`), preprocessing `2^28.097244`,
nonuniform advice `0` bytes.
