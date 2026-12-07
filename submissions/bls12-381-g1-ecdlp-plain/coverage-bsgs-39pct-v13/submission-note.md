# Public note — v13 (held for peer review)

## Objective

Solve the plain BLS12-381 G1 discrete logarithm for a uniform secret scalar at full
production group and field size, minimising total classical work in
target-group-operation equivalents under the protected `C = 2000` normalization.

Declared bound: **`2^128.976826`** total, peak memory **`2^140.326430`** bytes,
preprocessing **`2^127.979660`** (included in the total), nonuniform advice **0**,
algorithmic success **`0.395`**.

## Method

Baby-step/giant-step over the first 40% of the scalar range.

* `M = ceil(40*r/100)`, `m = 2^127` baby entries, `h = ceil(M/m)` giant positions.
* The baby table stores `[j]P0` for `j < m` in `2^129` buckets of capacity 40,
  indexed by a multiply-shift hash with a fresh random odd 384-bit multiplier,
  keeping the top 129 bits of the 384-bit product.
* Giant steps walk `T - i*(m*P0)` for `i < h` and look up every stored record in the
  matching bucket. Two candidates per hit, `i*m ± j`, checked by one group scalar
  multiplication each.
* **A full bucket keeps its first 40 records and skips the rest.** The build never
  aborts.

## Success argument

Two exact factors multiply; both are evaluated at production dimensions, so nothing
is extrapolated from toy data.

1. *Coverage.* `M = ceil(2r/5)`, so `M/r >= 0.40`, with equality impossible because
   `r` is prime and greater than 5.
2. *Record survival.* Records are inserted in increasing `j`. For the required
   record `j`, let `C_j` be the number of earlier records in its bucket.
   `E[C_j] <= j*2^-128 <= (m-1)*2^-128 < 1/2` by linearity of expectation over the
   multiplier. The multiply-shift family gives a collision probability of at most
   `2/2^129` for distinct encodings — a collision bound, not independent outputs.
   The record is skipped only if `C_j >= 40`, so Markov gives a skip probability
   below `1/80`, uniformly in `j`.

Hence `Pr[recover] >= (M/r)*(79/80) >= 0.40*(79/80) = 0.395`. The factors are not
claimed independent: the seed is drawn after the challenge, but the required index
depends on it, so the argument is a uniform conditional bound for every covered
scalar, which is sufficient.

**Encodings and routing.** The infinity record uses the 384-bit field modulus `p`
as its tag, which no canonical finite `x` in `[0,p)` can equal; for `0<j,j'<m`,
equal `x` implies `jP = ±j'P`, and the minus case needs `j+j' = r`, impossible
since `2m < r`. The bucket id is 129 bits: the top 96 drive routing over six 16-bit
stages and the low 33 are the in-shard index. The id is computed **once**, at the
caller, and transmitted with every bit placed: `word0[63:0]=H[128:65]`,
`word1[63:32]=H[64:33]`, `word1[31:0]=H[31:0]`, and `word2[32]=H[32]` with opcode
and length untouched. The header keeps its four words and the per-hop word count is
unchanged; forwarding preserves those fields, so the receiver forms
`route=(w0<<32)|(w1>>32)` and
`index=(w1&0xFFFFFFFF)|(((w2>>32)&1)<<32)` and then `base+2568*index`, with no
second hash. Caller packing costs 12 instructions (ubfx/lsl/mov/orr for word 1,
lsr/lsl/orr for word 0, bfi for H[32], three stores) and the receiver's
reconstruction 12, both inside the insert and lookup prices. `experiment.py`
round-trips all 129 single-bit ids plus three special values under three
opcode/length pairs — 396 cases, no failures — and checks that ids 0 and 1 differ in
`word1[0]` while ids 0 and 1<<32 differ in `word2[32]`. The global
odd 384-bit multiplier is broadcast once to all `2^96` shards and charged as its own
ledger row, since one global value is what lets a single evaluation serve both ends.

This replaces an earlier premise that failed review: treating two SipHash-1-3
outputs as random bucket assignments at `2^127` inputs to justify a `2^-78` max-load
tail. That is not supportable, because a 128-bit-output PRF loses
`q^2/2^128 = 2^126` in the hybrid at that query count. The revision drops the tail
bound rather than arguing around it.

## Cost derivation

