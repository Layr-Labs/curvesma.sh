# bls12-381-fixed-g1-invert-g2: gated early-stop GT birthday search with trace-invariant Frobenius folding (v3)

## Claim

For nonidentity `P` in G1 fixed by the challenge and uniform `z` in GT, the classical algorithm below succeeds with probability
at least `0.39019` over the uniform challenge and fresh algorithm coins,
with **expected** total work at most `2^125.00` target-group-operation
equivalents (`C = 20000` scalar AArch64 instruction equivalents),
including the 39.02% run gate, preprocessing, collision-table zeroing,
routing, failed/aborted runs, verification and output. Peak memory is
at most `2^136.01` bytes. Preprocessing inside an opened run is at most
`2^116.90` units and is included in the expected total. Nonuniform
advice is 0 bytes. Worst-case work in an opened run is at most
`2^129.55` units under the explicit probe/redraw caps below.
Heuristics and their limitations are disclosed below. This is an
analytic claim, not a practical execution, and it is not competitive
with the STNFS frontier on this track (see Limitations).

This is a v3 revision. A reviewer rejection on a sibling ECDLP package
identified a collision-clustering error in symmetric paired-leaf
designs; the success model below derives the clustering factor for
this GT design explicitly from its difference sets, and the experiment
simulates the block structure against the derived model.

## Reduction to a GT discrete logarithm

Compute `g = e(P, Q0)` for a fixed standard G2 generator `Q0`. Then
`z = g^y` for unique `y mod r`, and the output is `Q = [y]Q0`. One
pairing and one G2 scalar multiplication are charged in preprocessing.
The problem is exactly the GT discrete logarithm `z = g^y`.

GT is the prime-order subgroup of `F_{p^12}^*` of order `r`,
`log2(r) = 254.857089`. Frobenius `z -> z^p` acts on GT as exponentiation
by `p mod r`, of order 12 (`p^6 = -1 mod r`, `p^12 = 1 mod r`), giving
12-element orbits `{z^{p^k}}`. In the standard tower
`F_{p^12} = F_{p^6}[w]/(w^2 - v)`, `Tr(z) = 12 * coeff0(z)`, so the
constant coefficient `coeff0` is Frobenius-invariant and keys the
orbit, up to distinct orbits sharing a constant coefficient (handled
below). Orbit count `N = (r - 1)/12`, `sqrt(N) = 2^125.636063`. The
12-fold folding costs nothing per leaf; explicitly canonicalising over
12 Frobenius images would cost thousands of instructions per leaf and
is not used. Negation-only canonicalisation (conjugation is inversion
on cyclotomic elements) would score about 1.73 bits worse.

Tower basis and representation: `F_{p^2} = F_p[u]/(u^2 + 1)`, `F_{p^6} = F_{p^2}[v]/(v^3 - (1 + u))`, `F_{p^12} = F_{p^6}[w]/(w^2 - v)`, basis ordered `{u^i v^j w^k}`, and `coeff0` is the `i = j = k = 0` coefficient, the only basis component with nonzero trace. Base-field coefficients are held in Montgomery form inside the multiplication kernel; index and fingerprint bits are taken directly from the Montgomery-form limbs of `coeff0` with no conversion. Invariance is unaffected: Frobenius fixes the `F_p` value `coeff0`, hence also its Montgomery representation. The low-bit distribution heuristic below is therefore a heuristic about Montgomery-form limbs of the trace coefficient, stated as such.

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
   a full replica of the step set (`2^20` elements x 576 bytes
   = `2^29.17` bytes per node, inside the non-table half of its
   64-bit local space; inverses are obtained by conjugation, not
   stored). Step-set construction (below) is performed once and
   the representations are broadcast to all generator nodes:
   total broadcast volume `2^73 x 2^29.17 = 2^102.17` bytes,
   charged at 1 instruction-equivalent per 8 bytes
   (`2^99.17` instructions), covered by the preprocessing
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
   identifier field containing the block counter (108 bits at
   cap leaf count `2^128.221`), the within-block offset (22 bits for
   `2m + 1 = 2097153` leaves), and, in the 62 spare bits, an
   extended key: `coeff0` bits 195-256. Identifier plus extended key is
   130 + 62 = 192 bits, exactly the field width. The full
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
   load factor 0.032 at the typical stopping point and
   0.146 at cap). Table zeroing is charged at 2.125 instructions per 64-byte chunk: one `ST64B` store (1), one address-advance add (1; `ST64B` has no post-indexed update), and loop control amortised over a 16-chunk unrolled traversal (2/16 = 0.125), summed over nodes: `2.125 * 2^130 = 2^131.09` instructions, charged in preprocessing.

   Fingerprint matches are common and are filtered in-slot before any
   regeneration: index plus fingerprint is 195 key bits, so among
   expected opened-run leaves the expected number of leaf pairs
   sharing them is about `2^56.0` (about `2^60.4` at cap).
   Regenerating on every such match would be wasteful and capping
   regenerations at that level would destroy success, so the extended
   key in the identifier field is compared first: a fingerprint match with a differing extended key is not a collision candidate — linear probing simply continues past that slot and the new leaf is inserted normally at the first empty slot in its probe sequence, with no regeneration and no abort. Only pairs agreeing
   on all 257 stored key bits trigger regeneration, expected
   about 0.016 such events per opened run. Regeneration of an earlier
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
   the negligible-loss accounting below. False full-`coeff0` collisions are negligible here even at the larger cap: about `2^251.3` orbits map into `2^380.7` possible constant coefficients, and cap leaf pairs are about `2^255.4`, so the expected number of false full-coefficient pairs at cap is about `2^-125`. Fingerprint-level matches are far more numerous and are filtered by the extended key as described in step 5.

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
`0.3902 * 1.30904 sqrt(N) = 0.51079 sqrt(N) = 2^124.667`.

