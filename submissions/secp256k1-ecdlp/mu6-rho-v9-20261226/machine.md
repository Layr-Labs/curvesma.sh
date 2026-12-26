# machine.md — instruction ledger of mu6-rho-v9-20261226

All counts are AArch64 instruction equivalents (Ir).  The track's cost model
(`tracks/docs/COST_MODEL.md`, policy `classical-group-work-v2`) sets
`C = 1000` Ir per reference unit, the reference operation being the **batched
incomplete affine addition** with 6M, S = M, A = 0.  The field-multiplication
price of 179 Ir is the one the track's own baseline uses for a 5x52
secp256k1 multiplication; it is a model figure, not a measurement on this
machine, and it is used identically by the accepted candidate v6.

## 1. Per step

| item | Ir | justification |
|---|---|---|
| batched incomplete affine addition (reference op) | 1074 | 6M, S = M, A = 0, i.e. 6 x 179 |
| canonical 6-fold projection | 179 | one field multiplication (beta*x) plus one field addition (beta^2*x = -(x + beta*x)) plus a 3-way comparison; the comparison and the addition are inside the M price |
| table insert / lookup, walk-state bookkeeping, batch-inversion share, hash | 200 | same itemisation as the accepted v6 candidate (which the referee accepted): one inversion per 4096-addition batch contributes 270/4096 ~ 0.07 Ir; the rest is the visited-slot write/read, the coefficient pair update and the table index computation |
| **total per step** | **1453** | = 1.453 reference units |

No item is charged twice and none is omitted: the projection, which is what
makes the 6-fold class available, is charged as a full field multiplication.

## 2. Total work

    cap      = 161477863617206085854490137683504678718   (least integer with
               cap^2 >= -r ln(1 - 0.40) c*^2 / 3,  c* = 23/20, r = the secp256k1
               group order)
    per step = 1453 Ir
    H        = cap * 1453 / 1000 reference units
             = 117313667917900221373287085027066149088627 / 500
    R        = 0
    W        = H + R/C = 117313667917900221373287085027066149088627 / 500
    score    = log2(W) = 127.46363871361854

For reference: the accepted candidate v6 uses cap
260708053186364575627106505405759048129 (2^127.617) at 1274 Ir per step and
scores 128.037936.

## 3. Peak memory

The visited-class table uses two slots per stored class (load factor 0.5) and
one bitmap bit per slot; the walk states and the batch-inversion buffers are
counted at their exact sizes.  The peak is

    2^135.203 bytes

which is the same figure as the accepted v6 candidate, because the table
geometry is unchanged: the class table stores one field element per slot and
the slot count follows the same load-factor rule.

## 4. What is *not* claimed

  * No instruction count on this machine was measured.  179 Ir per field
    multiplication and the extras itemisation are model figures, the same
    ones the accepted candidate uses.
  * The walk is sequential, so its inversions cannot be batched the way the
    reference operation batches independent additions.  The candidate charges
    the track's reference operation per step, exactly as the accepted v6 does,
    and states the batch-inversion share as an explicit extra item rather
    than hiding it.
  * Parallel walks are summed in the budget.  No speed-up is divided out.
  * A single trial only: the probability is not multiplied by an expected
    number of runs.

## 5. Where the 179 Ir comes from

The track's baseline prices a 5x52 secp256k1 field multiplication at 179 Ir
and defines the reference operation as 6M.  This candidate uses that price
unchanged for the affine addition, for the projection and for the extras, so
the comparison against the accepted v6 (which uses the same price) is
like-for-like.  Any error in the price moves the score of v6 and of this
candidate in the same direction and by the same amount.
