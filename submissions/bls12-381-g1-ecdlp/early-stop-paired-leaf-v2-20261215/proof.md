# bls12-381-g1-ecdlp: gated early-stop paired-leaf birthday search (v2)

## Claim

For uniform x in [0,r), input Q=[x]P for the fixed standard BLS12-381 G1
generator P, with powers A_i=[x^i]P at n=2^20 unused,
the algorithm below recovers x with probability at least 0.39015 over
the uniform challenge and fresh coins, with **expected** total work at
most 2^124.96 target-group-operation equivalents
(C=2000 scalar AArch64 instruction equivalents), including gate,
preprocessing, table zeroing, aborted runs, verification and output.
Peak memory at most 2^136.01 bytes. Opened-run preprocessing at most
2^119.10 units, included in the total. Nonuniform advice
0 bytes. Worst-case opened-run work at most 2^132.20 units (see
Worst case). Analytic claim, not practical execution.
Auxiliary powers are ignored; see Setting.

## Setting

BLS12-381 G1 is the prime-order subgroup of y^2 = x^3 + 4 over
F_p (381-bit p), order r with log2(r)=254.857089, powers of tau
scored at n=2^20. This algorithm ignores the auxiliary powers
entirely (permitted subset: none; no power accesses charged because
none made) and solves plain G1 ECDLP. Endomorphism (x,y)->(beta x,y)
gives 6-fold classes, N=(r-1)/6, log2(sqrt(N)) = 126.136063, key
min{xR,beta xR,beta^2 xR} in Montgomery form. Collision gives
R_i = +/- phi^k(R_j); all six equations tried.
Identity target returns x=0; Q checked on-curve/in subgroup.

## Algorithm

1. **Gate.** Fresh 128-bit random value; open with probability
   p_gate=0.3902 exactly, else abort before preprocessing.
2. **Run seed and step set.** Draw a 128-bit run seed. Step
   coefficients (a_j,b_j), j=1..m, m=2^20, are derived from the seed
   by a specified PRF (AES-CTR/ChaCha-style counter mode, charged in
   construction); step points T_j=[a_j]P+[b_j]Q stored with
   coefficients. Fixed random step set, not an arithmetic progression.
3. **Blocks.** Block index i=0,1,...; midpoint coefficients
   (a0,b0)=PRF(seed, i) reduced mod r (PRF output 512 bits, charged
   in midpoint generation, negligible per leaf); R=[a0]P+[b0]Q.
   Leaves R and R+/-T_j, K=2m+1 leaves/block, known coefficients.
   Midpoint redraws (zero denominator, identity) use PRF(seed,i,retry)
   with retry capped at 8; exceeding the cap aborts the run with
   failure probability below 2^-40 (each redraw event has probability
   O(m/r) per block), charged to the success budget below.
4. **Paired x-only generation.** Shared denominator d_j=x_R-x_Tj,
   lambda_pm=(y_R -/+ y_Tj)/d_j, x=lambda_pm^2-x_R-x_Tj. Batch
   inversion across the block: 3m-3 multiplications + 1 Fermat
   inversion per block.
5. **Canonical key** as in Setting; false fingerprint matches are
   resolved by regenerating the earlier leaf (step 7) and comparing
   full keys.
6. **Sharded collision table.** 2^131 slots x 32 bytes = 2^136 bytes,
   sharded over 2^73 home nodes: shard = top 73 bits of the 131-bit
   table index, local slot index = low 58 bits; each node holds
   2^58 slots = 2^63 bytes, half of its 64-bit local address space
   (58-bit slot index + 5-bit byte offset = 63-bit byte address),
   leaving the upper half of each node's address space free. No node
   addresses beyond 64 bits. Slot layout: 12-byte fingerprint (next 96 key bits) +
   20-byte leaf ID. Routing charged 24 instructions/leaf:
   shard-bit extraction 4, local-index extraction 4, route header
   formation 4, local address composition 4, inter-node transfer of
   the 32-byte slot record (enqueue/copy) 4, acknowledgement handling
   amortised 2, early-stop coordination check amortised 2 (stop flag
   polled once per block per generator node, broadcast on collision;
   generator nodes are at most 2^20 in number, so in-flight leaves
   after a collision are at most one block (2^21 leaves) per generator
   node, at most 2^41 leaves total, negligible against expected
   leaves and absorbed in the ledger margin). Linear
   probing within a shard; probe cap 4096 (see Worst case). Table zeroed in-run:
   2^130 64-byte stores, charged in preprocessing. Load factor at cap
   5sqrt(N) is 0.172; at typical stopping point below 0.09.
   Expected probing charged 12 instructions/leaf, derived as follows:
   linear-probing insertion at load alpha costs
   0.5(1+1/(1-alpha)^2) probes on average; integrating over the
   stopping-time distribution (load grows from 0 to 0.172 at cap,
   hazard from the success model) gives 1.05 expected probes,
   at 6 instructions/probe plus 4 for the insert store and fingerprint
   compare, i.e. under 12/leaf.
