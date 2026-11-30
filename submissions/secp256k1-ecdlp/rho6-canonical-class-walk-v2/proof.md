# secp256k1-ecdlp: parallel Pollard rho on six-element classes, v2 (2^127.579019)

Status: exploratory analytic claim. The algorithm is a van Oorschot–Wiener
parallel collision search on the classes {±ζ^i R} of the order-6 automorphism
group of secp256k1, with explicit fruitless-cycle detection and escape.

Two properties hold by construction:

- **Total computation is a worst-case bound.** Every loop has a fixed bound,
  and all search work is drawn from one fixed budget.
- **Success rests on disclosed heuristics H1–H3** (§4). H2 is applied only to
  distinct states. H3 is used only through per-transition expectations, via
  linearity of expectation and Markov's inequality. No independence or
  concentration across cycle events is assumed.

No full-size run is claimed. This is a standard generic attack, not novel
cryptanalysis.

| Quantity | Bound |
| --- | --- |
| total computation (time_log2) | **127.579019**, worst case over all executions |
| success probability | ≥ 0.39 (≥ 0.3959 under H1–H3, §4.6) |
| peak memory | ≤ 2^123 bytes worst case (expected ≈ 2^101.9) |
| preprocessing (included in total) | ≤ 2^32.000353 units |
| nonuniform advice | 0 bytes (log2 = 0) |

## 0. Changes from v1 (submission d4a86fa7, rejected)

The v1 review accepted the class construction, canonicalisation, collision
equation and ledger arithmetic. It rejected v1 for the reasons below; each
has a fix in v2.

1. **Unbounded rejection/redraw loops.** v2 samples each scalar with at most 2
   draws and aborts (failure) otherwise. An identity table entry or identity
   start point aborts (failure) instead of redrawing. §2 lists every loop and
   its bound.
2. **H2 applied to repeated states in cycles.** v2 changes the trail-length
   counter to u = t − w·e, where e is the number of escapes. A lemma (§3.3)
   shows u ≤ #distinct states visited by the trail, so the DP heuristic is used
   only on distinct states. Undetected cycles and escape loops are handled
   separately as rare "trap" events.
3. **Unstated dependence assumptions behind concentration and cap bounds.**
   v2 uses only per-transition expected rates (H3) with Markov's inequality.
   The probabilistic caps are gone: escapes, restarts and inserts are charged
   to the unified budget (§5). The hash table is replaced by a crit-bit tree,
   whose worst case is deterministic, so no uniform-hashing premise is needed.
4. **The number of partitions is raised from 2^16 to 2^20.** This lowers the
   fruitless-cycle rate. The toy experiment now measures cycle-rate scaling at
   n = 16, 64, 256 and 1024.

## 1. Target, constants and notation

p, r, P (= G), y² = x³ + 7 and the encodings are those of the protected
`target-profile.json`. The cofactor is 1 and r is prime, so every valid input
Q is [x]G for a unique x in [0, r).

The constants β ∈ F_p and λ ∈ Z_r are nontrivial cube roots of unity, chosen
so that [λ](x, y) = (βx, y) =: ζ(x, y). Facts used below, all checked by the
experiment on production values:

- p ≡ 1 (mod 3) and r ≡ 1 (mod 6).
- β²x = −x − βx, because 1 + β + β² = 0.
- U = {±1, ±λ, ±λ²} acts freely on E ∖ {O}, because r is prime. So there are
  N = (r − 1)/6 + 1 classes (log2 N = 253.415037…).

**canon(R).** For R = (x, y) ≠ O, let x* be the least of the integers x, βx and
−x − βx (each fully reduced mod p), and let y* be the even one of y and p − y.
Then canon(R) = (x*, y*) = [σ]R with σ ∈ {±λ^i}. canon is constant on each
class, and distinct classes have distinct x*.

## 2. Algorithm

**Parameters.**

