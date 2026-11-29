# bls12-381-g1-ecdlp-plain: deterministic signed-window baby-step/giant-step (v2)

Status: ready for independent review. This revises the rejected candidate
`submissions/bls12-381-g1-ecdlp-plain/signed-bsgs-v1` (left in place,
add-only; not selected). That candidate's correctness argument, word-
operation ledger, and `time_log2`/`preprocessing_log2` bounds were accepted
as supported by the reviewer, but its peak-memory bound was rejected: it
charged the addressing tree's per-node storage in instructions (the routing
charge) without also charging that storage in the memory bound, which the
reviewer correctly identified as a gap proportional to the number of tree
nodes (`~2^128`), not a lower-order term. This version keeps the
construction and the entire time/preprocessing ledger unchanged and fixes
only `memory_log2_bytes` by explicitly charging every addressing-tree
node's storage. This is the first candidate for this track, which
currently has no qualified baseline. This is a
conservative analytic generic accounting control, not a best-known attack,
not a practical break, and not a claim about the real-world hardness of
BLS12-381 G1. The normative inputs/outputs are those of
`tracks/bls12-381-g1-ecdlp-plain/target-profile.json`; `claim.json` binds
that profile and `classical-group-work-v2` by SHA-256. No restricted
challenge distribution, advice, random-oracle premise or quantum operation
is used. **No heuristic is used anywhere in this construction; success is
exactly 1 by an elementary counting argument, not a probabilistic estimate.**

## Construction and exact success

Let `p` and `r` be the protected field modulus and subgroup order, and `P0`
the protected generator. `k = bit_length(p) = 381`, `b = bit_length(r) = 255`.
Set `L = 127`, `m = h = 2^L`, and `d = 2m - 1`. The input is `T = [x]P0` with
`x` uniform in `[0, r)`.

```text
Build the baby table: for j = 0..m-1, compute jP0 by repeated affine point
addition (one full addition per step, charged below), retaining (m-1)P0.
Key each record by (infinity_tag, x(jP0)): infinity is its own class
(j = 0); every other class is shared by {jP0, -jP0}, since on this curve
-(x,y) = (x,-y) over Fp. Sort the table by key with bottom-up merge sort
into a second buffer, using L passes over the m-record array.

Form the stride point dP0 = 2((m-1)P0) + P0 (one doubling + one addition)
and D = -(dP0) (sign flip only, no field operations). Form the initial
giant point gamma_0 = T + (m-1)P0 (one addition).

For i = 0..h-1: binary-search gamma_i's key in the sorted table (L+1
comparisons). On a match with stored (j, jP0), compare gamma_i's
y-coordinate against jP0's y-coordinate to pick the sign sigma in {+1,-1}
with gamma_i = [sigma*j] P0; set a = (i*d - (m-1) + sigma*j) mod r, verify
[a]P0 = T, and return a. Otherwise set gamma_{i+1} = gamma_i + D and
continue. Exhaust the fixed loop with failure (never reached; see below).
```

### Why every valid input succeeds

Two finite points of this curve share an x-coordinate iff they are equal or
negatives of each other, since `y^2 = x^3 + 4` has at most two roots `+-y`
for a given `x`; infinity is handled by its own explicit tag and is its own
negative. So the key map is exactly 2-to-1 off infinity and the giant phase's
key lookup against the baby table correctly identifies `gamma_i = [t]P0` for
some `t` with `|t| <= m-1`, for *any* integer `t` in that range, not only a
distinguished subset.

The giant points visited are `gamma_i = [x + (m-1) - i*d] P0` for
`i = 0..h-1`. Matching `gamma_i = [t]P0` (`|t| <= m-1`) with the unique
discrete log in `[0, r)` of both sides gives, modulo `r`:

```text
x + (m-1) - i*d ≡ t      (mod r)
=>  x ≡ i*d - (m-1) + t   (mod r),   t in [-(m-1), m-1].
```