7. **Leaf ID and regeneration.** ID = block index (up to
   2^107.46 blocks at cap, 110 bits allocated) + offset/sign
   (21 bits) = 131 bits, stored in the 20-byte (160-bit) ID field.
   Regeneration: recompute (a0,b0)=PRF(seed,block), R, step point from
   stored step set, leaf x-coordinate and key; deterministic and
   specified. Fingerprint false-match probability per probe is at
   most load x 2^-96, negligible.
8. **Early stopping and cap.** Stop at first verified key collision,
   solve the sign/automorphism equations, verify [x]P=Q. Cap
   L=5sqrt(N) leaves; abort opened run at cap.

## Success probability: per-channel difference-set derivation

Let S={0,+/-T_j} in the exponent group Z_r, K=2m+1, and let
G={+/-1, +/-lambda, +/-lambda^2} be the automorphism group acting by
multiplication, N=(r-1)/6 classes. A class collision between blocks
i,j is: exists u,v in S and g in G with R_i+u = g(R_j+v), i.e.
R_i - g R_j in gS - S. The six channels behave differently:

- **g = +1:** condition R_i - R_j in S-S = D, |D| <= (K^2+1)/2 because
  S is symmetric. Collisions cluster in swapped pairs:
  R_i+u = R_j+v implies R_i-v = R_j-u. Effective independent
  difference values: K^2/2, not K^2.
- **g = -1:** condition R_i + R_j in -S-S = D (S symmetric), again
  |D| <= (K^2+1)/2, and collisions cluster: R_i+u = -(R_j+v) implies
  R_i+v = -(R_j+u) (the swapped pair). Effective values: K^2/2.
- **g = +/-lambda, +/-lambda^2 (four channels):** condition
  R_i - g R_j in gS - S. S is not invariant under multiplication by
  lambda (the step coefficients are random; lambda S is an independent
  random symmetric set), so |gS - S| is about K^2 with no forced
  swapped pairing: a collision R_i+u = g(R_j+v) does not imply any
  second collision between the same blocks, since the would-be partner
  leaves would need step values lambda v or lambda^{-1} u, which are
  not in S. These four channels are unclustered.

Per prior block, for uniform independent midpoint R_i, the collision
probability is therefore, outside negligible degeneracies (step-set
collisions, lambda S intersecting S in more than {0}, within-block
class collisions, each O(K^2/r) or smaller),

  [2 x (K^2/2) + 4 x K^2] / r = 5K^2/r = 5K^2/(6N).

Integrating the hazard over B blocks, L = BK leaves, gives the
heuristic model derived from the block structure:

  s(L) = 1 - exp(-5L^2/(12N))
  E[min(T,L)] = sqrt(3 pi N/5) erf(L sqrt(5/(12N)))

The exponent coefficient is 5/12, not the 1/4 of the negation-only
case (where both channels cluster) and not the naive 1/2.
experiment.py includes a 6-fold block simulation in Z_r
(r = 6N+1 prime, lambda of order 3, canonical key = orbit minimum)
confirming simulated success matches 1-exp(-5L^2/(12N)) and not
1-exp(-L^2/(4N)) or 1-exp(-L^2/(2N)).

At cap L=5sqrt(N): s_cap = 1-exp(-125/12) = 0.999970. Cold success =
0.3902 x 0.999970 = 0.390188, minus redraw-cap, probe-cap and
degeneracy losses below 10^-6, still >= 0.39015 > 0.39, with margin
about 1.9x10^-4 above 0.39. Expected leaves cold =
0.3902 x sqrt(3pi/5) erf(5sqrt(5/12)) sqrt(N) = 0.53572 sqrt(N)
= 2^125.235.

Canonical-key uniformity heuristic: the table index and shard are
taken from the low bits of min{{x,beta x,beta^2 x}} (in the form stated
in Setting). We assume these low bits are close to uniform over
classes, so shards are load-balanced and linear-probing statistics
apply per shard. This is a heuristic: the minimum-of-orbit operation
could in principle bias low bits. No algebraic bias mechanism is
known, the fingerprint/ID layout does not depend on it, and a mild
bias would show up only as probing/load imbalance, bounded by the
probe cap below; it does not affect the collision-success model,
which is about class equality, not table placement.