| Name | Value | Meaning |
| --- | --- | --- |
| n | 2^20 | partitions; index(R) = x* mod 2^20 |
| θ | 2^-32 | DP probability; DP(R) ⇔ bits 20..51 of x* are zero |
| W | 2^12 | lockstep walks forming one Montgomery batch |
| w, L | 32, 12 | checkpoint period, cycle-check depth |
| T_max | 2^38 | cap on the distinct-state counter u |
| H_max | 2^40 | hard cap on transitions t per trail |
| D | 2^38 | tail rounds |
| R₁ | 35,319,958,434,881,724,765,397,680,189,542,927 | main rounds, ⌈k/(0.99 W)⌉ with k from §4.2 |
| S | W·(R₁ + D) | slots |
| B | (7/4)·S·(257/256) | unified work budget, in units |

```text
Input Q. Decode and validate; if Q = O output 0.
scalar(): draw a 256-bit word v; if v < r return v; else draw once more;
  if again >= r: ABORT.        (P(abort) <= ((2^256-r)/2^256)^2 < 2^-255)
Table: for j < 2^20: c_j = scalar(), d_j = scalar(), A_j = [c_j]G + [d_j]Q;
  if A_j = O: ABORT.           (one pass, no redraw)
start(): a = scalar(), b = scalar(); if b = 0 ABORT; R0 = [a]G + [b]Q;
  if R0 = O ABORT; state: R = canon(R0), t = 0, e = 0, cp = x*(R).
Transition of one walk (one round):
  j = index(R); if x(R) = x(A_j): ABORT; R = canon(R + A_j); t = t + 1.
  ph = t mod w.
  if ph = 0: cp = x*(R)
  elif ph <= L and cp set and x*(R) = cp:              # detected cycle, length ph
      escape mode for the next ph rounds of this walk:
        ph - 1 rounds re-walk the cycle (same transition rule, no checks, no
        t change), tracking Rmin = the cycle state with least x*;
        1 round computes R = canon(2*Rmin) (batched affine doubling);
      e = e + 1; cp = unset.
  end trail if DP(R)                       -> "DP"
           elif t - w*e > T_max or t > H_max  -> "abandoned"
Search: lockstep rounds over the W walks, all additions/doublings of a round
  sharing one field inversion. Each operation first debits its charge from
  the budget B (§5). If the remaining budget is smaller than the next
  operation's charge, STOP (failure).
  On "DP": insert (x*, a, b, t) into a crit-bit tree keyed by x*. If x* is
  already present for another trail, run collision handling. The walk then
  restarts with start(). On "abandoned": restart with start().
Collision handling (at most 4 pairs; a fifth pair -> ABORT): re-walk both
  trails from their stored (a, b) with the identical rule (checks and escapes
  included), tracking (A, B) with canonical point = [A]G + [B]Q:
     addition:        (A, B) <- sigma*(A + c_j, B + d_j)    mod r
     escape doubling: (A, B) <- sigma*(2*A_min, 2*B_min)    mod r
  stopping at the stored t (<= H_max). If B1 != B2: x = (A2-A1)/(B1-B2) mod r;
  verify [x]G = Q and output x. Otherwise continue.
```

**Every loop is bounded.**

- `scalar` makes at most 2 draws.
- The table makes one pass of n entries.
- `start` makes at most 2 scalar draws and one double-scalar multiplication.
- An escape lasts at most L rounds.
- A trail has at most H_max transitions.
- A crit-bit insert visits at most 256 levels (keys are distinct 256-bit
  values).
- There are at most 4 collision pairs, each re-walking 2 trails of at most
  H_max transitions with at most L + 1 slots per transition.
- The search stops when budget B is exhausted.
- Solve, verify and output are fixed.

**Class consistency.** index, DP, the added constant and canon depend only
on canon(R). A detected repeat compares canonical x*, so it is an exact repeat
of the deterministic class state. The escape point depends only on the cycle's
least element. Hence two walks that reach the same class follow the same
class path afterwards, escapes included, and reach the same DP. Because
canon(2Rmin) = [σ·2]Rmin, the doubling coefficient rule above is correct.

## 3. Correctness of output and the trail counter

**3.1 Output.** Two trails that end at the same DP satisfy
[A1]G + [B1]Q = [A2]G + [B2]Q exactly (all σ factors are tracked). So
(B1 − B2)x ≡ A2 − A1 (mod r). If B1 ≠ B2, the output is x, and it is verified.

