# bn254-pairing-inversion: gated early-stop GT birthday search with trace-invariant Frobenius folding (v2)

## Claim

For uniform `z` in BN254 GT, the classical algorithm below succeeds with probability
at least `0.39019` over the uniform challenge and fresh algorithm coins,
with **expected** total work at most `2^123.25` target-group-operation
equivalents (`C = 20000` scalar AArch64 instruction equivalents),
including the 39.02% run gate, preprocessing, collision-table zeroing,
routing, failed/aborted runs, verification and output. Peak memory is
at most `2^136.01` bytes. Preprocessing inside an opened run is at most
`2^115.80` units and is included in the expected total. Nonuniform
advice is 0 bytes. Worst-case work in an opened run is at most
`2^128.50` units under the explicit probe/redraw caps below.
Heuristics and their limitations are disclosed below. This is an
analytic claim, not a practical execution, and it is not competitive
with the STNFS frontier on this track (see Limitations).

This is a v2 revision. A reviewer rejection on a sibling ECDLP package
identified a collision-clustering error in symmetric paired-leaf
designs; the success model below derives the clustering factor for
this GT design explicitly from its difference sets, and the experiment
simulates the block structure against the derived model.

## Reduction to a GT discrete logarithm

Fix standard generators `P0`, `Q0`, `g = e(P0, Q0)`. Solve
`z = g^x`, output `P = [x]P0`, `Q = Q0`. Pairing/scalar multiplication
charged in preprocessing; epsilon over GT DLP below `10^-30` bits. No
cheaper route is claimed: choosing `P` with known scalar forces
exactly this discrete logarithm.

GT is the prime-order subgroup of `F_{p^12}^*` of order `r`,
`log2(r) = 253.596691`. Frobenius `z -> z^p` acts on GT as exponentiation
by `p mod r`, of order 12 (`p^6 = -1 mod r`, `p^12 = 1 mod r`), giving
12-element orbits `{z^{p^k}}`. In the standard tower
`F_{p^12} = F_{p^6}[w]/(w^2 - v)`, `Tr(z) = 12 * coeff0(z)`, so the
constant coefficient `coeff0` is Frobenius-invariant and keys the
orbit, up to distinct orbits sharing a constant coefficient (handled
below). Orbit count `N = (r - 1)/12`, `sqrt(N) = 2^125.005864`. The
12-fold folding costs nothing per leaf; explicitly canonicalising over
12 Frobenius images would cost thousands of instructions per leaf and
is not used. Negation-only canonicalisation (conjugation is inversion
on cyclotomic elements) would score about 1.73 bits worse.

Tower basis and representation: `F_{p^2} = F_p[u]/(u^2 + 1)`, `F_{p^6} = F_{p^2}[v]/(v^3 - (9 + u))`, `F_{p^12} = F_{p^6}[w]/(w^2 - v)`, basis ordered `{u^i v^j w^k}`, and `coeff0` is the `i = j = k = 0` coefficient, the only basis component with nonzero trace. Base-field coefficients are held in Montgomery form inside the multiplication kernel; index and fingerprint bits are taken directly from the Montgomery-form limbs of `coeff0` with no conversion. Invariance is unaffected: Frobenius fixes the `F_p` value `coeff0`, hence also its Montgomery representation. The low-bit distribution heuristic below is therefore a heuristic about Montgomery-form limbs of the trace coefficient, stated as such.

## Algorithm

1. **Gate.** Fresh 128-bit random value; open with probability
   `p_gate = 0.3902` exactly, else abort before preprocessing.
2. **Run seed and deterministic coefficients.** On opening, draw a
   256-bit run seed. Step coefficients `(a_j, b_j)`, `j = 1..m`,
   `m = 2^20`, and midpoint coefficients `(a0, b0)` for block counter
   `c = 0, 1, 2, ...` are derived as
   `SHAKE256(seed || domain || counter)` reduced mod `r`, with distinct
   domain separators for steps and midpoints. PRF cost is a few
   hundred instructions per block, charged in preprocessing. This
   makes every leaf regenerable from its identifier (step 5) with no
   stored coefficient table.
3. **Fixed random step set.** `T_j = g^{a_j} z^{b_j}` with inverses
   by conjugation, stored as representations. Fixed across blocks, not
   an arithmetic progression in exponent space.
   Generator nodes: `2^73` generator nodes, co-located with the
   `2^73` home nodes of step 5; blocks are assigned to generator
   nodes round-robin by block counter. Each generator node holds
   a full replica of the step set (`2^20` elements x 384 bytes
   = `2^28.58` bytes per node, inside the non-table half of its
   64-bit local space; inverses are obtained by conjugation, not
   stored). Step-set construction (below) is performed once and
   the representations are broadcast to all generator nodes:
   total broadcast volume `2^73 x 2^28.58 = 2^101.58` bytes,
   charged at 1 instruction-equivalent per 8 bytes
   (`2^98.58` instructions), covered by the preprocessing
   margin in the ledger. Replica storage summed over nodes is
   negligible against the `2^136`-byte table in peak memory.