## Cost ledger

CIOS Montgomery multiplication, 6x64 limbs (verify_fp.py checks
output a*b*R^-1 mod p on random inputs). Pricing basis: reference
count, not a hand-assembly budget. The reference blst base-field
multiply is 383 instructions; compiled C in this package
(fp_mont.c -> fp_mont.s) counts 677 dynamic instructions including
prologue/spills, so the reference count is the tighter supplied
evidence. We price M=S=383 and canonicalisation at 150 (beta x via
64-bit chunk tables built in-run and charged, beta^2 x subtraction,
min of three; itemised estimate 128, priced at 150 for margin). An
earlier hand budget (M=333/S=315, canonicalisation 128) rested in
part on a 4-instruction limb-product carry sequence that is
algebraically wrong (the incoming carry was never added to the low
limb; a correct straightforward sequence is 6 instructions per limb
product), so no hand-assembly saving is claimed. Sensitivity: if a
hand kernel at M=333/S=315 with canonicalisation 128 were
established, the score would be about 124.69; if M=S=450 and
canonicalisation 170, per-leaf 1843, score about 125.12, above the
claimed bound.

Per leaf:

| Item | Instructions |
|---|---:|
| Batch inversion, 1.5M (M=383) | 575 |
| lambda, 1M | 383 |
| lambda^2, 1S (S=383) | 383 |
| Overhead (48-byte operands) | 50 |
| GLV canonicalisation (priced) | 150 |
| Collision-table probe/insert, expected | 12 |
| Shard routing/transfer/ack/coordination | 24 |
| Preprocessing amortised | 12 |
| **Total per leaf** | **1589** |

Preprocessing amortisation: table zeroing 2^130 instructions over
expected opened-run leaves 1.37293sqrt(N) is 10.62
instructions/leaf; midpoint scalar multiplication about 1/leaf;
step-set and canonicalisation-table construction, PRF derivation,
per-block inversion and gate each below 0.1/leaf. Total preprocessing
ledgered at 12/leaf. Absolute opened-run preprocessing
at most 2^119.10 units, included in the total.

Expected total work:

  E[work] = 2^125.235 leaves x 1589 / 2000
          = 2^124.903 units <= 2^124.96 (claimed)

## Worst case

Probing is capped at 4096 probes per insertion (6 instructions/probe
worst case); exceeding the cap aborts the run. Abort probability under
the standard random-hashing heuristic: displacement above 4096 at
maximum load factor 0.172 requires some interval of 4096 consecutive
slots to receive at least 4096 keys, mean 0.172x4096. A Chernoff/KL bound for the interval key count
gives probability at most 2^-5566 per interval; union over all
2^131 intervals gives abort probability below 2^-5435 per
run, utterly negligible against the success margin of about
1.9x10^-4 above the 0.39 threshold (gate margin). Redraws capped at 8
per block as above. Worst-case per-leaf cost is therefore the ledger
with expected probing (12) replaced by 4096x6=24576, and worst-case
opened-run work at the 5sqrt(N) cap is at most 2^132.20
units. This worst case is dominated by the deliberately generous
probe cap; the claimed score is expected work, matching gated
frontier accounting. Worst-case figure stated for readers who require
it.

## Memory, advice, heuristics

Peak memory: 2^136-byte sharded table (2^73 nodes x 2^63 bytes) plus
step set and canonicalisation tables, at most 2^136.01 bytes total.
Memory reported, not scored; accesses, routing and zeroing charged.
Advice 0 bytes; all tables built in-run from public constants/seed.
Heuristics: block-collision model derived above (difference-set
bound plus random-midpoint heuristic), kernel budgets with evidence
supplied in-package (C model, assembly, verification and count
scripts), hashing/probing distribution, scalar AArch64 + FEAT_LS64
slot moves, sharded analytic machine as specified. No SIMD, no
custom MMIO, no uncharged advice.

## Leaderboard framing

Accepted powers 116.335493 (Cheon), published awaiting-review best 107.961664 via STNFS. This generic v2 claim at 124.96 is not competitive on this track; it is an honest baseline slot for iteration.

## Verification

experiment.py (stdlib only): toy-curve paired-leaf formula and
collision secret recovery, 6-fold block-structure simulation vs per-channel
model, score recomputation (124.903 < 124.96). Kernel
evidence files in this package: C model, compiled assembly, Python
verification, analysis/count scripts. Experiments do not validate
production heuristics or assembly counts beyond what is stated.
