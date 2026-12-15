# p256-ecdlp: gated early-stop paired-leaf birthday search (v2)

## Claim

For uniform x in [0,r), input Q=[x]P for the fixed standard NIST P-256
generator P,
the algorithm below recovers x with probability at least 0.39015 over
the uniform challenge and fresh coins, with **expected** total work at
most 2^126.20 target-group-operation equivalents
(C=1000 scalar AArch64 instruction equivalents), including gate,
preprocessing, table zeroing, aborted runs, verification and output.
Peak memory at most 2^136.01 bytes. Opened-run preprocessing at most
2^120.10 units, included in the total. Nonuniform advice
0 bytes. Worst-case opened-run work at most 2^134.80 units (see
Worst case). Analytic claim, not practical execution.

## Setting

P-256 is y^2 = x^3 - 3x + b over F_p, prime order r,
log2(sqrt((r-1)/2)) = 127.500000. Only negation automorphism: classes
{R,-R}, N=(r-1)/2, key is the Montgomery-form x-coordinate xR mod p
(bijection, no conversion). Collision gives R_i = +/- R_j.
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
   6sqrt(N) is 0.530 (<0.6); at typical stopping point below 0.16.
   Expected probing charged 12 instructions/leaf, derived as follows:
   linear-probing insertion at load alpha costs
   0.5(1+1/(1-alpha)^2) probes on average; integrating over the
   stopping-time distribution (load grows from 0 to 0.530 at cap,
   hazard from the success model) gives 1.23 expected probes,
   at 6 instructions/probe plus 4 for the insert store and fingerprint
   compare, i.e. under 12/leaf.
7. **Leaf ID and regeneration.** ID = block index (up to
   2^109.09 blocks at cap, 110 bits allocated) + offset/sign
   (21 bits) = 131 bits, stored in the 20-byte (160-bit) ID field.
   Regeneration: recompute (a0,b0)=PRF(seed,block), R, step point from
   stored step set, leaf x-coordinate and key; deterministic and
   specified. Fingerprint false-match probability per probe is at
   most load x 2^-96, negligible.
8. **Early stopping and cap.** Stop at first verified key collision,
   solve the sign/automorphism equations, verify [x]P=Q. Cap
   L=6sqrt(N) leaves; abort opened run at cap.

## Success probability: difference-set derivation