4. **Blocks.** Block `c` computes midpoint `R = g^{a0} z^{b0}` and
   leaves `R` and `R * T_j^{+/-1}`, `2m + 1` leaves with relation
   coefficients `(a0 +/- a_j, b0 +/- b_j)`. Each leaf is one
   `F_{p^12}` multiplication. Identity midpoint or zero denominator
   analogues (identity leaf) trigger a redraw with the next counter
   value, capped at 8 redraws per block; exceeding the cap aborts the
   opened run. Each redraw event has negligible probability, so the
   success loss from the cap is below `10^-30`.
5. **Sharded collision table.** `2^131` slots of 32 bytes
   (`2^136` bytes), sharded over `2^73` home nodes with `2^58` slots
   per node. Slot index is the low 131 bits of `coeff0`: the top 73
   index bits select the home node, the low 58 bits select the slot
   within the node. Each node's table is `2^58 x 32 = 2^63` bytes,
   half its 64-bit local byte address space, leaving the other half
   for code, descriptor queues, step-set replicas and buffers; no node
   forms an address beyond 64 bits. A slot stores an 8-byte
   fingerprint, exactly `coeff0` bits 131-194, and a 24-byte leaf
   identifier field containing the block counter (107 bits at
   cap leaf count `2^127.591`), the within-block offset (22 bits for
   `2m + 1 = 2097153` leaves), and, in the 63 spare bits, an
   extended key: `coeff0` bits 195-253 (59 bits; remaining 4 bits reserved zero). Identifier plus extended key is
   129 + 63 = 192 bits, exactly the field width. The full
   element is never stored. Routing per leaf is charged at 24
   instructions: shard/offset extraction (6), descriptor packing (6),
   enqueue to home node (8), home-node queue handling and base-address
   formation (4). This is an analytic instruction-equivalent charge
   summed over generator and home nodes; it assumes descriptors are
   batched into per-node queues so queue handling amortises as
   itemised, and it does not model fabric bandwidth, queue contention
   beyond that allowance, or node failures (see Limitations). Even
   pricing routing at 100 instructions/leaf would move the score by
   under 0.01 bits, because the `F_{p^12}` multiplication dominates.
   Two slots move in one 64-byte scalar load/store (`LD64B`/`ST64B`,
   FEAT_LS64) at the home node. Linear probing within the node,
   capped at 4096 probes per leaf; exceeding the cap aborts the opened
   run (success loss negligible under the random-index heuristic at
   load factor 0.021 at the typical stopping point and
   0.094 at cap). Table zeroing is `2^130` instructions (one
   64-byte store per two slots, summed over nodes), charged in
   preprocessing.

   Fingerprint matches are common and are filtered in-slot before any
   regeneration: index plus fingerprint is 195 key bits, so among
   expected opened-run leaves the expected number of leaf pairs
   sharing them is about `2^54.8` (about `2^59.2` at cap).
   Regenerating on every such match would be wasteful and capping
   regenerations at that level would destroy success, so the extended
   key in the identifier field is compared first: a fingerprint match with a differing extended key is not a collision candidate — linear probing simply continues past that slot and the new leaf is inserted normally at the first empty slot in its probe sequence, with no regeneration and no abort. Only pairs agreeing
   on all 254 stored key bits trigger regeneration, expected
   about 0.06 such events per opened run. Regeneration of an earlier
   leaf costs PRF midpoint coefficients, a midpoint exponentiation
   (about 446 `F_{p^12}` multiplications, see ledger), one leaf
   multiplication, and the 12-image orbit test; expected total
   regeneration cost is negligible per leaf and is covered by the
   preprocessing margin. Regenerations are capped at `2^20` per
   opened run, exceeding which aborts the run; at the expected rate
   above the Poisson tail beyond `2^20` is negligible, so the success
   loss from this cap is negligible, and worst-case regeneration work
   is bounded by `2^20` regenerations (below `2^44` instructions,
   negligible against cap work).
6. **Early stopping and cap.** Stop at the first verified orbit
   collision: leaf `i` equal to leaf `j` raised to `p^k` gives
   `a_i + b_i x = p^k (a_j + b_j x) mod r`; try all 12 `k`, verify
   candidates. If the linear equation is degenerate
   (`b_i - p^k b_j = 0 mod r` for the matching `k`), the collision
   yields no candidate: the new leaf is inserted and the search
   continues (insert-and-continue, no abort). Degeneracy requires an
   exact relation among PRF coefficients, probability about `1/r`
   per collision, so the success loss is about `1/r`, included in
   the negligible-loss accounting below. False full-`coeff0` collisions are not negligible by counting alone: about `2^250.0` orbits map into `2^253.6` possible constant coefficients; at cap `2^127.59` leaves, leaf pairs are about `2^254.2`, so O(1) false collisions per run are expected under a random-mapping heuristic. Each is detected by regeneration and orbit test (the extended key already covers all 254 coefficient bits), then inserted and continued; cost negligible, success loss absorbed in the gate margin. Fingerprint-level matches without the extended key would number about `2^54.8` and are filtered in-slot as described in step 5.

