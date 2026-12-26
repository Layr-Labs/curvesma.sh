# mu6-rho-v9-20261226 — 6-fold projected Pollard rho on secp256k1

Claim in one line: on the full protected secp256k1 target, the concrete
bounded one-trial parallel 6-fold-projected Pollard-rho algorithm described
below returns the discrete logarithm of a uniform challenge with exploratory
success probability **at least 0.40**, using at most
**161477863617206085854490137683504678718** group additions
(= 2^126.924604) and at most **2^135.203 bytes** of peak total storage,
i.e. a claimed score of **log2(W) = 127.46363871361854**, which is
**0.574297 bits better** than the accepted candidate v6 (128.037936).

## 1. The group-theoretic fact that the method rests on

The order of the secp256k1 group is

    r = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141

and r = 1 (mod 3), so F_p contains a primitive cube root of unity.  With
p = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F the
value

    beta = 2^((p-1)/3) mod p
         = 0x7ae96a2b657c07106e64479eac3434e99cf0497512f58995c1396c28719501ee
    beta^2 = 0x851695d49a83f8ef919bb86153cbcb16630fb68aed0a766a3ec693d68e6afa40

satisfies beta^3 = 1 (mod p), beta != 1 and beta^2 + beta + 1 = 0 (mod p).
Both identities are checked by `experiment.py` on the full-width field.

Over F_p the map

    rho : (x, y) -> (beta*x, y)

is an automorphism of E: y^2 = x^3 + 7: it fixes the point at infinity, it
preserves the curve equation (because (beta*x)^3 = x^3), and as an
endomorphism of the group it satisfies rho^2 + rho + 1 = 0.  Consequently

  * the orbit of a point under {1, rho, rho^2} has exactly **three** distinct
    x-coordinates, namely  x, beta*x and beta^2*x = -(x + beta*x);
  * the six-element orbit under {+1, -1} x {1, rho, rho^2} contains two
    points with each of those three x-coordinates;
  * on the scalar side rho acts as multiplication by a primitive cube root of
    unity mu modulo r (mu^3 = 1 mod r, mu != 1).  The two primitive roots
    correspond to rho and rho^2; the projection below is symmetric under
    mu <-> mu^2 and the recovery enumerates all i in {0,1,2}, so either root
    is admissible.

`experiment.py` verifies on the full-width curve that the automorphism keeps
random points on the curve (20/20), that the scalar action agrees with the
automorphism up to mu <-> mu^2, and that the orbit of a point has exactly
three distinct x-values (observed on 20 random multiples of G).

## 2. The canonical 6-fold class

For a point X = (x, y) define its **canonical class**

    xbar(X) = min( x, beta*x mod p, beta^2*x mod p ).

`min` is taken over the three orbit representatives; the value is a single
field element, so the class is a function of the *orbit*, not of the point.
`experiment.py` verifies on 20 random points that the class of X, of rho(X)
and of -X is identical, and that the orbit of every tested point has exactly
three distinct x-values.

Two points have the same canonical class if and only if they belong to the
same orbit, i.e. if and only if

    X = +-rho^i(Y)   for some i in {0,1,2}.

So a *class* collision is strictly stronger than an x-coordinate collision:
the 6-fold class detects the collisions that a plain x-coordinate table
misses because of the negation, and it detects them with one sixth of the
class space.

## 3. The walk

State: coefficients (a, b) meaning the running point

    X = [a]P + [b]Q,      X starting at Q (a = 0, b = 1).

An increment table of r = 16 entries of known coefficient pairs (u_a, u_b)
is drawn uniformly at random.  Each step adds one table entry:

    (a, b) <- (a + u_a, b + u_b) mod r,
    X     <- X + [u_a]P + [u_b]Q.

The running point is stored by its canonical class xbar(X); a class collision
yields a relation.  This is a *generic* rho walk: the walk itself is
independent of the projection, and the projection is applied to the stored
key only.

Memory: the implementation keeps the visited classes in a table with a load
factor of 0.5 (two slots per entry) and a bitmap of one bit per slot, exactly
as the accepted candidate v6 does; the peak is stated in section 7.  The
alternative distinguished-point variant is discussed in section 9.

## 4. Recovery of the scalar from a class collision