## Cost ledger

Per leaf:

| Item | Instructions |
|---|---:|
| `F_{p^12}` multiplication (1/leaf) | 22996 |
| Key extraction (incl. conditional subtraction of coeff0 limbs to canonical [0,p) before bit extraction), coefficient handling, loop control | 80 |
| Shard routing to home node | 24 |
| Table probe/insert at home node, expected | 12 |
| Preprocessing and midpoint search amortised | 48 |
| **Total per leaf** | **23160** |

Preprocessing and midpoint-search amortisation, itemised: table zeroing `2.125 * 2^130 = 2^131.09` instructions (store + address advance + amortised loop control per 64-byte chunk, itemised in step 5) over expected opened-run leaves `2^126.025` is 33.4 instructions per leaf. Midpoint exponentiation `R = g^{a0} z^{b0}` is search work, not preprocessing: by simultaneous square-and-multiply it costs about 446 `F_{p^12}` multiplications per block (255 squarings, about 191 multiplications on average), i.e. about 4.9 instructions per leaf over a `2^21`-leaf block. Step-set construction is `2^20` exponentiations of the same form, about `2^43.3` instructions absolute; PRF evaluation is a few hundred instructions per block plus `2^20` step derivations; the reduction pairing and output scalar multiplication are below `2^35` instructions generously bounded; gate and expected regeneration (step 5) are negligible. These sum to under 39 instructions per expected leaf; the 48-instruction line carries the remainder as margin. In absolute terms opened-run preprocessing proper (excluding midpoint exponentiation, classified as search work above) is at most `2^116.90` units: zeroing `2.125 * 2^130 / 20000 = 2^116.80` units dominates, and step-set construction, step-set broadcast to generator nodes, PRF evaluation, and the reduction pairing/output scalar multiplication are each negligible against it. It is included in the total.

The BLS12-381 dense `F_{p^12}` multiplication is priced at the track cost model's reference count: `tracks/docs/COST_MODEL.md` measures blst dense Fp12 multiplication at 22,996 instructions, rounded to `C = 20000`, in the same tower representation used here, with reduction and internal additions/memory included. That reference count is the pricing basis for the ledger. A tower cross-check from the 383-instruction base-field reference multiply (Karatsuba composition, reproduced by `tower_count.py`) gives about 24,702; at that price the per-leaf total is 24,866 and the recomputed score is 124.98, still below the claimed 125.00, so the claim covers both the reference count and the tower cross-check. Sensitivity: multiplication at 18,000 gives score about 124.54; at 26,000, about 125.06.

Expected total work:

```
E[work] = 2^124.667 leaves * 23160 instructions / 20000
        = 2^124.879 units
        <= 2^125.00 units   (claimed)
```

Worst-case opened-run work uses the explicit caps, not expectations:
cap leaves `2^128.221` at per-leaf cost with probing at its
4096-probe cap (4096 x 6 = 24,576 extra instructions), plus
the `2^20` regeneration cap (below `2^44` instructions) and
preprocessing, under `2^129.55` units. The claimed score is expected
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
   well distributed for indexing/sharding. For BLS12-381 false collisions are negligible under a random-mapping heuristic. The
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
6. **Relation to the leaderboard.** At submission time the accepted entry was 124 and the published awaiting-review best was 104.0095 via STNFS, about 21 bits below this claim. This submission does not beat the accepted score. Nothing here
   reproduces STNFS; this is a self-contained generic baseline whose
   nonstandard ingredients are free 12-fold folding via the trace
   invariant and the clustering analysis above.

## Verification

`experiment.py` (standard library only, deterministic, seconds) checks
on a toy `F_{p^12}` tower (`p = 211`, GT order 229) that `coeff0` is
Frobenius-invariant, conjugation is inversion, and a `coeff0`
collision recovers the secret; measures dangerous-set sizes per
Frobenius channel; simulates the abstract block structure against the
`11/12` model; and recomputes the score (`124.879 < 125.00`).
`tower_count.py` reproduces the multiplication budget derivation.
Neither validates production heuristics or assembly counts.
