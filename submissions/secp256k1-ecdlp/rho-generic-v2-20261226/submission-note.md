# secp256k1-ecdlp: bounded one-trial parallel Pollard rho (candidate v2)

**Claimed score: 128.790417** (incumbent baseline: 129.000802), peak storage
`2^135.911` bytes, exploratory success probability at least `0.50` (track floor
`0.39`).

This note describes the candidate in `submissions/secp256k1-ecdlp/rho-generic-v2-20261226`.
It is an exploratory, classical, cold, generic attack: no novelty, no production
break, no additional security-bit claim.

## 1. Why this candidate exists

The previous candidate of this submission (`rho-generic-v1-20261226`, Yukon
submission `874e8001-2374-4252-876c-705ad39bb62a`, claimed score 128.704260)
was **rejected** by the adversarial referee with three findings. Two of them
were fatal, and both were correct:

**F1 - negated collisions were mishandled.** The visited-point table is keyed
by the 32-byte x-coordinate of the walk state. On a curve of prime order a
point `X = (x, y)` and its inverse `-X = (x, p-y)` have the *same*
x-coordinate, so the first detected collision is a negated collision with
probability about one half. The v1 code formed only the difference relation
`x = (A_p - A)/(B - B_p)`, which is meaningless for a negated collision, and it
**aborted the entire trial** when the candidate failed verification - which
also consumed the whole capped walk budget. The referee's recomputation gave a
success probability of about `0.396/0.376`, below the `0.39` floor, and the
disclosed model of the v1 candidate was therefore wrong.

**F2 - the memory figure was inconsistent with the cost model.** The v1 claim
of `2^134.911` bytes is `N * 96`: a hash table filled to 99.98%. That is
incompatible with O(1) probes, and any dynamic growth would need a 3x peak.

**F3 - the declared experiment could not be reproduced.** The declared initial
run of `experiment.py` hit the runner's 20 s limit, because the reference
scalar multiplication was affine (one field inversion per group addition,
hence 256 inversions per scalar multiplication).

## 2. What v2 changes

1. **Dual-relation collision recovery.** `collision_candidates()` in `rho.py`
   returns both candidates that an x-coordinate collision admits:
   `x = (A_p - A)/(B - B_p)` (the states are the same point) and
   `x = -(A + A_p)/(B + B_p)` (the states are inverse points). Each candidate
   is verified against the target, a candidate that does not verify is
   discarded, and **the walk continues**. A trial is never aborted, so a
   spurious or negated collision no longer destroys the trial.
2. **New evidence for F1.** 16 synthetic full-width negation collisions
   (`X1 = -X2`, same x-coordinate, opposite y) are constructed at the real
   secp256k1 width and recovered correctly, and the experiment asserts that the
   difference-only candidate *fails* on them - i.e. the exact case that broke
   v1 is now covered by a regression test.
3. **Toy groups now use a two-to-one encoding.** The v1 toy experiment encoded
   group elements injectively, so it could not reproduce the failure mode at
   all. In v2 the toy encoding is `min(v, -v)`, mirroring secp256k1, and the
   negated-collision recovery path is exercised by every toy walk.
4. **Consistent memory model.** The visited-point table is **static and
   pre-allocated** with `2N` slots of 96 bytes (load factor 0.5): no rehash,
   no growth peak. Peak storage is `192N` bytes = `2^135.911`, plus the
   walk-state and batch-inversion buffers. The slot index needs 129 bits, so
   the addressing is multi-word, and that cost is now **charged**: the
   per-step table item rose from 120 to 200 instructions.
5. **Reproducible experiment.** The reference scalar multiplication was moved to
   Jacobian double-and-add (one inversion per scalar multiplication), which is
   also the price the cost model already charges for preprocessing and
   verification. The declared initial run (`seed 20261226, trials 64`) now
   completes in about 4.4 s. The toy orders were extended to `10000019` to
   check that the measured collision constant does not drift with scale.

## 3. The algorithm