This corrects the v1 clustering error. Let S={0,+/-T_j} in the
exponent group, K=2m+1, D=S+S. Because S is symmetric,
|D| <= 2m^2+2m+1 = (K^2+1)/2, not ~K^2: R_i+u=R_j+v implies
R_i-v=R_j-u, so collisions come in swapped pairs. A collision between
blocks i,j (including negation/automorphism class equality, absorbed
in N) requires the midpoint difference to lie in D (up to the class
folding). Hence, outside negligible step-set degeneracies, after i
prior blocks the conditional no-collision probability for the next
block is at least 1-(2i+1)|D|/(r') with r' the class-count scale, and
multiplying over blocks to cap L gives failure probability
exp(-L^2/(4N)) up to negligible corrections. We therefore use, as a
heuristic model derived from the block structure (not a generic
Poisson assumption):

  s(L) = 1 - exp(-L^2/(4N))
  E[min(T,L)] = sqrt(pi N) erf(L/(2sqrt(N)))

At L=6sqrt(N): s_cap = 1-exp(-9) = 0.999877. Cold success =
0.3902 x 0.999877 = 0.390152, minus redraw-cap and degeneracy losses
below 10^-6, still >= 0.39015 > 0.39. Expected leaves cold =
0.3902 x sqrt(pi) erf(3) sqrt(N) = 0.69160 sqrt(N) = 2^126.968002.
experiment.py includes a block-structure simulation in Z_{2N} with
negation classes confirming simulated success matches
1-exp(-L^2/(4N)) and not 1-exp(-L^2/(2N)).

## Cost ledger

Sparse-CIOS Montgomery multiplication: prime limbs
[2^64-1, 2^32-1, 0, 2^64-2^32+1], Montgomery constant p'=1, so each
CIOS reduction step is shifted adds/subs only (verified in
verify_cios.py). Pricing basis: compiled count, not a hand-assembly
budget. Compiled C (mont_sparse.c -> mont_sparse.s) counts 139
instructions including prologue/loads/stores; count_asm.py reproduces
the count. We therefore price M=S=139. An earlier hand budget
(M=111/S=108) rested on a 4-instruction limb-product carry sequence
that is algebraically wrong (the incoming carry was never added to
the low limb; a correct straightforward sequence is 6 instructions
per limb product), so no hand-assembly saving is claimed.
Sensitivity: if a hand kernel at M=111/S=108 were established, the
score would be about 125.85; if M=S=160, per-leaf 636, score about
126.32, above the claimed bound.

Per leaf:

| Item | Instructions |
|---|---:|
| Batch inversion, 1.5M (M=139) | 209 |
| lambda, 1M | 139 |
| lambda^2, 1S (S=139) | 139 |
| Overhead: subtractions, loads, addressing, loop | 35 |
| Collision-table probe/insert, expected | 12 |
| Shard routing/transfer/ack/coordination | 24 |
| Preprocessing amortised | 5 |
| **Total per leaf** | **563** |

Preprocessing amortisation: table zeroing 2^130 instructions over
expected opened-run leaves 1.77245sqrt(N) is 3.19
instructions/leaf; midpoint scalar multiplication about 1/leaf;
step-set construction, PRF derivation,
per-block inversion and gate each below 0.1/leaf. Total preprocessing
ledgered at 5/leaf. Absolute opened-run preprocessing
at most 2^120.10 units, included in the total.

Expected total work:

  E[work] = 2^126.968002 leaves x 563 / 1000
          = 2^126.139 units <= 2^126.20 (claimed)

## Worst case

Probing is capped at 4096 probes per insertion (6 instructions/probe
worst case); exceeding the cap aborts the run. Abort probability under
the standard random-hashing heuristic: displacement above 4096 at
maximum load factor 0.530 requires some interval of 4096 consecutive
slots to receive at least 4096 keys, mean 0.530x4096. A Chernoff/KL bound for the interval key count
gives probability at most 2^-974 per interval; union over all
2^131 intervals gives abort probability below 2^-843 per
run, utterly negligible against the success margin of about
1.5x10^-4 above the 0.39 threshold (gate margin). Redraws capped at 8
per block as above. Worst-case per-leaf cost is therefore the ledger
with expected probing (12) replaced by 4096x6=24576, and worst-case
opened-run work at the 6sqrt(N) cap is at most 2^134.80
units. This worst case is dominated by the deliberately generous
probe cap; the claimed score is expected work, matching gated
frontier accounting. Worst-case figure stated for readers who require
it.

## Memory, advice, heuristics

Peak memory: 2^136-byte sharded table (2^73 nodes x 2^63 bytes) plus
step set, at most 2^136.01 bytes total.
Memory reported, not scored; accesses, routing and zeroing charged.
Advice 0 bytes; all tables built in-run from public constants/seed.
Heuristics: block-collision model derived above (difference-set
bound plus random-midpoint heuristic), low bits of the Montgomery-form
x-coordinate key assumed close to uniform over classes for shard
load balance and probing statistics (a bias would affect only
probing/load imbalance, bounded by the probe cap, not the
collision-success model), kernel budgets with evidence
supplied in-package (C model, assembly, verification and count
scripts), hashing/probing distribution, scalar AArch64 + FEAT_LS64
slot moves, sharded analytic machine as specified. No SIMD, no
custom MMIO, no uncharged advice.

## Leaderboard framing

Accepted 127.234797, published awaiting-review best 124.341603. This v2 claim beats accepted by 1.03 bits and does not beat the frontier; v1 was rejected for the clustering error corrected here.

## Verification

experiment.py (stdlib only): toy-curve paired-leaf formula and
collision secret recovery, block-structure simulation vs corrected
model, score recomputation (126.139 < 126.20). Kernel
evidence files in this package: C model, compiled assembly, Python
verification, analysis/count scripts. Experiments do not validate
production heuristics or assembly counts beyond what is stated.