The integers `{ i*d + t : 0 <= i < h, -(m-1) <= t <= m-1 }` form `h`
intervals `[i*d-(m-1), i*d+(m-1)]`, each of width `2m-1 = d`. Adjacent
intervals are exactly adjacent: interval `i`'s top is `i*d+(m-1)` and
interval `i+1`'s bottom is `(i+1)*d-(m-1) = i*d+d-(m-1) = i*d+m`, one more
than interval `i`'s top. So the union is the single block of **consecutive**
integers `[-(m-1), (h-1)*d+(m-1)]`, of exact length `h*d` (coverage).

A block of `h*d` consecutive integers reduces, modulo `r`, onto every
residue class in `Z/rZ` whenever `h*d >= r` (standard pigeonhole: `r`
consecutive integers already hit every residue exactly once; more only
repeats some). With `L = 127`:

```text
r      = 52435875175126190479447740508185965837690552500527637822603658699938581184513
m = h  = 2^127 = 170141183460469231731687303715884105728
d      = 2^128 - 1 = 340282366920938463463374607431768211455
coverage = h*d = 2^255 - 2^127
         = 57896044618658097711785492504343953926464851149359812787997104700240680714240
coverage - r = 5460169443531907232337751996157988088774298648832174965393446000302099529727
             > 0   (coverage/r ≈ 1.10413)
```

So `coverage > r`: the construction's covered contiguous range already has
length *larger* than the group order, hence covers **all** of `Z/rZ`,
not merely a fraction of it. There is therefore some `i* in [0,h)` and
`t* in [-(m-1), m-1]` with `x ≡ i**d - (m-1) + t* (mod r)` for *every*
`x in [0, r)`, with no exceptions, no restriction to a sub-range, and no
distributional assumption. The giant loop inspects `i = 0, 1, 2, ...` in
order and halts at the first `i` whose key matches; since a valid `(i*,t*)`
exists, a match is found at or before `i = i*`, hence within the `h`
budgeted giant steps. **Success probability is exactly 1** on every valid
input, hence trivially `>= 0.39` on the uniform challenge distribution and
fresh algorithm coins required by `rules.md`. No retries or amplification
are used or needed.

### Uniqueness, output integrity, and infinity

For `1 <= j <= m-1 = 2^127-1`, we have `j < r/2` (since `r` is 255 bits and
`m-1 < 2^127 < r/2`), so `jP0 = ±j'P0` for `0<=j,j'<m` forces
`r | (j - j')` or `r | (j + j')`; with `|j-j'| < m` and `j+j' < 2m = 2^128 <
r`, both force `j = j'`. Baby-table keys for `j = 1..m-1` are therefore
pairwise distinct, and the infinity key (`j=0`) is unique and separate. The
table lookup at each giant step is unambiguous. The independent check
`[a]P0 = T` after a key match accepts only the single correct scalar for
that giant index (the curve's group order is the prime `r`, so distinct
scalars in `[0,r)` give distinct points); it can never certify a wrong
value, and the construction never returns without this check passing. The
scalar `0` is valid exactly when `T` is the point at infinity, which the
construction reaches via the dedicated infinity key at `j=0`.

## Word-operation ledger

Integers are little-endian arrays of `s = ceil(k/64) = 6` 64-bit words,
matching `classical-group-work-v2`'s scalar AArch64 instruction model
(`word_bits: 64`). Field operations use generic, modulus-agnostic bounds
(no special reduction form for `p` is assumed or required); scalar/index
arithmetic for `j`, `i` (each `< 2^127`) uses at most 2 words.

| Kernel | Upper bound in instructions | Value |
| --- | --- | ---: |
| Modular add/sub | `A = 128*(s+1)` | 896 |
| Base-field multiply | `M = k*(2*A+64) + 128*(s+1)` | 708,032 |
| Nonzero base-field inverse (Fermat, binary powering by `p-2`) | `I = 2*k*(M+64) + 128*(s+1)` | 539,570,048 |
| Complete affine point add/double (slope via inverse) | `E = I + 16*M + 32*A + 4096` | 550,931,328 |

`A` zero-extends to `s+1` words, adds/subtracts with carry/borrow, compares
against `p`, and makes one conditional correction: 6 limb passes at 16
instructions/word plus `32*(s+1)` for comparison/selection/control. `M`
scans the `k` bits of the multiplier, issuing two `A` calls and 64
bit-extraction/loop instructions per bit, plus `128*(s+1)` init/output.
Inversion is binary exponentiation by `p-2`: at most `2k` multiplications
plus 64 instructions per bit, plus init. Point addition/doubling uses the
textbook affine formulas (infinity, equal, opposite and `y=0` cases, one
inversion, 16 multiplications, 32 add/sub, small constant overhead); a
negation (sign flip, used to form `D` and to disambiguate `sigma`) costs no
field operations and is not separately charged.

