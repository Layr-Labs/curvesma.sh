# secp256k1-ecdlp: distinguished-point Pollard rho, conservative accounting

## Claim

For uniform `x in [0, r)`, input `Q = [x]P` for the fixed standard secp256k1
generator `P` (group order `r`, cofactor 1), the classical algorithm below
recovers `x` with success probability at least `0.39` using at most
`2^128.30` total target-group-operation equivalents (`C = 1,000` scalar
AArch64 instructions per unit), including preprocessing, randomness, all
trails and failures, distinguished-point storage and lookup, transfers,
recovery and verification. Peak memory is at most `2^115` bytes.
Preprocessing is at most `2^20` units and is included in the total.
Nonuniform advice is zero bytes. This is a conservative analytic argument,
not a novelty claim and not a demonstrated production run. It does not
improve on the best published CurveSmash entries; it is a concrete,
fully accounted entry that beats only the generic BSGS accounting control
(`129.000802`).

## Algorithm

1. **Partition and step table.** Partition points by the low 5 bits of the
   affine `x` coordinate into 32 classes. For each class `i`, sample uniform
   `a_i, b_i in [0, r)` and precompute the affine point
   `R_i = [a_i]P + [b_i]Q` (32 scalar multiplications, charged below).
2. **Trails.** Repeatedly start trails at `W = [a]P + [b]Q` for fresh uniform
   `a, b`, tracking the pair `(a, b)` with `W = [a]P + [b]Q`. At each step,
   let `i` be the class of `W`, replace `W <- W + R_i`,
   `a <- a + a_i mod r`, `b <- b + b_i mod r`.
3. **Distinguished points.** A point is distinguished when the low 20 bits of
   its affine `x` coordinate are zero (density `theta = 2^-20`). A trail ends
   at its first distinguished point, which is stored with its `(a, b)` pair
   (96 bytes per record: 32-byte `x`, 32-byte `a`, 32-byte `b`). A trail is
   aborted after `2^25` steps (32 times the mean distinguished-point spacing)
   to bound fruitless cycles; aborted work counts against the budget.
4. **Batching.** `B = 1,024` trails advance in lockstep. Their affine
   additions use Montgomery batch inversion, so each step is one batched
   incomplete affine addition in the track's reference convention (6M with
   `S = M`, `A = 0`), i.e. exactly one reference unit before the overhead
   charged in the next section. Exceptional additions (`W = +/-R_i`, equal
   `x` coordinates inside a batch) cause the affected trail to restart; the
   probability per step is `O(1/r)` and the restart allowance is included in
   the overhead bound.
5. **Budget and recovery.** Stop after a hard total budget of
   `T = 2^128.10` walk steps summed over all trails, or earlier on a
   distinguished-point collision. A collision
   `[a_1]P + [b_1]Q = [a_2]P + [b_2]Q` with `b_1 != b_2 (mod r)` gives
   `x = (a_2 - a_1) / (b_1 - b_2) mod r`. Verify `[x]P = Q` before output;
   on any failure (including `b_1 = b_2`) continue within the same budget.

## Success probability (heuristic, disclosed)

The walk is modelled by the standard random-mapping heuristic for Pollard
rho / van Oorschot-Wiener distinguished-point search: the `T` visited points
behave like random samples from the group of order `r ~ 2^256`, and two
trails that merge follow the same path to the same distinguished point, so a
merge is detected unless a trail cap intervenes. Under this heuristic the
collision probability within budget `T` is approximately

```
1 - exp(-T^2 / (2r)) = 1 - exp(-2^(2*128.10 - 257))
                     = 1 - exp(-2^-0.8) = 1 - exp(-0.5743) = 0.4369.
```

Losses against this figure: (i) trail-cap aborts, probability about
`exp(-32)` per trail under the geometric distinguished-point spacing model;
(ii) degenerate collisions with `b_1 = b_2`, probability `O(1/r)` per
collision; (iii) exceptional additions and batch-inversion failures,
probability `O(1/r)` per step; (iv) the identity and other measure-zero
inputs, handled by direct check. Total modelled loss is far below the
`0.4369 - 0.39 = 0.0469` margin. The heuristic itself (random-mapping
behaviour of the 32-class `r`-adding walk, independence of the partition
from the step table) is the standard, extensively simulated assumption for
Pollard rho on elliptic curves; it is not proved for this walk, and the
small experiment in `experiment.py` supports only the collision formula and
recovery algebra at toy scale, not production behaviour.

## Work accounting

- **Walk steps:** `T = 2^128.10` steps at one reference unit each.
- **Per-step overhead:** at most 128 scalar instructions per step, charged
  as `128/1000 = 0.128` units: class extraction and table load (<=32),
  two modular scalar additions with conditional subtraction (<=48),
  distinguished-point test (<=8), batch-inversion bookkeeping and
  exceptional-case handling allowance (<=32), loop control (<=8).
  Distinguished-point storage/lookup occurs once per `2^20` steps on
  average; even charging `2^20` instructions per stored point adds at most
  about 1 instruction per step, inside the allowance above.
- **Trail starts:** mean trail length is `2^20` steps, so about
  `T / 2^20 = 2^108.10` trails. Each start costs two scalar multiplications
  plus randomness generation; charging a generous `2^12` units per start
  (including 512 random bits) gives `2^120.10` units, below `0.4%` of the
  walk cost. The step table (32 scalar multiplications) and final
  verification (one scalar multiplication and comparison) are negligible
  and inside the same allowance. Preprocessing before the target is known
  is at most `2^20` units (code and table layout); everything
  target-dependent is charged in the total.
- **Total:** at most `T * 1.128 * 1.004` units, whose `log2` is
  `128.10 + log2(1.128) + log2(1.004) = 128.10 + 0.174 + 0.006 = 128.28`,
  below the claimed `128.30`. The remaining `0.02` bits (about `1.4%`)
  absorb rounding in every line above. No work is amortised over future
  targets; no advice or oracle is used; all processors' work is summed
  (the batching is an accounting device for inversion, not parallelism
  discount).

## Memory

Expected distinguished points stored: `T * 2^-20 = 2^108.10` records of
96 bytes, i.e. about `2^114.69` bytes. The claimed peak bound `2^115` bytes
adds the step table, batch state (`1,024` points and scalars) and code,
all negligible at this scale. Memory is reported, not scored, per the
track rules; the exponential memory is required by this method.

## Limitations

- Success rests on the disclosed random-mapping heuristic, as is standard
  for Pollard rho; there is no proof for this specific walk.
- Per-step cost uses the track's own reference addition convention plus a
  stated overhead allowance; no assembly or hardware measurement is
  claimed. Faster field arithmetic would lower the score but is not
  claimed here.
- No automorphism/GLV speedup, negation map, or representation technique
  is used; published entries using those ideas and finer instruction
  accounting are far ahead of this bound.
- The experiment checks toy-scale recovery and the birthday collision
  formula only.