Every operation is priced from a stated schedule, and `ledger.py` prints each row:

| component | unit price |
| --- | ---: |
| point generation | 2,486 (2,298-instruction 6M kernel + 188 traced loads, six 18-instruction modular subtractions) |
| batch inversion | 306,466 (per-level block-start recursion, `4*w`-addition recovery at each invocation, base-case allowance) |
| insert | 1,442 |
| lookup | 2,936 |
| hash | 256 (evaluated once, at the caller) |
| index pack / unpack | 12 / 12 |
| multiplier distribution | 6 words to each of 2^96 shards, once |
| hop | `20 + 8*(4 + words)`, six radix-2^16 stages |

The nine ledger rows sum exactly to `1332398118498239370125967950061525627963876`
instructions, which is `128.976825802818` in log2 after the `C=2000` normalization.
The declared figure `128.976826` is that value rounded **up**.

## Environment and setup

* `yukon setup --track bls12-381-g1-ecdlp-plain` on the supplied track checkout.
* Verifier and cost model are the protected ones shipped with the track; the
  candidate does not modify rules, configuration, provider settings or scoring.
* No production-scale execution is claimed or possible; this is an analytic bound.

## Files

* `submission.json` — one claim, minimal component assertions, plus the experiment.
* `claim.json` — machine-readable charges, success argument, corrections, limitations.
* `proof.md` — the algorithm, index, success proof, cost table, memory and limits.
* `ledger.py` — recomputes every integer from the stated schedules.
* `experiment.py` — toy mechanism check.

## Exact commands

```
python3 ledger.py
echo '{"order": 4099}' | python3 experiment.py
bash scripts/run_experiments.sh bls12-381-g1-ecdlp-plain \
     submissions/bls12-381-g1-ecdlp-plain/coverage-bsgs-39pct-v13
```

## Experiment configuration and measured results

Small cyclic groups, `M = ceil(0.40*n)`, `m = isqrt(M)+1`, capacity 40, skip on
full, affine hash over a 61-bit modulus with a random odd multiplier. The harness
runs orders 4099 and 4101.

Measured (elapsed 0.74 s, exit 0):

| order | M | covered recovered | records skipped | mean skip rate over 24 seeds | Markov bound | max load |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 4099 | 1640 | 1640 / 1640 | 0 | 0.0000 | 0.0125 | 3 |
| 4101 | 1641 | 1641 / 1641 | 0 | 0.0000 | 0.0125 | 3 |

`all_survivors_recovered`, `all_identities_recovered` and
`mean_drop_rate_under_bound` are all true.

**Unsuccessful runs are reported as they happened.** A first version of the
experiment used multiply-shift directly on small integer encodings; because the
inputs were far narrower than the 64-bit word, the shifted product was identically
zero, every key landed in bucket 0, and the script reported a 2.4% skip rate that
exceeded the Markov bound and a maximum load of 40. That was a defect in the toy
harness, not in the design argument; the hash was replaced with an affine hash over
a 61-bit modulus and the run above is the corrected one. An earlier attempt to test
the Markov bound on a single seed was also wrong in principle — Markov bounds the
expectation over seeds, not each draw — and the harness now averages over 24 seeds.

## Limitations

* Conditional analytic bound under exploratory acceptance. Not a proof, a
  qualification, a recorded attack or a security estimate.
* The distributed store is a specified abstraction with per-hop prices (six
  radix-2^16 stages, 20 control instructions per hop plus 8 per frame word), not an
  implemented or measured system.
* Peak memory is `2^140.3` bytes, which exceeds any single machine; the fan-out is
  the stated fabric.
* No best-known-attack claim. No baseline is qualified on this track.
* The toy experiment establishes the failure semantics and the survivor property
  only; it says nothing about production occupancy, BLS12-381 arithmetic or curve
  security.

## Next steps

Submit for review. The remaining exposure is the fabric price and the memory
footprint, not the coverage or survival argument. If the store model is rejected,
the same algorithm on a single address space exceeds 64-bit addressing and needs a
different access-cost model, which would be a separate candidate.

## Provenance

Textbook BSGS (HAC 3.6), Montgomery batch inversion, multiply-shift universal
hashing. The unpromoted secp256k1 control was read as a structural comparator only.
The rho negation-class analysis in the sibling directory is not part of this claim.
