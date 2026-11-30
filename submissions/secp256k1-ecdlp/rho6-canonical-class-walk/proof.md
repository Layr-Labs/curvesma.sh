# secp256k1-ecdlp: parallel Pollard rho on six-element classes (2^127.573547)

Status: exploratory analytic claim. The algorithm is a fully specified
van Oorschot–Wiener parallel collision search on the classes
{±ζ^i R : i = 0,1,2} of the order-6 automorphism group of secp256k1, with
explicit fruitless-cycle detection and escape. All work is charged under
`classical-group-work-v2` (C = 1000) and the `production-v2` target. The
claim rests on three disclosed heuristics (H1–H3 below). No full-size run is
claimed. This is a standard generic attack, not novel cryptanalysis.

| Quantity | Bound |
| --- | --- |
| total computation (time_log2) | **127.573547** (2^127.573547 reference-operation equivalents) |
| success probability | ≥ 0.39 (≥ 0.40 − 2^-38 under H1–H3) |
| peak memory | ≤ 2^103.6 bytes (claimed ≤ 2^104) |
| preprocessing (included in total) | ≤ 2^28.0057 units |
| nonuniform advice | 0 bytes (log2 = 0) |

## 1. Target, constants and notation

p, r, P (= G below), the curve y² = x³ + 7 and the encodings are those of the
protected `target-profile.json`. The cofactor is 1 and r is prime, so every
valid input Q satisfies Q = [x]G for a unique x in [0, r).

Public constants (derivable from the profile in negligible, charged setup time):

- β ∈ F_p with β³ = 1, β ≠ 1 and λ ∈ Z_r with λ³ = 1, λ ≠ 1, chosen so that
  [λ](x, y) = (βx, y) for every point (verified on G by the experiment).
  ζ(x, y) = (βx, y) is an automorphism of order 3. Negation is (x, −y).
- p ≡ 1 (mod 3) and r ≡ 1 (mod 6) (both checked by the experiment).
- 1 + β + β² ≡ 0 (mod p), so β²x = −x − βx (one multiplication, not two).

The group U = {±1, ±λ, ±λ²} ≅ μ6 acts on E(F_p) ∖ {O} freely: a point fixed by
a nontrivial u ∈ U would have order dividing u − 1 ≠ 0 mod r, impossible for
prime r. So the nonidentity points form exactly (r − 1)/6 classes of size 6.
Let N = (r − 1)/6 + 1 (the identity class included); log2 N = 253.415037….

**Canonical representative.** For R = (x, y) ≠ O compute x₁ = βx and
x₂ = −x − x₁ (mod p, all fully reduced to [0, p)). Let x* be the least of the
integers x, x₁, x₂ and i ∈ {0,1,2} its index. Let y* = y if y is even,
else p − y (y ≠ 0 since there is no 2-torsion; y and p − y have opposite
parity because p is odd). canon(R) = (x*, y*) = [σ]R with σ = ±λ^i. Because
the six class members have exactly the x-coordinates {x, βx, β²x} and the
y-coordinates {y, p − y}, canon is constant on each class and distinct classes
have distinct canonical x* (two canonical points with the same x* have the
same y* by the parity rule). The experiment checks this on production points.

## 2. Algorithm

Parameters (fixed): n = 2^16 partitions; distinguished-point (DP) mask
θ = 2^-32; W = 2^12 concurrent walks processed as one Montgomery batch;
checkpoint period w = 32; cycle-check depth L = 12; trail cap
T_max = 64/θ = 2^38; detection tail D = 32/θ = 2^37 rounds;
R₁ = 35,319,958,434,881,724,765,397,680,189,542,927 main rounds (this is
⌈k/(0.99 W)⌉ with k defined in §3).