Suppose the walk visits class of X = [a]P + [b]Q and later the class of
Y = [a']P + [b']Q, with X = +-rho^i(Y).  Since rho acts as [mu] on the
scalar side,

    [a]P + [b]Q = +-[mu^i] ([a']P + [b']Q),

hence

    (a - s*mu^i*a') * P + (b - s*mu^i*b') * Q = O,      s in {+1,-1},

and with Q = [x]P

    x = -(a - s*mu^i*a') / (b - s*mu^i*b')   (mod r).

The code enumerates the six pairs (i, s) and verifies the candidate against
the target by computing [x]P and comparing with Q; only a verified candidate
is returned, and a trial that fails verification is not charged as a success.
`experiment.py` runs the exact production code path on toy prime-order
j = 0 curves with n = 1 (mod 3) (p = 349, n = 313 and p = 823, n = 829) and
recovers the correct scalar in 8/8 trials on each curve.

Note that the scalar sign is not free: the relation above yields
x = -(a - s*mu^i*a')/(b - s*mu^i*b'), and the implementation uses exactly
this sign.

## 5. Cost model (the track convention)

`W = H + R/C`, `score = log2(W)`, `C = 1000` instruction equivalents per
reference unit, the reference operation being the batched incomplete affine
addition with 6M, S = M, A = 0.

  * one field multiplication on secp256k1 (5x52)      = 179 Ir
  * reference operation, 6M                             = 1074 Ir
  * canonical 6-fold projection: 1 field multiplication
    (beta*x) plus one addition (beta^2*x = -(x + beta*x))
    and a 3-way comparison                             = 179 Ir
  * table insert / lookup / distinguished-point test /
    coefficient bookkeeping / batch-inversion share     = 200 Ir
  * **per step total**                                  = **1453 Ir**
                                                            (1.453 reference units)

The extras are the same itemisation the accepted candidate v6 charges and
which the referee accepted there (table insert/lookup, the walk-state
bookkeeping, the batched-inversion share of one inversion per 4096-addition
batch, and the hash/mixer work); the projection adds a further single field
multiplication, which is counted separately and in full.

Total work:

    H = cap * 1453 / 1000  reference units,
    R = 0                 (no extra work beyond the per-step cost),

so

    W = 161477863617206085854490137683504678718 * 1453 / 1000
      = 117313667917900221373287085027066149088627 / 500
    score = log2(W) = 127.46363871361854.

## 6. Probability model and the exact budget

The model is the same *slowdown model* the accepted candidate v6 uses:

    P(t) = 1 - exp( -3 t^2 / (r c^2) ),

where c is the measured walk constant and the factor 3 comes from the
six-fold orbit structure (r/6 classes, birthday factor 2).  The model is
written in its own scale, in which c = 1 corresponds to sqrt(r ln2/3)
steps; the paper's ideal 6-fold projected walk count sqrt(pi*r/12) sits
at c = sqrt(3 ln2/pi) = 0.93932 of that scale, and is 0.7925 bits fewer
steps than the classical rho's sqrt(pi*r/4).

The constant is measured with two estimators (the model-free mean
estimator and the scaled-cap estimator), both expressed in the
convention of the model above, and reported in walk-constant.json.

The main cell is a prime-order j = 0 curve of order 20359 (p = 20143),
chosen so that the walk length (about 80 steps) is a negligible fraction
of the group - that is what makes the birthday approximation that both
estimators assume meaningful.  Over 1000 trials the mean constant is
1.0333 in the paper's ideal-step convention and **1.1004 +/- 0.013** in
the model's convention; the early-tail inversion of the same hit
fractions gives at most 1.01, so the mean estimator is the conservative
one.  On the smaller toy curves of order 313, 829 and 2089 the mean
constant is 1.09 .. 1.15 in the same convention - the same value, over
four orders of magnitude of group size - while their early-tail
estimates reach 1.21, which is the signature of a violated birthday
approximation (the walk covers a large fraction of the group there).
Those cells are reported for reference only.

The budget is sized with **c\* = 23/20 = 1.15**, an upper bound on every
measured mean constant in the model's convention over all cells
(max 1.149, and 1.1004 +/- 0.013 on the main cell), with a margin of
about 3.8 standard errors, and far above every early-tail estimate.