**3.2 Why B1 ≠ B2 with probability 1 − 1/r.** A trail's point path depends
only on R0 and the A_j. For a fixed R0, the r pairs (a, b) representing it are
equally likely, because a and b are drawn independently and uniformly (the
capped sampler is exactly uniform when it does not abort). Along the path,
(A, B) is an affine bijection of (a, b). So given both paths, B1 and B2 are
independent and uniform on Z_r, and P(B1 = B2) = 1/r.

**3.3 Lemma (counter).** Consider a trail with no *intra-trail coincidence* (a
non-fruitless return to one of its own earlier states), no fruitless cycle of
length > L and no escape loop. After t transitions and e escapes, the trail
has visited at least u = t − w·e distinct states.

*Proof.* Repeats arise only inside a fruitless cycle before it is detected.
Suppose the trail enters a cycle of length ℓ ≤ L at transition τ. The first
checkpoint c ≥ τ satisfies c − τ ≤ w − 1 (the checkpoint is set at every
t ≡ 0 mod w). Detection occurs at c + ℓ. Of the transitions τ..c+ℓ, the first
ℓ reach distinct states and the remaining c − τ + 1 ≤ w are repeats. Re-walk
rounds during the escape do not increment t. So each escape contributes at
most w repeats to t, giving t − #distinct ≤ w·e. ∎

The toy experiment checks both inequalities on every trail: 21,130 trails,
0 violations. *Traps* (fruitless cycles longer than L, escape loops, and
intra-trail coincidences) are bounded separately in §4. A trap makes u grow
or makes the trail hit H_max, so the trail is abandoned after at most
13·H_max slots.

## 4. Success probability

A transition is a *fresh visit* if its class was not visited before by any
trail. The *first inter-trail collision* is the first transition that lands on
a class visited earlier by a different trail.

### 4.1 Heuristics

**H1 (collisions).** With random table coefficients and independent uniform
starts, the number K of fresh visits before the first inter-trail collision
satisfies P(K > k) ≤ exp(−k²/(2κ²N)) with κ = 1.02, for k in [2^120, 2^128].
In addition, the two visits involved in that collision (the colliding visit and
the earlier visit it lands on) are each distributed like a uniformly random
fresh visit among those made so far. This is the random-mapping model, in which
the hit class is uniform over visited classes.

*Support.* For a random mapping, κ = 1. The 2% slack covers the O(1/n) effects
of n-adding walks. Brent–Pollard's factor sqrt(n/(n−1)) is 1 + 5·10^-7 at
n = 2^20. Teske found r-adding walks with r ≥ 16 close to random. The
negation and automorphism variants (Duursma–Gaudry–Morain;
Bos–Kleinjung–Lenstra; Bernstein–Lange–Schwabe) behave the same once
fruitless cycles are handled. The toy CDF (§7) matches at four quantiles.

**H2 (DPs on distinct states).**

- (a) For any m distinct states visited along a walk, the probability that none
  is a DP is ≤ (1 − θ)^m ≤ e^{−θm}.
- (b) Each transition lands on a DP with probability ≤ θ(1 + 2^-10).

DP bits 20..51 are disjoint from the index bits 0..19. H2 is never applied to
repeated states.

**H3 (fruitless cycles; per-transition expectations only).** For every
transition:

| Event at that transition | Probability bound | Heuristic prediction |
| --- | --- | --- |
| enters a fruitless cycle of length 2..12 | ρ_det ≤ 2^-21 | 1/(6n) + O(n^-2) = 2^-22.58 |
| enters a fruitless cycle of length > 12 | ρ_undet ≤ 2^-64 | O(n^-6) ≈ 2^-120 |

For each escape, a *repeating escape pattern* (the escape path re-enters the
same cycle) occurs with probability ρ_loop ≤ 2^-64. Algebraically this needs
2·R_min + A_j = u·R_k for a cycle element R_k, which happens with probability
O(n/r).

