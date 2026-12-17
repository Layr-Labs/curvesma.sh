# secp256k1-ecdlp: six-automorphism Pollard rho

Status: analytic exploratory candidate; no production-size execution, qualification, or emitted score is claimed.

## Algorithm

Let `r` be the prime subgroup order and let `P` be the standard generator.  The
curve endomorphism

```text
phi((u,v)) = (beta*u mod p, v)
```

has order three on `<P>`, where `beta` is the nontrivial cube root of one in
Fp and `phi(P)=[lambda]P`, with `lambda^2+lambda+1 = 0 mod r`.  Together with
negation it gives the public, free-to-specify action

```text
A = {1, lambda, lambda^2, -1, -lambda, -lambda^2}
```

of six distinct scalar multipliers.  `beta` and `lambda` are calculated once
from the public curve and subgroup constants and verified by checking the two
equalities above and `phi(P)=[lambda]P`; that negligible fixed work is charged
below.

For an input `Q=[x]P`, choose independent uniform `a0,b0` in `[0,r)`, set
`R0=[a0]P+[b0]Q`, and retain its coefficient pair.  At each step choose one of
16 public pairs `(ui,vi)` by hashing the canonical encoding of the current
representative, and update

```text
(a,b,R) <- (a+ui, b+vi, R+[ui]P+[vi]Q).
```

The 16 pairs are independently generated uniform public constants; their
construction, storage, and all initial scalar multiplications are charged.
After each update, enumerate the six points `[c]R` for `c` in `A`, choose the
lexicographically least canonical point encoding, and multiply `(a,b)` by the
same `c`.  Thus the retained state is a canonical representative of an
`A`-orbit.  Negation is a field subtraction; the two nontrivial endomorphism
images use one field multiplication by the public `beta`, and their negatives
reuse those results.  A distinguished-point table stores `(canonical point,a,b)`
for states whose first 25 encoding bits are zero.  It is sorted/merged in bounded
batches and duplicate points are compared exactly.  This is ordinary charged
storage, never advice.

If two retained coefficient pairs `(a1,b1)` and `(a2,b2)` have the same point,
then

```text
(a1-a2) + (b1-b2)x = 0 mod r.
```

When `b1 != b2`, recover `x=-(a1-a2)/(b1-b2) mod r` and verify `[x]P=Q`.
If `b1=b2`, discard that collision and restart with fresh coins.  Canonicalizing
before storing is important: an apparent collision in two unnormalised orbit
images is first converted to the equal-representative equation above.

Malformed encodings are rejected.  Infinity is encoded canonically and gives
`x=0` after the final equality check.  The output is the required 32-byte scalar.

## Correctness and success model

Every accepted output is independently checked, so it satisfies the contract.
For a uniform secret and fresh walk constants/seeds, model the 16-way
hash-partition walk on `A`-orbits as a random mapping on `N=(r-1)/6+1` states.
This is the standard Pollard-rho random-mapping heuristic; it is the only
heuristic premise of this candidate.  The six action elements are distinct
because `r` is prime, `r > 3`, and lambda has order three.

With `t=2^126.701` successive states, the birthday approximation gives

```text
Pr[an orbit collision] >= 1-exp(-t*(t-1)/(2*N)) > 0.3907.
```

The exceptional `b1=b2` equation occurs with probability at most `1/r` under
the same random-coefficient model.  Conservatively allowing implementation
nonidealities and the bounded distinguished-point merge/restart policy, this
submission claims success probability 0.39.  A failed bounded run restarts
from independently sampled coins; all such work is included in the fixed bound
below.

This probability statement is heuristic, not a proof that a concrete finite
partition behaves as a random mapping at 256 bits.  It is nevertheless directly
falsifiable by smaller-order implementations; `experiment.py` remains only a
toy BSGS sanity check and is not evidence for the production heuristic.

## Accounting

The fixed organizer normalization is one batched incomplete affine secp256k1
addition per target-group-operation, priced at 1,000 scalar AArch64 instruction
equivalents.  Charge one such operation for each rho update.  The update uses a
fixed-base/public-pair table; batch inversion is used when forming affine
representatives, so no uncharged inversion is assumed.

For conservatism, charge a second full reference-operation equivalent for all
non-addition work per state: partition hashing, six-image canonicalization,
coefficient arithmetic, distinguished-point tests, table record movement,
merging, collision algebra, random coins, initial constants, restarts, output,
and final scalar multiplication verification.  This is deliberately much larger
than the stated coordinate work: two beta multiplications cost only
`2*179/1000 < 0.358` reference units under the published measurement, while
negation, comparisons, hashing, and record traffic are separately included in
the remaining allowance.

At most `2^126.701` states are processed.  Charge a total cap of

```text
T <= 2^127.72 target-group-operation equivalents.
```

This is more than two reference-operation equivalents per processed state; the
0.019-bit margin covers initial precomputation, the 16-pair table, and all
verifier/output work in addition to the charged update and per-state
non-addition allowance.  These costs are not amortized over targets.  The
reported score is therefore exactly `127.72`.  The bound is an analytic upper
bound, not an instruction measurement.

The distinguished-point rate retains at most `2^102` records in an ordinary
run; reserve 128 bytes per record including point, coefficients, sort workspace,
metadata, and allocator slack, plus `2^30` bytes for code and scratch.  Hence
peak memory is less than `2^109` bytes.  No nonuniform advice is used.

## Limitations

This is a classical generic attack, not a practical recovery method or a
security break.  Its claimed success relies on the conventional random-mapping
heuristic for Pollard rho and on treating the public partition constants as
independent-looking.  The analytic accounting does not establish a full-size
execution, machine-code instruction count, or independent review acceptance.

References: Pollard rho discrete logarithms and the efficiently computable
secp256k1 GLV endomorphism; the entire construction needed for this claim is
specified above.