```text
Input Q. Decode/validate; if Q = O output 0.
Coins: for j < n draw c_j, d_j uniform in [0,r) (rejection sampling on
  256-bit words); A_j = [c_j]G + [d_j]Q; redraw j if A_j = O.
start(): draw a, b uniform in [0,r), b != 0; R0 = canon([a]G + [b]Q)
  (redraw if O); trail state: R = R0, t = 0, checkpoint cp = x(R0);
  remember (a, b) for this trail.
index(R) = x* mod 2^16 ; DP(R) := bits 16..47 of x* are all zero.
transition(R):
  j = index(R); S = R + A_j  (batched incomplete affine addition);
  if x(R) = x(A_j): abort the whole run (failure).
  R = canon(S); t = t + 1.
  ph = t mod w.
  if ph = 0: cp = x(R).
  elif ph <= L and x(R) = cp and cp is set:            # cycle of length ph
      walk the cycle once more (ph - 1 further transitions without checks),
      let Rmin be the cycle point with least x*; R = canon(2*Rmin);
      t = t + 1; cp = unset (until the next t = 0 mod w).
  if DP(R): end trail as "DP"; elif t > T_max: end trail as "abandoned".
Search: run W trails in lockstep rounds (one transition per walk per round,
  additions of a round batched with one field inversion) for R1 + D rounds.
  On "DP": insert (x*, a, b, t) into the DP table. If x* is already present
  with a different trail: collision handling (below). Restart the walk with
  start(). On "abandoned": restart with start().
Collision handling: re-walk both trails from their stored (a, b), applying
  the identical transition rule (same checks, same escapes) while tracking
  coefficients (A, B) with canonical point = [A]G + [B]Q:
      addition step: (A, B) <- sigma*(A + c_j, B + d_j) mod r
      escape doubling: (A, B) <- sigma*(2*A_min, 2*B_min) mod r
  stopping at the trail's first DP. This gives [A1]G+[B1]Q = [A2]G+[B2]Q.
  If B1 != B2: x = (A2 - A1)/(B1 - B2) mod r; verify [x]G = Q; output x.
  Otherwise ("useless" collision) continue searching.
DP table: open addressing with linear probing, 2*E_max slots (load <= 1/2),
  slot index taken from bits 48.. of x* (disjoint from index and DP bits).
Caps (abort = failure): more than E_max trail ends, more than X_max escapes,
  more than 4*E_max total DP-table probes, more than 4 collision re-walk
  pairs; the run also stops (failure) when the round budget is exhausted.
```