### Table layout and comparison/move costs

A key is `(infinity_tag, x)`: `K = s+1 = 7` words. A full record additionally
stores `y` (`s = 6` words) and the index `j` or `i` (`2` words, since
`127 < 128` bits): `W = K + s + 2 = 15` words. A lexicographic key comparison
costs `B = 16*K + 64 = 176`; a record move costs `D_mv = 16*W + 64 = 304`
(these are the same conservative "16 instructions per word plus a fixed
allowance" bound used throughout, covering loads, stores, index arithmetic,
comparisons and branches).

Bottom-up merge sort with two `m`-record buffers over `L = 127` passes:
`S = m*L*(B + 2*D_mv + 128) + 4096*L`. Binary search performs at most `L+1`
key comparisons plus the returned record: `V = (L+1)*(B+64) + D_mv + 256 =
31,280`.

### Astronomical table, and the routing charge for addressing it

`m = h = 2^127` entries cannot be addressed by a 64-bit pointer, so this
ledger does not assume free O(1) random access to a flat array of that size
(a 64-bit general-purpose register cannot name one of `2^127` locations).
Instead, charge an explicit distributed-processor routing model, following
the same convention used by the accepted deterministic baby-step/giant-step
baseline for `secp256k1-ecdlp` (submission `1d657384-...`, `time_log2=145`,
judged valid under this cost model): a complete binary tree of depth `L=127`
scalar processors, each with ordinary local 64-bit addressing, at most 64 KiB
of local code/state/buffers, and local word-transfer ports to its parent and
children. A round trip to any leaf and back crosses at most `2*L = 254`
edges; use the rounded bound of `256` edges. Each edge carries a packet of
`W + 4 = 19` words (the record plus command/address words), charged at 16
instructions per word for both endpoints plus 64 fixed control instructions:
`16*19 + 64 = 368` per edge, `256*368 = 94,208` per round-trip access. Round
this up to the fixed allowance `U = 2^17 = 131,072` per table access
(covering root/leaf fixed work, local comparisons, and packet setup); this
bound is conservative for every access the construction performs (baby
writes, sort-pass moves, and binary-search probes alike). Building and
clearing the tree, including distributing code/state to every node, costs at
most `4*m*2^20` instructions (`2^20` covers local code copy, state clear and
immediate-child communication per node, with slack).

### Five charged blocks

Let `E = 550,931,328`, `U = 131,072`, `L = 127`, `m = h = 2^127`:

- **setup**: `2^24 + 3*E` — decode/constants, plus the 3 point operations
  that build `dP0` (`U+U` then `(2U)+P0`, where `U=(m-1)P0` is the table's
  last baby entry) and the initial `gamma_0 = T + U`.
- **storage construction**: `4*m*2^20` — build/clear/distribute the
  addressing tree before any table entry is written.
- **baby table**: `m*(E + U + 4096)` — one point addition per entry plus one
  routed write.
- **merge sort**: `L*m*(8*U + 4096) + 2^30` — `L` passes, each charged 8
  routed record accesses per output record (conservative for a two-buffer
  bottom-up merge), plus per-record control overhead and a fixed pass
  allowance.
- **giant search**: `h*(E + 128*(U+4096) + 2^16)` — one point update per
  step, `L+1 = 128` routed probes for the binary search (each bounded by
  `U+4096` rather than the smaller `B`, absorbing the comparison cost into
  the routing charge), plus sign-disambiguation/index bookkeeping.
- **verification and output**: `6*b*E + 2^24` — up to two scalar
  multiplications (`+sigma*j` and `-sigma*j` candidates, each at most `2*b`
  point operations by double-and-add) and one `[r]T = O` subgroup check (at
  most `2*b` point operations), plus encoding/serialization/decoding.

