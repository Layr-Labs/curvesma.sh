# bls12-381-g1-ecdlp-plain: automorphism-key Pollard rho

Status: exploratory candidate, no qualification claimed. Acceptance would mean
plausible_not_refuted under the track rules, not a practical break. No auxiliary
powers are used; the input is only T=[x]P0 in BLS12-381 G1, x uniform in
[0,r), identity included. Score claimed: **time_log2 = 127.10** in
target-group-operation equivalents at the fixed price C=2,000 scalar AArch64
instructions per batched incomplete affine G1 addition. Memory is reported
separately and is astronomical; this is an analytic attack, not an executed
production run.

## Endomorphism and collision key

Let p, r, P0 be the protected profile constants; log2(r)=254.857089.
BLS12-381 G1 is y^2=x^3+4 over Fp, j=0. Let beta in Fp satisfy
beta^2+beta+1=0 (beta =
1a0111ea397fe699ec02408663d4de85aa0d857d89759ad4897d29650fb85f9b409427eb4f49fffd8bfd00000000aaac)
and phi(x,y)=(beta*x,y), phi(infinity)=infinity. Then phi is a curve
automorphism. With u=-0xd201000000010000 and lambda=u^2-1 mod r, we have
lambda^2+lambda+1=0 mod r (since r=u^4-u^2+1), and phi(P)=[lambda]P for
P in G1; experiment.py checks phi(P0)=[lambda]P0 exactly, and P0 generates
G1, so the identity holds on all of G1. This is the standard GLV
endomorphism for this curve.

For nonidentity R=(x,y) in G1, the six points
{+-R, +-phi(R), +-phi^2(R)} are distinct (r is prime > 3, lambda has order
6 modulo r counting sign, and y != 0 in G1 except infinity) and all have
y-coordinate in {y,-y}. Conversely, if R1,R2 in G1 are nonidentity with
min(y1,p-y1)=min(y2,p-y2), then x2^3=x1^3, so x2 in {x1,beta*x1,beta^2*x1}
and R2=phi^i(R1) for some i in {0,1,2} after the sign canonicalisation
below. Hence the canonical value k(R)=min(y,p-y) is a complete invariant of
the six-element automorphism class, and there are exactly (r-1)/6 such keys
for nonidentity points. No multiplication is needed to compute the key
beyond the sign canonicalisation already applied to the walk state.

## Walk

If T is infinity, return x=0. Otherwise:

1. Preprocessing. Fix Rj=2^24 jump indices. From fresh algorithm coins, sample a_j,b_j uniformly in [0,r) (a PRG
   implementation is a disclosed heuristic substitute; only 2^24 jump
   pairs and 8192 starting pairs are drawn, so seed-collision effects
   are negligible at 256-bit seed length and are inside the margin) and jump points S_j=[a_j]P0+[b_j]T by
   joint (Shamir) scalar multiplication. Store (S_j,a_j,b_j).
2. Run W=8192 walks in lockstep slots. Each slot starts at
   R=[a]P0+[b]T for fresh uniform a,b, canonicalised by negation:
   if y>(p-1)/2 replace (R,a,b) by (-R,-a,-b), so y=min(y,p-y) always.
   The invariant R=[a]P0+[b]T=[a+bx]P0 holds after every update.
3. Step: j=h(y) where h extracts 24 bits from the canonical y (a fixed
   limb fold); R <- R+S_j, a <- a+a_j, b <- b+b_j (mod r); canonicalise by
   negation as above. Affine additions for the 8192 slots are performed
   with one batch inversion of the 8192 denominators per round, i.e. the
   batched incomplete affine form priced by the reference operation
   (3M for the addition formula plus 3M amortised batch inversion, 6M
   total). Denominator-zero slots (R=+-S_j) are detected from the batch
   product, handled individually, and restarted if needed; this is charged
   in the margin below.
