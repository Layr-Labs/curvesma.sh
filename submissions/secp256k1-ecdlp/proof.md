# secp256k1-ecdlp: deterministic centered signed BSGS

## Claim and scope

This submission is a deterministic generic accounting control for the protected
`production-v2` secp256k1 target.  It receives only the public generator `P` and
one valid subgroup point `Q=[x]P`, and returns the unique integer `x` in
`[0,r)`.  It makes no random-oracle, random-mapping, automorphism, restricted-
distribution, advice, or quantum assumption.  Its success probability is one.

The construction is intentionally impractical: it reports the full cold-attack
work and peak storage for one target.  In particular, the table is built after
receiving `Q`; it is not reusable free preprocessing or nonuniform advice.

## Centered signed decomposition

Let `r` be the protected subgroup order and set

```
M = ceil(sqrt(r/2))
H = ceil(r/(2M)) + 2.
```

Store affine points `[j]P` for every integer `j` with `0 <= j <= M`.  The table
key is the canonical representative of the unordered pair `{R,-R}`: compare the
standard encodings of `R` and `-R` lexicographically and use the smaller one,
while retaining `j` and the sign needed to reconstruct the represented point.
Infinity has an explicit distinct key.  This is only a deterministic table
representation; it does not alter a walk or invoke a rho heuristic.

For every `x` in `[0,r)`, choose the nearest multiple `2Mi`, breaking the two
possible ties toward the smaller `i`.  Then for some `0 <= i < H` there is a
`j` in `[-M,M]` such that

```
x = 2Mi + j.
```

The attack starts `gamma=Q` and `D=-[2M]P`.  For `i=0,...,H-1`, it looks up the
canonical signed key of `gamma`.  A hit yields either `gamma=[j]P` or
`gamma=-[j]P`; the retained sign selects the corresponding signed residue and
forms `a=(2Mi+j) mod r`.  It independently checks `[a]P=Q` before returning
`a`.  On a miss it replaces `gamma` by `gamma+D`.  The decomposition proves a
hit occurs in the stated finite loop for every valid input.  The final equality
check prevents an encoding or signed-key ambiguity from producing output.

Negation costs one field subtraction and is charged below.  The method does not
identify `R` and `-R` as algorithm states: both sign cases are retained in the
recovery equation.  Thus it has none of the fruitless-cycle issue associated
with canonicalized Pollard-rho walks.

## Implementation and charged work

All scalar work is measured in the protected scalar AArch64 instruction-
equivalent model and divided by its fixed secp256k1 reference price `C=1000`.
No candidate-selected normalization is used.

The finite arithmetic implementation represents field elements as four 64-bit
little-endian words.  A modular add/subtract costs at most 256 instructions;
shift-and-add multiplication costs at most 147712; binary powering for a
nonzero inverse costs at most 75661568.  The complete exceptional-case affine
addition routine (infinity, opposite points, doubling, zero ordinate, and
ordinary addition) costs at most

```
Apoint = 78037248
```

instructions: one inversion, sixteen field multiplications, thirty-two modular
adds/subtracts, and 4096 instructions for selection, loads, stores and control.
This intentionally uses a self-contained unbatched bound, rather than assuming
that dependent successive additions can share a free batch inversion.

Building the `M+1` baby points, forming the `2M+1` signed entries, forming `D`,
and scanning the at-most-`H` giant points charge this bound for every required
point addition and charge all key formation and negations.  Two arrays of fixed 64-byte records are used for a bottom-up mergesort.  Each
record has eight 64-bit words: four words for the 256-bit canonical affine
x-coordinate, two words for the at-most-128-bit baby index, one word holding
the y-parity/sign and validity tags, and one reserved/padding word.  The
canonical key is the lexicographically smaller of the standard encodings of
R and -R; its x-coordinate together with the retained parity/tag information
therefore distinguishes the needed signed recovery case.  Infinity uses a
distinct tagged record.  Comparisons, movement of all eight words, indexing,
branches, and binary-search probes are charged as scalar instructions in the
ledger; the stated total bound conservatively includes this sorting and
transfer work in addition to the dominant unbatched point-arithmetic work.  The
ledger also charges validation of `Q`, scalar reconstruction, an independent
`[a]P=Q` check, serialization, and fixed setup.  It never charges a group
operation and its arithmetic implementation twice: all point work appears only
as scalar instructions in the ledger.

For the protected exact order, the integer evaluation of these loop bounds is:

```
M = 240615969168004511545033772477625056927
H = 240615969168004511545033772477625056929
raw scalar-instruction bound =
75108032234895686930234654684848004094073389312
preprocessing target-operation bound <=
75108032234895686930234654684848004094073390
total target-operation bound =
75108032234895686930234654684848004094073390
```

The total is the charged scalar work divided by `1000`, with the separately
charged fixed checks included and rounded upward to an integer target-operation
bound.  Preprocessing includes every baby-table operation and sort; it is
included in total and is conservatively bounded by the displayed total because
the unbatched point-arithmetic charge dominates both phases.  Exact integer
bounds, rather than floating point, are the accounting authority.  Taking the
base-two logarithm and rounding upward to six decimals gives total and the
conservative preprocessing bound `145.751876`.

## Storage and evidence

The two merge arrays contain every signed-table record.  Including the endpoint
record and one MiB of bounded code, constants, field temporaries, stack, input,
and output state gives a peak strictly below `2^135.500001` bytes.  No stored
answer or parameter-dependent table is supplied before the cold attack, so
nonuniform advice is zero bytes.

`experiment.py` is only a finite additive-group sanity check for ordinary BSGS;
it demonstrates exhaustive recovery at its declared toy order and is not offered
as production-scale cost evidence.  Separately, the centered signed decomposition
was exhaustively checked for cyclic orders 2 through 999 before this accounting
change.  The production correctness and finite bounds above are analytic.

This submission is not a practical secp256k1 break and does not claim to improve
on the promoted frontier.  Its purpose is to provide a fully specified,
probability-one generic control that avoids the prior unsupported
canonicalized-rho probability and batching assumptions.