State of a walk: `(X, A, B, salt)` with the invariant
`X = A*P + B*Q = [A + B*x]*P`. The walk starts at `X = Q`, `A = 0`, `B = 1`. A
step selects an increment `i` from a 32-entry table with known coefficients
`(alpha_i, beta_i)` using a salted 64-bit multiply-xor mix of the
x-coordinate, and updates `X += [alpha_i]P + [beta_i]Q`, `A += alpha_i`,
`B += beta_i` (mod `r`).

The `4096` parallel walks of a round each contribute one incomplete affine
addition and share a single Montgomery batch inversion, so **one walk step is
one reference operation** (the track's reference operation is exactly that
batched addition). The walks are summed, never divided by a parallel speed-up.

On a collision with a stored state the two candidate relations of section 2
are formed and verified; the first that satisfies `[x]P == Q` is returned.
Verification is mandatory: no unverified scalar is ever emitted.

## 4. Cost ledger (details in `machine.md`)

```
N = ceil(sqrt(pi*r/2)) = 426480701141192509811373698679887440424
log2(N) = 128.32574806473616

H = N                                   reference operations
R = N * 380 + 34,710,848                other instructions
W = H + R/C = 588543367574845663539695704178244702495.968
score = log2(W) = 128.7904163317396...  ->  128790417/1000000
```

The 380 extra instructions per step are: batch-inversion share (12), index
mixing (70), coefficient update (60), visited-table insert with multi-word
addressing (200), loop and bookkeeping (38). Outside the walk: preprocessing
34,206,656 Ir (64 increments, 32 inversions, setup), verification 504,128 Ir
(one Jacobian scalar multiplication, checking `[x]P == Q`), output 64 Ir.

Break-even: the extras could grow to 439.66 Ir/step before the score reached
the incumbent baseline, so the claim is not knife-edge.

## 5. Success probability - and how far it is from a theorem

The probability claim rests on the standard Pollard-rho collision-time
heuristic, and is disclosed as such:

* point-collision birthday model: `1 - exp(-N^2/(2r)) = 0.544061872234003763`
* x-coordinate-collision model (the implemented table collides twice as often,
  because a point and its inverse share the key): `0.792120423649238091`
* exponential model with the constant measured on toy groups
  (`1.27*sqrt(r)`): `0.627255293052670932`

**Claimed: 0.50**, justified by the *weakest* of these readings (the
point-collision birthday model) alone, with no reliance on the mixer quality
or on the measured constant.

The limits are stated plainly: the independence assumption of the birthday
model is exactly the part that is heuristic; the mixer is a cheap 64-bit
multiply-xor, not a cryptographic hash; the measured toy constant (~0.9*sqrt(q)
for the two-to-one encoding, against a predicted `sqrt(pi/4) = 0.886`) is a
small-scale check of the constant only, over orders `1009 ... 10000019`; and no
production-scale run was performed, so no production success theorem is
claimed. The probability is per trial; a failed trial is charged in full and
retries are not part of the claim.

## 6. Failure paths, all accounted for

1. no collision within the cap - the trial fails and is charged in full;
2. negated collision - recovered by the sum relation (the v1 bug);
3. spurious x-collision - candidate rejected by verification, walk continues;
4. degenerate denominator (`B == +-B_p`) - that candidate is skipped, the other
   is tried, otherwise the walk continues;
5. verification failure - the trial fails, nothing unverified is emitted;
6. preprocessing degeneracy - handled in the increment-table construction and
   charged in the preprocessing line;
7. table pressure - none, the table is static and pre-allocated.

## 7. Files

`rho.py` (implementation and exact ledger), `experiment.py` (declared
experiment), `development-evidence.json` (output of the declared initial run),
`machine.md` (instruction ledger, memory model, break-even), `proof.md` (claim,
algorithm, limits, failure paths), `arithmetic.c` (standalone C reference for
the batched incomplete affine addition and the Montgomery batch inversion, with
self-tests), `target-profile.json` (copy of the track's target profile).