The transition is a function of the class of R only, because index, DP,
the added constant and the canonicalisation all depend only on canon(R), and
canon(u·S) = canon(S) for u ∈ U. Cycle detection compares canonical x*, so a
detected repeat is an exact repeat of the deterministic class state: the walk
is genuinely periodic. The escape point canon(2·Rmin) depends only on the cycle
(its least element), not on where the walk entered it or on the trail's phase.
So two walks that reach the same class follow identical class paths afterwards
(escapes included) and reach the same DP. Since Rmin = [σ']·(…) is tracked,
canon(2Rmin) = [σ·2]Rmin, giving the doubling coefficient rule above.

**Correctness of the output.** Two trails that end at the same DP have the same
canonical point, so [A1]G + [B1]Q = [A2]G + [B2]Q exactly (the σ factors are
tracked). With Q = [x]G this gives (B1 − B2)x ≡ A2 − A1 (mod r). If B1 ≠ B2,
the output is the unique x, and the attack-side check [x]G = Q confirms it.

**Why B1 ≠ B2 with probability 1 − 1/r.** A trail's point path depends only
on its start point R0 = canon([a]G + [b]Q) and on the table points A_j. For a
fixed R0 the r pairs (a, b) representing it are equally likely, because a and
b are drawn uniformly and independently. Along the path, (A, B) is an affine
bijection of (a, b) determined by the path (multiplication by units and adding
the c_j, d_j). So given both point paths, B1 is uniform on Z_r for the first
trail and independent of B2 for the second trail (independent starts). Hence
P(B1 = B2) = 1/r for each collision.

## 3. Success probability

A transition is a *fresh visit* if it lands on a class not previously visited
by any trail. An *inter-trail collision* is a fresh-visit attempt that lands on
a class already visited by a different trail (with a different start).

**H1 (collision heuristic).** With uniformly random table coefficients and
independent uniform starts, the number K of fresh visits before the first
inter-trail collision satisfies P(K > k) ≤ exp(−k²/(2κ²N)) with κ = 1.02,
for k in [2^120, 2^128].

For a uniformly random mapping on N classes the exponent would be −k²/(2N)
(κ = 1). The 2% slack covers the known O(1/n) deviations of n-adding walks.
Brent–Pollard's correction factor is sqrt(n/(n−1)) = 1 + 7.6·10^-6 at
n = 2^16. Teske found r-adding walks with r ≥ 16 within a few percent of
random. Negation-map and automorphism variants (Duursma–Gaudry–Morain;
Bos–Kleinjung–Lenstra; Bernstein–Lange–Schwabe) also have only O(1/n) effects
once fruitless cycles are handled. The toy experiment (§7) measures the
first-collision CDF of exactly this walk at four quantiles. It matches the
random-mapping prediction within sampling error at toy scale (n = 1024,
N ≈ 2^24.9). That is evidence, not a production proof.

Set k = ⌈κ·sqrt(2 ln(5/3)·N)⌉ = 143,223,844,251,782,789,192,678,209,075,804,149,820
(log2 k = 126.751539). Under H1, P(K ≤ k) ≥ 1 − 3/5 = 0.40.

**H2 (DP heuristic).** Along a walk, the events "R is distinguished" behave as
independent trials with probability θ = 2^-32 (bits 16..47 of x* are
unrelated to the index bits 0..15 and to the walk structure).

**H3 (fruitless cycles).** Fruitless cycles are short cycles created by the
negation/automorphism cancellation. The dominant one is a 2-cycle, entered
when canon(R + A_j) = −(R + A_j) and the next index is again j. Its rate is
≈ 1/(6n) = 2.5·10^-6 per transition. Cycles of length 3–12 are rarer (O(n^-2)).
Undetected fruitless cycles (length > 12) have rate ≤ 2^-48 per transition
(the heuristic rate is O(n^-6) ≈ 2^-96). Each such cycle wastes at most
T_max = 2^38 slots before the trail is abandoned, i.e. ≤ 2^-10 of all slots.

Detection: a cycle of length ℓ ≤ L = 12 is detected at the first checkpoint
inside it, at most w + ℓ transitions after entry. The escape costs ℓ further
step slots plus one doubling. So under H3 the waste per event is ≤ w + 2L + 1 = 57
step slots. The waste fraction is about 1.5·10^-4 from detected cycles plus
≤ 2^-10 from undetected long cycles. Waste is allowed up to 1% of step slots. The escape-doubling cap X_max = S/2^14 is 11× the
expected count. The toy experiment checks the predicted rate 1/(6n) at
n = 16 and n = 64, and the detection/escape logic, directly.

**Event accounting.** Let S = W(R₁ + D) be the step slots. By H3 plus
concentration over ~2^127 transitions, the first W·R₁ slots contain at least
0.99·W·R₁ ≥ k fresh visits, except with probability ≤ 2^-40. Given an
inter-trail collision among them (probability ≥ 0.40 by H1), failure needs one
of the following:

1. *The first collision is with the same trail.* Under H1 every trail has
   length ≤ 2^38 and there are ≤ E_max ≈ 2^95.8 trails, so
   P ≤ E_max·2^76/(2N) ≤ 2^-80.
2. *The collision is with an abandoned trail.* By H2, P(trail length > T_max)
   ≤ e^-64, giving ≤ 2^-80.
3. *A trail is not detected within the D tail rounds.* At the collision round,
   both trails' lengths are below T_max − D except with probability ≤ 2e^-32.
   Both then reach the common DP within D further rounds except with
   probability ≤ 2e^-32 (H2). The collision happens before round R₁, so the D
   tail rounds suffice. Total ≤ 4e^-32 < 2^-44.
4. *An exceptional addition, x(R) = x(A_j).* This needs R = ±A_j: probability
   ≤ 2/r per transition, ≤ 2^-128 in total.
5. *A useless collision, B1 = B2.* Probability 1/r per collision.
6. *A cap is exceeded.* E_max = 2⌊S·θ⌋ + 2 + 2^13 is twice the expected
   number of trail ends plus W; a Chernoff bound under H2 gives ≤ 2^-60.
   X_max: ≤ 2^-60 under H3. With load ≤ 1/2 and keys behaving as uniform
   (H2-type assumption on x* bits), linear probing averages ≤ 2.5 probes per
   insert, so exceeding 4·E_max total probes has probability ≤ 2^-60. The
   re-walk cap of 4 pairs only matters after useless collisions (≤ 2^-250).

So the success probability is ≥ 0.40 − 2^-38 ≥ 0.39, over the uniform
challenge and fresh coins, conditional on H1–H3. The bound holds for every Q
(the class walk is randomised by the coins, not by x), hence also over the
uniform challenge distribution. Q = O is answered directly.

## 4. Cost model and per-transition ledger

Unit: one reference operation (batched incomplete affine secp256k1 addition,
6M with S = M and A = 0) costs 1. Any other work costs its scalar AArch64
instruction count divided by C = 1000. Field elements use the 5×52-bit
representation of Bitcoin Core's `field_5x52`, the organizer's measured
reference (179 instructions per multiplication).

**Reference part (1 unit per transition).** The W = 2^12 walks of a round form
one Montgomery batch. Per walk: forward prefix product (1M); backward pass
(2M) giving 1/(x(A_j) − x); then λ = (y(A_j) − y)·inv (1M), λ² (1S) and
λ(x − x₃) (1M). That is exactly the 3M batch amortisation + 3M formula of the
reference operation, whose field additions/subtractions are free (A = 0).

**Non-reference instructions per transition (charged, cap 750):**

| Item | Instr. |
| --- | ---: |
| Batch inversion, amortised: 255 squarings + 15 multiplications ≈ 270 × 179 ≈ 48.3k, plus zero test of the batch product, ≤ 64k per round / 4096 walks | 16 |
| Data movement for the two batch passes: ≈ 62 loads/stores of 52-bit limbs (x, y, A_j, dx, prefix products, canonical store) plus pointer arithmetic | 96 |
| Four full normalisations (x₃, y₃, βx₃, β²x₃), `fe_normalize` ≈ 50 each | 256 |
| βx₃: one field multiplication (179 measured, including call/loop) | 200 |
| β²x₃ = −x₃ − βx₃: `fe_add` + `fe_negate` | 16 |
| Least of three 5-limb integers: two branchless compares + selects | 48 |
| y parity test; p − y by 5-limb borrow subtraction; select | 32 |
| Index extraction, table address, DP test | 12 |
| Trail counter increment and T_max test | 4 |
| Checkpoint store (1/w) and L ≤ 12 five-limb compares per w = 32 transitions | 8 |
| Phase counter t mod w | 4 |
| Loop control (forward, backward/canonical passes) | 16 |
| **Itemised total** | **708** |

The charged cap is **750 instructions** (margin 42). So one transition costs
1 + 750/1000 = **7/4 units**. Exceptional-case handling costs only the batch
zero test (included); an abort is a failure, not extra work.

**Non-transition work (charged in full, no amortisation over targets):**

| Component | Bound (units) |
| --- | ---: |
| Escape doublings: ≤ X_max = ⌈S/2^14⌉, each ≤ 3 units (one batched affine doubling, its canonicalisation and bookkeeping; the ℓ cycle re-walk slots are already step slots) | 3·X_max ≈ 2^114.35 |
| Trail ends: ≤ E_max, each ≤ 2^12 + 3. A start [a]G + [b]Q by Shamir double-and-add in Jacobian coordinates: 256 doublings (≤ 2,000 instr.) and ≤ 256 mixed additions (≤ 3,000 instr.) and one inversion (≤ 64k) ≈ 1.35M instr. ≤ 2^12 units, plus coin sampling. DP-table inserts: ≤ 512 instr. each plus ≤ 64 instr. per probe, with total probes ≤ 4·E_max (cap), i.e. ≤ 768 instr. ≤ 1 unit per trail end. | E_max·4099 ≈ 2^107.77 |
| Collision re-walks: ≤ 4 pairs × 2 trails × T_max transitions, each ≤ 128 units (unbatched: one field inversion ≤ 64k instr., 6M addition and canonicalisation ≤ 2k instr., cycle checks, two mod-r additions and two mod-r multiplications by σ ≤ 2k instr.; the start recomputation and escapes are within the margin) | 2^48 |
| Table: n = 2^16 points [c_j]G + [d_j]Q, each ≤ 2^12 units | 2^28 |
| Setup: decoding/validation, β, λ, constants | 2^20 |
| Solve + verification + output: one inversion mod r, [x]G, compare, serialise | 2^13 |

## 5. Total computation

S = W·(R₁ + D) = 2^126.766039 step slots. Total
T = (7/4)·S + 3·X_max + 4099·E_max + 2^48 + 2^28 + 2^20 + 2^13, with
log2 T = 127.5735463105595673…. The submitted bound is
**127573547/1000000 = 127.573547 ≥ log2 T** (margin 6.9·10^-7 bits). The
experiment recomputes every quantity above with exact integers and
90-digit decimals and reports `claim_upper_bounds_total: true`.

Preprocessing is the table plus setup: log2(2^28 + 2^20) = 28.005625. It is
included in T.

## 6. Memory and advice

The DP table has 2·E_max slots of 112 bytes: canonical x* (32 B), start
coefficients a and b (32 B each), trail length (8 B) and occupancy/padding
(8 B). Add the A_j table with coefficients (2^16 × 128 B), walk and batch state
(W × 512 B) and 1 MiB for code, constants and stacks. Peak bytes ≈ 2^103.573,
claimed ≤ 2^104. There is no nonuniform advice: everything is computed from the
public profile and the input during the charged run.

## 7. Evidence (experiment.py, stdlib only)

- **Certificate.** Recomputes k, R₁, S, X_max, E_max, all components, log2 T,
  preprocessing and memory, and checks the claim bound.
- **Production algebra (real secp256k1).** β³ = 1 and λ³ = 1; [λ]G = (βx_G, y_G);
  β²x = −x − βx. On random production points: all six class members are the
  stated λ-multiples, canon is class-invariant and canon(R) = [σ]R. The
  coefficient tracking stays exact through 24 ordinary transitions and one
  doubling escape on a production table.
- **Toy run of the complete algorithm.** Curve y² = x³ + 7 over p = 191402479,
  prime order r = 191423413, N ≈ 2^24.93; n = 1024, θ = 2^-5, 8 walks,
  w = 8, L = 6, T_max = 2048. The run reports the solve rate, verified outputs,
  first-collision CDF against 1 − exp(−k²/2N) at q = 0.2, 0.4, 0.6, 0.8,
  fruitless-cycle events and escapes. A separate long walk at n = 16 and 64
  compares the measured cycle-entry rate with 1/(6n).
- The toy omits batching (the class path is identical; batching only changes
  cost) and uses Python big integers. On an exceptional addition it restarts
  the trail instead of aborting (none occurred); it does not cap re-walks or
  probes. It does not validate production costs,
  memory or the production-scale extrapolation of H1–H3.

## 8. Limitations

- H1–H3 are standard, well-supported heuristics, but they are heuristics.
  They are extrapolated from literature and toy-scale measurements.
- The instruction ledger is an analytic itemisation with margin, not a
  measured production kernel.
- The memory is astronomical (≈ 2^103.6 bytes) and the attack is not
  practical. This is a generic-algorithm accounting claim, not a weakness of
  secp256k1.

References (context only; the needed construction is fully given above):
Pollard 1978; van Oorschot–Wiener, J. Cryptology 1999; Duursma–Gaudry–Morain,
ASIACRYPT 1999; Gallant–Lambert–Vanstone, CRYPTO 2001; Teske, Math. Comp. 2001;
Bos–Kleinjung–Lenstra, ANTS 2010; Bernstein–Lange–Schwabe, PKC 2011.