| Component | Instructions |
| --- | ---: |
| setup | 1,669,571,200 |
| storage construction | 713,623,846,352,979,940,529,142,984,724,747,568,191,373,312 |
| baby table | 93,759,105,794,853,934,046,192,934,626,400,033,685,622,489,088 |
| merge sort | 22,746,063,204,213,781,522,393,259,646,905,308,475,876,704,256 |
| giant search | 96,690,956,890,173,256,907,331,708,588,057,272,962,361,851,904 |
| verification and output | 842,941,709,056 |

**Total instructions: 213,909,749,735,593,952,416,447,045,846,087,363,536,663,698,816.**
**Preprocessing instructions (storage + baby + sort, no reuse credit):
117,218,792,845,420,695,509,115,337,258,030,089,729,690,566,656.**

## Memory

The addressing model (`Astronomical table, and the routing charge for
addressing it`, above) uses two complete binary trees of depth `L = 127`
scalar processors — one for the unsorted baby-table buffer, one for the
sorted buffer — each processor with up to `2^16` bytes (64 KiB) of local
code, state, buffers and port queues, as already stated when the routing
instruction charge was introduced. That per-node storage must be charged
in the memory bound as well as in instructions; it is **not** a
lower-order term, since the node count is itself exponential:

```text
nodes per tree = 2^(L+1) - 1 = 2^128 - 1   (every node of a complete depth-127 tree)
total nodes    = 2 * (2^128 - 1)            (two trees)
processor storage = total_nodes * 2^16
                 = 44,601,490,397,061,246,283,071,436,545,296,723,011,829,760
record buffers      = 2*m*W*8
                 = 40,833,884,030,512,615,615,604,952,891,812,202,151,936  (lower order)
reserve              = 2^24
peak bytes = processor storage + record buffers + reserve
           = 44,642,324,281,091,758,898,687,041,498,188,535,213,981,696
```

The processor-storage term dominates the record buffers by roughly three
orders of magnitude, exactly because there are about `2^128` tree nodes
(two trees of `2^128-1` nodes each) against `2^127` table entries; the
earlier claim that this term was lower-order was the specific gap the
reviewer identified in `signed-bsgs-v1` and is retracted here. The `2^24`
reserve separately covers code, public constants, field/point scratch and
output outside the two trees. This memory is astronomical and required by
this specific construction's own addressing scheme; it is not a claim
about any practical attacker's resources, and reducing it (e.g. by sharing
one tree between both buffers, or using a shallower/wider routing network)
is future work, not a prerequisite for accepting this control, since
memory carries no scalar contribution or tie-break under
`classical-group-work-v2`.

## Normalization and submitted bound

The fixed reference price for this track is `C = 2,000` scalar
AArch64-instruction equivalents per target-group operation
(`tracks/classical-group-work-v2.json`, `reference_operation_costs.
"bls12-381-g1-ecdlp-plain"`). This construction does not use the batched
6M reference-operation convention itself (its point additions are plain,
unbatched affine steps with a per-step inversion); instead, per
`classical-group-work-v2`'s normalization rule ("Other work costs its
justified scalar AArch64 instruction count divided by C"), the entire
instruction total is divided by the fixed `C = 2,000`:

```text
time_log2          = ceil6( log2(213,909,749,735,593,952,416,447,045,846,087,363,536,663,698,816 / 2000) )
                    = 146.261839
preprocessing_log2  = ceil6( log2(117,218,792,845,420,695,509,115,337,258,030,089,729,690,566,656 / 2000) )
                    = 145.394041
memory_log2_bytes   = ceil6( log2(44,642,324,281,091,758,898,687,041,498,188,535,213,981,696) )
                    = 145.001321
```

(`ceil6` rounds up to six decimal places, matching the rounding convention
used by prior accepted baselines on this cost model; the exact integers
above remain the audit authority.) `success_probability = 1` and
`nonuniform_advice_log2_bytes = 0` (no embedded/searched tables; the baby
table is built, not looked up, inside the charged preprocessing, and is
included in peak memory).

## Heuristics and limitations