## Success probability: clustering derivation

Work in exponent space `Z_r`. A block is `R + S` with symmetric step
set `S = {0, +/-t_j}`, `K = 2m + 1` leaves, `t_j = a_j + b_j x` fixed
unknowns. A new block with midpoint `R` collides in orbit space with a
prior block `R_j` iff `R + s = p^k (R_j + s')` for some `s, s' in S`,
`k in 0..11`, i.e. iff `R` lies in the dangerous set
`p^k(R_j + S) - S`, of size `|p^k S - S|`.

- `k = 0`: `|S - S| <= (K^2 + 1)/2`. Representations `s - s'` duplicate
  under `(s, s') -> (-s', -s)` by symmetry of `S`. This is the
  clustering factor that halved the exponent in the sibling ECDLP
  design, where negation classes make `k = 0` the only channel.
- `k = 6`: `p^6 = -1`, so `|-S - S| = |S + S| <= (K^2 + 1)/2` by the
  same duplication `(s, s') -> (-s', -s)`.
- `k not in {0, 6}`: `|p^k S - S| = K^2 (1 - o(1))`. No duplication
  identity exists: `(s, s') -> (-s, -s')` maps the value to its
  negative, a different element; collisions among the `K^2` values
  require algebraic relations among the random `t_j` and are
  negligible at `K^2 = 2^42 << r`.

Total dangerous values per prior block: `(10 + 1/2 + 1/2) K^2 = 11 K^2`,
against `12 K^2` for independent leaves. Overlaps between channels and
within-block orbit collisions are lower order at `K^2 << r`. Hence,
with `L` leaves generated, the no-collision probability is

```
exp(-11 L^2 / (24 N))   (heuristic, N = (r-1)/12 orbits)
```

i.e. the naive orbit-birthday exponent `L^2/(2N)` scaled by `11/12`,
not by `1/2`: Frobenius folding supplies ten unclustered channels and
two clustered ones. The experiment measures `|p^k S - S|/K^2` per
channel (about 0.5 for `k = 0, 6`, about 1.0 otherwise) and simulates
the block structure at `L = 1.5 sqrt(N)`, matching
`1 - exp(-11 L^2/(24 N))` and excluding the halved-exponent model.

At cap `L = 6 sqrt(N)`: opened-run success
`s_cap = 1 - exp(-16.5) = 0.99999993`. Cold success
`0.3902 * s_cap = 0.390200`, above the required `0.39` with margin
after the negligible losses above. Expected opened-run leaves
`E[min(T, 6 sqrt(N))] = sqrt(6 pi N / 11) = 1.30904 sqrt(N)` (erf
correction below `10^-7`); expected leaves cold
`0.3902 * 1.30904 sqrt(N) = 0.51079 sqrt(N) = 2^124.037`.

## Cost ledger

Per leaf:

| Item | Instructions |
|---|---:|
| `F_{p^12}` multiplication (1/leaf) | 11080 |
| Key extraction, coefficient handling, loop control | 80 |
| Shard routing to home node | 24 |
| Table probe/insert at home node, expected | 12 |
| Preprocessing and midpoint search amortised | 40 |
| **Total per leaf** | **11236** |

Preprocessing and midpoint-search amortisation, itemised: table zeroing `2^130` instructions over expected opened-run leaves `2^125.394` is 24.3 instructions per leaf. Midpoint exponentiation `R = g^{a0} z^{b0}` is search work, not preprocessing: by simultaneous square-and-multiply it costs about 446 `F_{p^12}` multiplications per block (254 squarings, about 192 multiplications on average), i.e. about 2.4 instructions per leaf over a `2^21`-leaf block. Step-set construction is `2^20` exponentiations of the same form, about `2^42.3` instructions absolute; PRF evaluation is a few hundred instructions per block plus `2^20` step derivations; any reduction pairing and output scalar multiplication are below `2^35` instructions generously bounded; gate and expected regeneration (step 5) are negligible. These sum to under 27 instructions per expected leaf; the 40-instruction line carries the remainder as margin. In absolute terms opened-run preprocessing proper (excluding midpoint exponentiation, classified as search work above) is at most `2^115.80` units: zeroing `2^130 / 20000 = 2^115.71` units dominates, and step-set construction, step-set broadcast to generator nodes, PRF evaluation, and the reduction pairing/output scalar multiplication are each negligible against it. It is included in the total.