H3 is only used through expectations of counts, by linearity of expectation.
No independence between cycle events is assumed. The toy measures 2-cycle
rates at n = 16, 64, 256 and 1024 within 0.78–1.20 × 1/(6n), and longer
cycles decreasing with n.

### 4.2 Collision event G1

Let k = ⌈κ·sqrt(2 ln(5/3)·N)⌉ = 143,223,844,251,782,789,192,678,209,075,804,149,820
(log2 126.751539). Under H1, P(K ≤ k) ≥ 1 − 3/5 = 0.40.

### 4.3 Enough fresh visits (G2)

Over the first W·R₁ slots (main phase), fresh visits ≥ slots − waste. Waste
consists of the following:

| Waste source | Slots per event |
| --- | --- |
| detected cycle: repeats (≤ w, Lemma 3.3) + escape rounds (≤ L) | ≤ 44 |
| undetected fruitless cycle (the trail spins until u > T_max) | ≤ 2^38 + 2^12 |
| escape loop (until H_max) | ≤ 14·2^40 |

So E[waste per slot] ≤ 44ρ_det + (2^38 + 2^12)ρ_undet + 14·2^40·ρ_loop
= 2.18·10^-5. Markov's inequality gives P(waste > 1% of main-phase slots)
≤ 2.18·10^-3. Since 0.99·W·R₁ ≥ k, G2 holds except with probability
≤ 0.00219.

### 4.4 Detection (G4)

Let c be the first inter-trail collision, between trail τ₂ (colliding) and
trail τ₁ (owner of the earlier visit). Call a trail *clean* if it has no trap.

| Failure mode | Bound |
| --- | --- |
| (a) a visit at counter u > 2^37 | 8.4·10^-11 |
| (b) a visit in a trail with t > 2^39 | 1.59·10^-3 |
| (c) a visit in a trail containing a trap | 3.1·10^-6 |
| (d) no DP within 2^37 distinct states from c | e^-32 |
| (e) a trap on the common path from c | 3.0·10^-8 |
| (f) the common path needs more than D rounds | 4.2·10^-5 |
| **total** | **1.63·10^-3** |

Derivations:

- **(a)** By the Lemma and H2(a), a clean trail reaches u = 2^37 without a DP
  with probability ≤ e^-32. The expected number of trails is
  ≤ θ(1 + 2^-10)·S + W, and each holds ≤ 13·H_max slots. So the expected
  fraction of fresh visits lying in such positions is ≤ 2^-32·e^-32·13·2^40,
  counted twice for the two visits (H1).