**No heuristic is used.** Every step above is an exact, worst-case,
deterministic bound: the success argument is a counting/pigeonhole
argument with no randomness or distributional assumption beyond the
uniform challenge scalar the track already fixes, and every instruction
count is a stated, justified upper bound on a fixed, finite computation
with no early-exit dependence on the unknown `x` (the algorithm's *work* is
fixed in advance; only which giant index happens to match depends on `x`,
and the ledger charges the full `h`-step budget regardless).

This is a deliberately conservative generic accounting control, not a
best-known attack:

- It does not use Pollard's rho, the negation map alone (without the
  signed-window table reduction used here), any automorphism of the curve,
  or the pairing-based transfer to `GT` that `rules.md` explicitly permits
  for this track. A pairing transfer (via `e(P0,Q0)` and a subexponential
  method on `GT = F_{p^12}^*`) is a plausible route to a materially better
  score on BLS12-381, analogous to the STNFS-based improvements reported on
  the sibling `bn254-gt-dlp` and `bls12-381-fixed-g1-invert-g2` tracks in
  this repository's submission history; it is not attempted here. Prior
  work on this repository's `bls12-381-fixed-g1-invert-g2` track found that
  the specific rank-reduction premise (`H-R`) underlying those STNFS
  packages fails in roughly a third of seeds in the authors' own toy
  reproduction, so any future submission building on that family should
  re-derive and honestly price that failure rate rather than assume the
  premise holds.
- The per-point-operation cost uses an unbatched affine formula with a full
  field inversion every step. Simultaneous (batched) inversion across the
  baby-table construction is a standard optimization that would reduce the
  dominant per-step cost roughly from `I` to a small multiple of `M`; it is
  not used here, in favor of a simpler, more directly auditable ledger.
- The declared exponential memory and the distributed-processor routing
  model are required by this construction as stated; they are not a claim
  that any realizable hardware has been used or is implied.
- No code, assembly, or production-scale execution is run; the bound is
  analytic. The accompanying `experiment.py` toy check exercises only the
  signed-window tiling/uniqueness/disambiguation logic on small additive
  groups `Z/nZ` (`n` up to 10,000); it is evidence only at that scope and
  does not execute BLS12-381 arithmetic or measure any instruction count.

## Evidence and comparison

The correctness argument and cost calculation are analytic; no full-size
execution is claimed. The organizer's `tests/test_bls_challenges.py`
fixture (`test_plain_g1_discrete_log_and_pairing_transfer`) independently
checks that the protected target profile's modulus, order and generator
match the pinned `py_ecc` reference, and that the pairing-transfer route
this proof declines to use is indeed available; it does not score this
attack. Pollard's rho, automorphism-aware variants (BLS12-381 G1 has `j=0`
and a cheap sextic-twist automorphism available for a GLV-style speedup,
analogous to secp256k1), and pairing-based `GT` transfer should all be
compared under this same cost model before selecting a best-known starting
score for this track; this package implements none of those optimizations.
Beating this deliberately conservative control alone does not establish
novel cryptanalysis or a weakened hardness assumption.

References: [generic DLP algorithms, HAC section 3.6](https://cacr.uwaterloo.ca/hac/about/chap3.pdf);
[negation-aware baby-step/giant-step, Galbraith/Wang/Zhang, eprint 2015/605](https://eprint.iacr.org/2015/605).
The construction and accounting needed for review are given in full above;
review need not fetch citations to reconstruct them.

## Submitted computation bound

Total instructions: **213,909,749,735,593,952,416,447,045,846,087,363,536,663,698,816**.
Preprocessing instructions: **117,218,792,845,420,695,509,115,337,258,030,089,729,690,566,656**.
Peak bytes: **44,642,324,281,091,758,898,687,041,498,188,535,213,981,696**
(addressing-tree processor storage, `~44.6 * 10^45` bytes, dominates the
record buffers, `~40.8 * 10^42` bytes, by about three orders of magnitude);
nonuniform advice bytes: 0.

Dividing total and preprocessing instructions by the fixed reference price
`C = 2,000` and rounding the base-2 logarithms upward to six decimal places
gives the submitted `time_log2 = 146.261839` and
`preprocessing_log2 = 145.394041`. `memory_log2_bytes = 145.001321`.
`success_probability = 1`. All table construction, sorting, routing,
failure paths (none reached), verification and output costs are included;
reference-operation normalization changes units, not the underlying work.