The BN254 `F_{p^12}` budget of 11,080 is a tower estimate reproduced by `tower_count.py` with the base-field multiply priced at 150 instructions: `F_{p^2} = 3*150 + 60 = 510`, `F_{p^6} = 6*510 + 500 = 3560`, `F_{p^12} = 3*3560 + 400 = 11080`, where the additive constants cover Karatsuba additions, nonresidue multiplications and reductions, scaled by limb count (4 vs 6) from the BLS tower cross-check constants (90/600/600). Pricing the base field at 150 rather than the 110 originally budgeted is deliberate margin: BN254's prime is not especially sparse and no reference count exists for this track, so the ledger now covers a base-field multiply well above comparable supplied budgets (111 for sparse-CIOS P-256, 103 for special-reduction secp256k1). The claimed 123.25 covers `F_{p^12}` multiplication up to about 11,436 instructions (base-field up to about 155 on the same tower formula) before the bound is exceeded. Sensitivity: base-field 110 (`F_{p^12}` 8,920) gives score about 122.90; base-field 150 (ledgered) gives 123.21; base-field 180 (`F_{p^12}` 12,700) gives about 123.40; `F_{p^12}` at 6,500 gives about 122.45 and at 12,000 about 123.32. This budget remains a judgment call, disclosed as such.

Expected total work:

```
E[work] = 2^124.037 leaves * 11236 instructions / 20000
        = 2^123.205 units
        <= 2^123.25 units   (claimed)
```

Worst-case opened-run work uses the explicit caps, not expectations:
cap leaves `2^127.591` at per-leaf cost with probing at its
4096-probe cap (4096 x 6 = 24,576 extra instructions), plus
the `2^20` regeneration cap (below `2^44` instructions) and
preprocessing, under `2^128.50` units. The claimed score is expected
work with the gate and early stopping, matching the accounting
convention of gated frontier submissions; the worst-case figure is
stated for readers who require it.

## Memory and advice

Peak memory is the `2^136`-byte sharded table (`2^73` home nodes x
`2^63` table bytes, half of each node's 64-bit local space) plus step-set storage and negligible buffers: at most
`2^136.01` bytes. Memory capacity is reported, not scored, per track
rules; accesses, routing and zeroing are charged as instructions.
Nonuniform advice is 0 bytes: coefficients are PRF-derived inside the
run from the run seed.

## Heuristics and limitations

1. **Birthday model with derived clustering factor** `11/12`, as
   derived above and simulated in the experiment. Still a heuristic:
   dangerous-set overlaps and step-set algebraic relations are argued
   negligible at `K^2 << r`, not proved.
2. **Trace-key collisions.** `coeff0` as sole key assumes distinct
   orbits rarely share a constant coefficient and its low bits are
   well distributed for indexing/sharding. For BN254, O(1) false collisions per run are expected and handled explicitly; an algebraic fiber or low-bit anomaly in coeff0 is the main judgment call. The
   negation-only fallback avoids this assumption at about 1.73 bits
   worse score.
3. **Expected-work scoring**, worst case stated above with explicit
   probe/redraw caps.
4. **`F_{p^12}` multiplication budget** as derived in
   `tower_count.py`, with sensitivity above. Kernel engineering cannot
   move this score by more than about 0.4 bits; leaf count dominates.
5. **Machine model.** Scalar AArch64, FEAT_LS64 slot moves, sharded
   home-node table with 64-bit local addressing and charged routing.
   No SIMD, no custom hardware, no uncharged advice. Coordination is modelled only as the charged per-leaf
   routing above, summed over generator and home nodes with
   batched per-node descriptor queues; fabric bandwidth, queue
   contention beyond the itemised allowance, load imbalance from
   nonuniform `coeff0` low bits, and node failures are not
   modelled, and would be the first place a reviewer should push
   if the analytic machine model is challenged. Routing priced
   even at 100 instructions/leaf moves the score under 0.01 bits.
6. **Relation to the leaderboard.** At submission time there was no accepted entry and the published awaiting-review best was 74.754317 via STNFS, about 48 bits below this claim. Nothing here
   reproduces STNFS; this is a self-contained generic baseline whose
   nonstandard ingredients are free 12-fold folding via the trace
   invariant and the clustering analysis above.

## Verification

`experiment.py` (standard library only, deterministic, seconds) checks
on a toy `F_{p^12}` tower (`p = 211`, GT order 229) that `coeff0` is
Frobenius-invariant, conjugation is inversion, and a `coeff0`
collision recovers the secret; measures dangerous-set sizes per
Frobenius channel; simulates the abstract block structure against the
`11/12` model; and recomputes the score (`123.205 < 123.25`).
`tower_count.py` reproduces the multiplication budget derivation.
Neither validates production heuristics or assembly counts.