- **(b)** Since u ≤ T_max = 2^38, t > 2^39 forces w·e > 2^38, i.e.
  e > 2^33 escapes. By H3, E[#escapes] ≤ ρ_det·S, so at most ρ_det·S/2^33
  trails qualify, each holding ≤ 13·2^40 slots. That gives a visit fraction
  ≤ 2^-21·13·2^40/2^33, counted twice.
- **(c)** The expected number of traps is ≤ (ρ_undet + ρ_loop)·S, each
  spoiling one trail of ≤ 13·2^40 slots. That gives a visit fraction ≤ 3.1·10^-6
  for both visits; intra-trail coincidences add ≤ 2^-70 under H1.
- **(d)** If none of (a)–(c) occurs, both trails are clean at c with u ≤ 2^37
  and t ≤ 2^39. From c both follow the same class path. It reaches a DP within
  2^37 distinct states except with probability ≤ e^-32 (H2(a)).
- **(e)** The expected number of traps among ≤ 2^38 transitions on that path is
  ≤ 2^38(ρ_undet + ρ_loop).
- **(f)** That path needs at most 2^37 + 44·e rounds, where e counts its
  escapes. Because E[e] ≤ 2^38·ρ_det, P(44e > 2^37) ≤ 4.2·10^-5.

When (a)–(f) all fail to occur, each trail reaches the DP with u ≤ 2^37 + 2^37
= T_max and t ≤ 2^39 + 2^37 + 44e ≤ 2^39 + 2^38 < H_max. So neither trail is
abandoned. Both reach the common DP within
D = 2^38 rounds after c. Since c lies within the first R₁ rounds, detection
happens before round R₁ + D. Whichever trail arrives second finds the other's
record, and §3.1 then yields x with probability 1 − 1/r.

### 4.5 Budget not exhausted (G3) and miscellaneous events

**Budget.** Beyond (7/4)·S, the budget covers:

- escape doublings: +1.25 units each over a slot;
- trail ends: 2^12 per start plus ≤ 5 per crit-bit insert.

The expected overhead is ≤ S·(1.25ρ_det + (2^12 + 5)·θ(1 + 2^-10)) + W·4101.
The allowance is (7/4)·S/256. Markov's inequality gives P(overrun) ≤ 2.27·10^-4.

**Miscellaneous** (total ≤ 2^-60):

- sampler aborts: ≤ (2n + 2·#starts)·2^-255;
- identity table entries or starts: ≤ (n + #starts)/r;
- exceptional additions x(R) = x(A_j): ≤ 2/r per transition;
- B1 = B2: 1/r per collision;
- a fifth collision pair: ≤ r^-4.

### 4.6 Total

P(success) ≥ 0.40 − 0.00219 − 0.00163 − 0.000227 − 2^-60 ≥ **0.3959 ≥ 0.39**.
This holds over the uniform challenge and fresh coins, conditional on H1–H3
(the bound is the same for every Q).

## 5. Cost

**Units.** The unit is one reference operation: a batched incomplete affine
secp256k1 addition, 6M with S = M and A = 0. Other work costs its scalar
AArch64 instruction count divided by C = 1000. Field elements use Bitcoin Core
`field_5x52`, measured at 179 instructions per multiplication.

**Reference part of a transition (1 unit).** The 2^12 walks of a round form one
Montgomery batch. Per walk:

- 3M batch amortisation: the forward prefix product, plus 2M in the backward
  pass to get 1/(x(A_j) − x);
- 3M formula: λ = (y(A_j) − y)·inv, λ², and λ(x − x₃);
- the formula's field additions and subtractions are free (A = 0).

**Non-reference instructions per transition (cap 750):**

| Item | Instr. |
| --- | ---: |
| Batch inversion amortised (≤ 270 field mults ≈ 48.3k + zero test of the batch product ≤ 64k per round / 4096) | 16 |
| Data movement for both batch passes (≈ 62 limb loads/stores + pointer arithmetic) | 96 |
| Four `fe_normalize` (x₃, y₃, βx₃, β²x₃), ≈ 50 each | 256 |
| βx₃ (one field multiplication, 179 measured incl. call/loop) | 200 |
| β²x₃ = −x₃ − βx₃ (`fe_add` + `fe_negate`) | 16 |
| Least of three 5-limb integers (2 branchless compares + selects) | 48 |
| y parity test, p − y by 5-limb borrow subtraction, select | 32 |
| Index (20-bit mask), table address, DP test (one `tst` with a 32-bit contiguous mask on limb 0) | 12 |
| t increment, u = t − 32e test, H_max test | 8 |
| Checkpoint store (1/32) and ≤ 12 five-limb compares per 32 transitions | 8 |
| Phase counter t mod w | 4 |
| Loop control and budget counter | 16 |
| **Itemised total** | **712** |

So an ordinary or re-walk slot costs 1 + 0.75 = **7/4 units**.

**Budget charges per operation** (debited from B before execution):

| Operation | Charge (units) |
| --- | --- |
| ordinary or re-walk slot | 7/4 |
| doubling slot (batched affine doubling ≈ 7M + the same overhead) | 3 |
| trail start: scalar draws + Shamir double-and-add in Jacobian coordinates: 256 doublings ≤ 2,000 instr. + ≤ 256 mixed additions ≤ 3,000 instr. + one inversion ≤ 64k ≈ 1.35M instr. | 2^12 |
| crit-bit insert: ≤ 256 levels × ≤ 16 instr. + record write | 5 |

**Total (worst case).**

| Component | Units |
| --- | ---: |
| search budget B = (7/4)·W·(R₁ + D)·(257/256) | 2^127.579018 |
| maximum overrun of the last operation (≤ one start + insert) | 2^12 + 5 |
| collision handling: ≤ 4 pairs × 2 trails × H_max transitions × ≤ 13 slots × ≤ 128 units (unbatched: inversion ≤ 64k, plus formula, canonicalisation, cycle checks, two mod-r multiplications and two mod-r additions) | 2^54 |
| table: 2^20 points [c_j]G + [d_j]Q, each ≤ 2^12 | 2^32 |
| setup (decoding/validation, β, λ, constants) | 2^20 |
| solve, verification and output | 2^13 |

log2 T = 127.5790183426215078…. The submitted bound is
**127579019/1000000 = 127.579019 ≥ log2 T** (margin 6.6·10^-7 bits). This bound
holds for every execution, including aborts and failures: there is no
unbounded loop, and the search stops at B. Preprocessing is log2(2^32 + 2^20)
= 32.000353, included in T.

## 6. Memory and advice

**Records and tree.** A DP record is 112 bytes: x* (32 B), a and b (32 B
each), t (8 B) and padding (8 B). Each crit-bit internal node is 24 bytes. That
is ≤ 136 bytes per stored trail.

**Worst case.** Every trail start debits 2^12 units, so there are at most
B/2^12 + W ≈ 2^115.58 stored trails. Adding the A_j table with coefficients
(2^20 × 128 B), walk state (W × 512 B) and 1 MiB for code, constants and
stacks, peak memory is ≤ 2^122.67 bytes (claimed ≤ 2^123).

**Expected.** About θ(1 + 2^-10)·S records, ≈ 2^101.9 bytes.

**Advice.** None: everything is computed during the charged run from the public
profile and the input.

## 7. Evidence (experiment.py, stdlib only)

- **Certificate.** Recomputes k, R₁, S, B, all components, log2 T, the claim
  check, preprocessing, worst-case and expected memory, and every
  failure-budget term of §4 from the stated rates.
- **Production algebra (real secp256k1).** Checks β, λ, [λ]G = (βx_G, y_G),
  β²x = −x − βx, the six class members, canon invariance, canon(R) = [σ]R,
  and coefficient tracking through 24 transitions and a doubling escape.
  Reports the per-draw rejection probability ≈ 2^-127.65.
- **Toy run of the complete v2 algorithm.** Curve y² = x³ + 7 over
  p = 191402479, prime r = 191423413, N ≈ 2^24.93; n = 1024, θ = 2^-5, 8 walks,
  w = 8, L = 6, T_max = 2048, H_max = 8192. Reports solve rate and verified
  outputs, the first-collision CDF against 1 − exp(−k²/2N), cycle events,
  abandonments, and the Lemma 3.3 inequalities on every trail.
- **Cycle-rate scaling.** Walks are restarted every 1024 slots (far below
  sqrt(N), so a toy walk never closes its own rho cycle) at n = 16, 64, 256 and
  1024. The output compares 2-cycle rates with 1/(6n) and lists longer cycles.
- **What the toy omits.** It does not batch (the class path is identical;
  batching only changes cost). It uses a 64-draw sampler cap because its 28-bit
  r rejects ≈ 29% of draws; the production cap of 2 rejects ≈ 2^-127.65 per
  draw. It does not implement the global budget. It does not validate
  production costs or the production-scale extrapolation of H1–H3.

## 8. Limitations

- H1–H3 are standard heuristics, extrapolated from the literature and from
  toy-scale measurements. Several failure terms use Markov's inequality on
  their expectations, which is crude but needs no independence assumption.
- The instruction ledger is an itemised analytic bound with margin, not a
  measured kernel.
- The memory is astronomical and the attack is impractical. This is a
  generic-algorithm accounting claim, not a weakness of secp256k1.

References (context only; the construction is fully given above):
Pollard 1978; van Oorschot–Wiener, J. Cryptology 1999; Duursma–Gaudry–Morain,
ASIACRYPT 1999; Gallant–Lambert–Vanstone, CRYPTO 2001; Teske, Math. Comp. 2001;
Bos–Kleinjung–Lenstra, ANTS 2010; Bernstein–Lange–Schwabe, PKC 2011.