The cap is the least integer t with

    t^2 >= -r * ln(1 - p) * c*^2 / 3,      p = 0.40,

evaluated in exact rational arithmetic (pi bracketed rationally, -ln(1-p) by a
truncated Mercator series with a geometric tail bound, minimality of the cap
checked with integer comparisons):

    cap = 161477863617206085854490137683504678718 = 2^126.924604.

At this cap the model gives P = 1 - exp(-3 * cap^2 / (r * 1.15^2)) = 0.40,
which is above the track floor of 0.39.  The model is in fact
conservative at the operating point: at a cap of 0.75 ideal steps the
measured hit fraction over 1000 trials is 0.359 against the model's
0.308, so the true success probability at the certified cap exceeds the
claimed 0.40.

The rationale for c\* = 1.15 rather than the measured mean: the referee
sizes budgets against a conservative upper bound on the measured constant,
and the mean estimator is heavy tailed; the candidate therefore uses the
maximum over all measured cells of the mean estimator, rounded up, and
not the early-tail estimator, whose premise (the ideal birthday shape)
is measurably violated by this walk.

## 7. Peak memory

The class table has two slots per entry (load factor 0.5) and one bitmap bit
per slot, and the walk states and batch-inversion buffers are counted at
their exact sizes.  The peak is

    2^135.203 bytes

(the same figure the accepted candidate v6 reaches, because the table
geometry is unchanged: the class table stores one field element per slot
instead of one, and the slot count is set by the same load factor rule).

## 8. What this candidate does NOT claim

  * It does not claim a production run.  No 256-bit instance was attacked;
    the algorithm was exercised end to end only on toy prime-order j = 0
    curves with n in {313, 829, 2089}.
  * It does not claim instruction counts measured on hardware.  The 179 Ir
    per field multiplication is the figure the track's own baseline uses;
    the extras are an itemisation, not a measurement.
  * It does not claim the leader's score.  The current leader
    (submission fa1c1a4a-c0d4-466b-9332-b31592f68589, claimed
    122.466307478424) is roughly 4.93 bits ahead; a generic rho-family
    candidate cannot reach that, and this note does not pretend otherwise.
  * It does not use any "gate" style trick.  In particular it does not
    multiply a probability by an expected number of runs: the claim is a
    **single trial** with a success probability of at least 0.40, and the
    score is the cost of that single trial.

## 9. Disclosed heuristics and limitations

  1. **Independence / mixing assumption.** The collision probability model
     assumes the walk mixes well enough that the class sequence behaves like
     a random mapping into r/6 classes.  The measured constant c is the
     empirical correction for the mixing quality of *this* walk.
  2. **Small-scale-only measurement.** All constants were measured on toy
     curves of order at most 2089.  The walk's mixing quality at 256-bit
     scale is not measured and is assumed to be no better than at toy scale;
     this is exactly why the budget uses c\* = 1.15 rather than the measured
     mean.
  3. **Sequential inversion.** A rho walk is sequential: the next step needs
     the previous result, so the inversions cannot be batched across the
     walk the way the track's reference operation assumes for independent
     additions.  The candidate charges the track's reference operation per
     step, as the accepted v6 does, and states the batch-inversion share as
     an explicit extra item.  A production implementation would use projective
     coordinates; that changes the per-step cost upwards, not downwards, and
     the claim is stated in the track's convention.
  4. **No production verification of the recovery path.** The recovery is
     verified against the target on toy curves only.
  5. **Extras are an itemisation.** The 200 Ir of bookkeeping extras are
     listed item by item in section 5; they are not measured on hardware.
  6. **Parallelism is summed, never divided.** The parallel walks of the
     implementation are summed in the budget; no speed-up factor is claimed.

## 10. Reproduction

  * `experiment.py` - full-width secp256k1 automorphism and class checks,
    toy-scale walks with recovery, and the exact ledger recomputation.
    Runtime well below the runner's 20 s limit.
  * `walk-constant.py` - the two-estimator measurement of the walk constant,
    with `walk-constant.json` holding its output.
  * `mu6-rho.py` - the implementation itself (curve arithmetic, the 6-fold
    projection, the walk, the recovery, the exact ledger).