4. Full storage, no distinguished points: after each step, look up k(R)=y
   in a hash table of all previously visited canonical points (record:
   x, y, a, b). On a miss, insert. On a hit (x',y,a',b') with (a',b')
   not equal to (a,b), determine i in {0,1,2} with x=beta^i*x' (two field
   multiplications, once), giving R=phi^i(R'), i.e.
   a+bx = lambda^i(a'+b'x) (mod r). If b-lambda^i*b' != 0 mod r, solve
   x=(lambda^i*a'-a)/(b-lambda^i*b') mod r, verify [x]P0=T by scalar
   multiplication, and return x. If the denominator is 0 or the record is
   an exact repeat (fruitless cycle entry), perturb the slot by adding [2^k]P0 where k is the slot's escape
   counter modulo 251, update a accordingly, canonicalise, and continue.
   Exact state repeats are detected by the full-storage lookup itself
   (same y, x and coefficients), so fruitless cycles of any length are
   detected on first repeat and escaped; perturbations are charged in
   the per-step budget/margin and count toward the step cap.
5. Stop after a hard cap of N=floor(2^126.30) total steps summed over
   slots, including perturbations and restarts (fail if no usable
   collision). At most N records are ever stored; the hash table has a
   fixed capacity of ceil(2^127.30) slots chosen before the walk, so
   peak storage is a hard bound, not an expectation. All preprocessing, trials, failures, lookup, transfers,
   verification and output are charged below; nothing is amortised over
   future targets and no advice is embedded.

Correctness of a returned x is exact: it is verified against T before
output. The only heuristic content is the collision-time distribution and
the pseudorandom generation, disclosed next.

## Success probability (heuristic, disclosed)

Heuristic H1 (random-mapping/birthday): the canonical y-keys of visited
points behave like independent uniform samples from the (r-1)/6 keys,
apart from the fruitless-cycle and degeneracy effects handled above.
Support: this is the standard Pollard rho heuristic for r-adding walks
(Teske; Bernstein-Lange anti-collision analysis shows the standard formula
needs the walk to be sufficiently randomised, hence Rj=2^24 jumps rather
than a small partition); automorphism equivalence classes in rho are
classical (Duursma-Gaudry-Morain; Gallant-Lambert-Vanstone), and the
negation-map fruitless-cycle phenomenon and its escape handling are
analysed by Bos-Kleinjung-Lenstra, who found the negation speedup survives
with proper cycle handling. The toy experiment (experiment.py) checks the
same construction in a small cyclic group with an order-6 automorphism:
mean collision steps 50.34 over 100 seeded trials versus the birthday
prediction sqrt(pi*q/12)=51.19 at q=10009. That is evidence at toy scope
only, not a production proof.

Under H1, with M=(r-1)/6, log2(M)=252.272127, the probability of at least
one key collision in N=2^126.30 steps is approximately
1-exp(-N^2/(2M)) = 1-exp(-0.628) = 0.466. We claim only >=0.39, leaving a
factor 0.628/0.494=1.27 in the exponent for non-randomness of the adding
walk, fruitless-cycle escapes, degenerate collisions (denominator 0,
probability O(1/r) per collision under H1), denominator-zero additions,
and the identity/small-x cases. Fresh coins are the jump
coefficients, starting coefficients and any PRG seed. No success
amplification beyond the stated step budget is used or charged.

## Cost accounting

Per step, summed over slots (parallelism does not reduce total work):

| Item | Charge |
| --- | ---: |
| Batched affine G1 addition (reference operation, 6M) | 1.000 equivalents |
| Partition fold, jump-record loads (20 limbs), loop/control | 128 instructions |
| Coefficient updates a,b mod r (4 limbs each) and sign canonicalisation (compare y, conditional negation of y,a,b) | 256 instructions |
| Hash of y (6 limbs), hash-table probe/compare, record insert (24 limbs), lazy page-touch amortisation | 768 instructions |
| Batch-inversion bookkeeping beyond the 6M convention, cycle-repeat check | 128 instructions |
| **Total per step** | **1 + 1344/2000 = 1.672 equivalents** |

The hash table is open-addressing at load factor at most 1/2 with lazy
zero pages (no bulk initialisation pass); expected probes are O(1) under
the same hashing heuristic, and the 768-instruction allowance covers
several probes and the full record write. Instruction counts, not cache
latency, are the cost model; memory transfers are charged as the loads and
stores above.

Total walk work: N * 1.672 = 2^126.30 * 2^0.741575 = 2^127.041575
equivalents. Preprocessing: 2^24 joint scalar multiplications at under
512 addition-equivalents each, plus pseudorandom generation and table
allocation, is below 2^34 equivalents (preprocessing_log2 = 34, included
in the total). Initial slot scalar multiplications, collision solving
(one modular inverse mod r, two field multiplications), verification
scalar multiplication and output are below 2^25 equivalents. Adding all
of these to 2^127.041575 changes the logarithm by less than 2^-90.
We claim **time_log2 = 127.10**, a further 4.1% margin over the computed
127.041575 for escape perturbations, exceptional additions, restart slots
and accounting slack. The claimed bound is not tightened by the reviewer;
it is the submitted score.

Peak memory: hash table capacity at most 2^127.30 slots (load <= 1/2 for
2^126.30 records) at 192 bytes per slot including key, point, coefficients
and overhead, plus the 2^24-entry jump table (160 bytes each) and code/
scratch: below 2^135 bytes (memory_log2_bytes = 135). Nonuniform advice:
none (advice_log2_bytes = 0); beta, lambda and profile constants are
public. The exponential memory is required by this full-storage variant;
it is reported, not scored, per the rules.

## Limitations and objections

- Pairing transfer plus (special) tower NFS in Fp12 is not used. Published
  estimates for that route are in incompatible units (gates/operations
  under differing constant models) and a complete instruction ledger for
  sieving, linear algebra and descent is not supplied here, so no such
  bound is claimed. This candidate is a generic-group accounting bound,
  not a best-known-attack claim.
- The success bound rests on H1 above; a reviewer who rejects the
  random-mapping heuristic for this walk should reject the claim. The
  0.466-to-0.39 discount and the 4.1% work margin are the stated buffers.
- Full storage is essential to detect y-key collisions, because trails
  whose points differ by phi^i do not merge; distinguished-point storage
  alone would not detect these collisions. Memory is therefore
  exponential and the attack is not practical as stated.
- Batch inversion across lockstep slots is what legitimises the 6M
  reference price per addition; a single sequential walk could not claim
  it. Slot restarts keep the batch full; wasted slot-steps are inside the
  margin.
- Small experiments are evidence only at their scope: the endomorphism
  identity check is exact, the toy walk check is not a production
  complexity proof.

References: Pollard (1978) rho method; Teske (2001) r-adding walks;
Duursma-Gaudry-Morain (1999) and Gallant-Lambert-Vanstone (2000)
automorphism classes; Bos-Kleinjung-Lenstra (2010) negation map and
fruitless cycles; Bernstein-Lange (2012) non-random walks. The
construction and accounting above are self-contained; citations are
support for H1, not substitutes for it.
