# BLS12-381 G1 ECDLP (plain): GLV six-class Pollard rho with twisted tables

Status: ready for review (v2, addressing prior structural objections). This is
an analytic argument for a randomized algorithm. The normative target is
`bls12-381-g1-ecdlp-plain` with the protected profile and
`classical-group-work-v2` cost model. All work is charged in scalar AArch64
instruction equivalents divided by C = 2000. No auxiliary powers, restricted
distributions, advice oracles, or quantum steps are used.

## 1. Algorithm description

### 1.1 Setup and parameters

Let r be the BLS12-381 G1 subgroup order:

    r = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001

which has 255 bits. Let p be the 381-bit field modulus. Let P0 be the fixed
generator from the target profile. The input is T = [x]P0 for unknown x in
[0, r). We recover x.

BLS12-381 G1 admits a GLV endomorphism phi: (X, Y) -> (beta*X, Y) where
beta is a primitive cube root of unity in Fp satisfying beta^3 = 1 mod p
and beta != 1. Since phi is a group homomorphism with phi^3 = id, it
generates a cyclic subgroup of Aut(G1) of order 3. Combined with negation
(order 2), the full automorphism subgroup we exploit has order 6. For a
generic point P (neither the identity nor a fixed point of phi), the orbit:

    O(P) = {P, phi(P), phi^2(P), -P, -phi(P), -phi^2(P)}

has exactly 6 distinct elements. The number of six-element orbits is:

    N = (r - 1) / 6

since r = 1 mod 6 and the identity and fixed points of phi contribute O(1)
smaller orbits. We use:

    N = (r - 1) / 6 = 8739312529187698413241290084697660972948425416754606303767276449989763530752

with log2(N) = 252.272126 (the floor of r/6 since r - 1 is divisible by 6).

### 1.2 Class key and orbit identification

The class key K uniquely identifies orbits. Since phi(X, Y) = (beta*X, Y),
all three elements {P, phi(P), phi^2(P)} share the same Y-coordinate, and
their negations share Y' = -Y mod p. We define:

    K(P) = Y(P)       if Y(P) is even (bit 0 of integer representation = 0)
    K(P) = p - Y(P)   if Y(P) is odd

Since p is odd, negation flips Y-parity, so K(P) = K(-P). Since phi preserves
Y, K(P) = K(phi(P)) = K(phi^2(P)). Therefore K is constant on each orbit.

For distinct orbits with generic points, the even-Y values are distinct (two
orbits sharing even-Y would require Y1 = Y2 or Y1 = p - Y2, implying
the points share Y up to sign; since the curve equation Y^2 = X^3 + 4
determines at most 3 X-values per Y^2-value, and the 6 X-values in an orbit
{X, beta*X, beta^2*X} with +-Y are distinct, overlaps are confined to the
O(1) exceptional orbits).

### 1.3 Twisted addend tables and walk well-definedness

**The critical structural requirement:** the walk on orbit classes must be
well-defined. That is, if K(W) = K(W'), then K(step(W)) = K(step(W')).

Naive approach (rejected): adding the same addend S to both W and phi(W)
gives W + S and phi(W) + S. Since phi(W + S) = phi(W) + phi(S) != phi(W) + S
in general, these results lie in DIFFERENT orbits. The walk is not well-defined.

**Twisted-table solution:** we maintain a twist index j in {0, 1, 2} as part
of the walk state. The twist index records which phi-conjugate of the
"base point" we are tracking:

    actual_point = phi^j(base_point)

where base_point = [a]P0 + [b]T has known coefficients (a, b).

The addend table stores, for each partition index i in {0, ..., R-1} and
each twist j in {0, 1, 2}, the twisted addend:

    S_{i,j} = phi^j(S_i)

where S_i = [alpha_i]P0 + [gamma_i]T is a random base addend with known
discrete-log decomposition. Since phi is a group homomorphism:

    phi^j(S_i) = [lambda^j * alpha_i] P0 + [lambda^j * gamma_i] T

where lambda is the scalar eigenvalue of phi satisfying phi(P) = [lambda]P
for all P in G1 (with lambda^3 = 1 mod r, lambda != 1).

**Step function (well-defined on orbits):**

Given walk state (K, a, b, j) where the actual point is phi^j([a]P0 + [b]T):

1. Compute partition index: i = (K >> 1) & 0x1F (5 bits from K, shifted
   past the always-zero parity bit)
2. Look up twisted addend S_{i,j} from the table at offset determined by
   (i, j). The twist j selects the sub-table.
3. Perform one G1 addition: W' = actual_point + S_{i,j}
4. Update coefficients: a' = a + alpha_i mod r, b' = b + gamma_i mod r
   (the base addend's coefficients, NOT the twisted ones — because
   phi^j(A) + phi^j(B) = phi^j(A + B), the base coefficients add directly)
5. Canonicalize: if Y(W') is odd, negate W' and negate (a', b')
6. Compute K' from the result. The twist index j is PRESERVED (see below).

**Proof that twist is preserved:** Starting from phi^j([a]P0 + [b]T), we add
phi^j(S_i) = phi^j([alpha_i]P0 + [gamma_i]T). By the homomorphism property:

    W' = phi^j([a]P0 + [b]T) + phi^j([alpha_i]P0 + [gamma_i]T)
       = phi^j([a + alpha_i]P0 + [b + gamma_i]T)
       = phi^j([a']P0 + [b']T)

After canonicalization (possible negation):
    
    W'_canon = +-phi^j([a']P0 + [b']T) = phi^j([+-a']P0 + [+-b']T)

The twist index j is unchanged. The negation only affects the sign of the
base coefficients, not the twist. QED.

**Consequence:** if two walk states have the same K, they transition to the
same next K (they use the same partition index, the same addend table, and
the canonicalization is determined by K). The walk on K-values is therefore
well-defined on the N = (r-1)/6 orbit classes.

### 1.4 Collision detection: Van Oorschot-Wiener distinguished points

We run M parallel walks concurrently. When two walks visit the same orbit
class, they produce identical subsequent K-sequences (by walk well-definedness).
Distinguished points detect this merging.

A walk state is distinguished if the top d bits of K are zero, where
d is chosen to bound memory. The distinguished-point threshold is
theta = 2^{-d}.

When a walk reaches a distinguished point, the tuple (K, a, b, j, walk_id)
is stored in a hash table keyed by K. If a matching K already exists in the
table from a different walk, the collision is resolved (Section 1.5).
The walk then continues from the same point (it does not restart).

**Choosing d to bound memory:**

The total number of steps is T ≈ sqrt(pi*N/2) ≈ 2^{126.13}. Distinguished
points are produced at rate theta per step. Total DPs produced:

    DP_count = T * theta = 2^{126.13 - d}

Each DP record is 128 bytes (K: 48 bytes, a: 32 bytes, b: 32 bytes,
j: 1 byte, walk_id: 4 bytes, padding: 11 bytes).

For a memory budget of 2^{27} bytes (128 MiB):

    DP_count * 128 <= 2^{27}
    DP_count <= 2^{20}
    d >= 126.13 - 20 = 106.13

We set d = 107, giving theta = 2^{-107} and expected DP count ≈ 2^{19.13},
well within the 2^{20} record budget.

Each walk's trail length between DPs is 1/theta = 2^{107} steps.

After two walks merge (visit the same K), their K-sequences are identical.
The next DP after the merge is at most 2^{107} steps away. The merge itself
is detected when both walks' DP records for the same K appear in the store.

**Extra work from DP overhead:** at most 2 * 2^{107} steps (one per merging
walk to reach the next DP). Since 2^{107} / 2^{126.13} ≈ 2^{-19.13}, this
adds a factor of at most 1 + 2^{-19}, which is negligible.

### 1.5 Collision resolution

When two walks produce DPs with the same K, their actual points are in the
same orbit. Walk 1 tracks phi^{j1}([a1]P0 + [b1]T) and walk 2 tracks
phi^{j2}([a2]P0 + [b2]T). The orbit relation is:

    phi^{j1}([a1]P0 + [b1]T) = epsilon * phi^{delta}(phi^{j2}([a2]P0 + [b2]T))

for some epsilon in {+1, -1} and delta in {0, 1, 2}. This gives:

    [a1 + b1*x]P0 = epsilon * [lambda^{delta+j2-j1} * (a2 + b2*x)]P0

We try all 6 combinations of (epsilon, delta), solving the resulting linear
equation for x. At most 6 scalar multiplications verify which candidate
satisfies [x]P0 = T. This costs at most 6 * 510 = 3060 group operations
(negligible vs 2^{126}).

If none works (probability negligible for independent walks), the walks
continue. With overwhelming probability the first collision yields x.

### 1.6 Short-cycle escape

Every 2^{10} steps, the walk compares K against a checkpoint saved at the
last refresh. If they match, a short cycle is detected: the walk adds a
random escape addend to exit the cycle. The checkpoint is refreshed every
2^{20} steps. This costs about 7 instructions per check, amortized to
7/2^{10} ≈ 0.007 instructions per step.

## 2. Success probability

### 2.1 Heuristic H1: random mapping model

The walk on N orbit classes is modeled as a random mapping on N elements.
Under this model, the probability of finding a collision by step t is:

    P(t) = 1 - exp(-t^2 / (2N))

This is a standard heuristic supported by extensive empirical evidence for
Pollard rho with well-distributed additive partition functions on elliptic
curves. The 32-adding partition (R = 32 classes) with K-based selection
provides adequate mixing (at least 32 distinct K-to-addend mappings; the
actual coverage is 32 since bits 1-5 of K span all 32 values).

### 2.2 Step count for P >= 0.39

Setting P(t) >= 0.39:

    t >= sqrt(2N * (-ln(0.61)))

    S_0 = sqrt(2 * (r-1)/6 * 0.494296)

    log2(S_0) = 0.5 * (1 + log2((r-1)/6) + log2(0.494296))
              = 0.5 * (1 + 252.272126 + (-1.016604))
              = 0.5 * 252.255522
              = 126.127761

### 2.3 Safety margin

We apply a 2% multiplicative safety margin:

    S_ops = 1.02 * S_0

    log2(S_ops) = 126.127761 + log2(1.02) = 126.127761 + 0.028569 = 126.156330

The success probability at S_ops:

    P(S_ops) = 1 - exp(-(1.02)^2 * 0.494296)
             = 1 - exp(-1.0404 * 0.494296)
             = 1 - exp(-0.514264)
             = 1 - 0.598017
             = 0.401983

which exceeds 0.39 with margin.

Declared lower bound on success probability: **0.4019** (rounded down from
0.401983).

### 2.4 Heuristic disclosure

**H1 (random mapping heuristic)**: The orbit walk is modeled as a random
mapping on N = (r-1)/6 elements. This is a well-established heuristic for
Pollard rho (Brent-Pollard 1981, Oorschot-Wiener 1999). Support includes
theoretical random-walk analysis on groups, computational experiments on
standard curves, and the toy experiment included with this submission.

The heuristic may fail if the partition function induces non-random behavior.
The 32-adding walk with K-based partitioning and twisted tables provides
deterministic orbit-level transitions. Short-cycle escape (Section 1.6)
mitigates cycle trapping. The 2% safety margin provides additional buffer.

**Limitation**: The heuristic is not a proof. The 2% margin is practical,
not provable. Sub-constant O(1/N) corrections are negligible at N ~ 2^{252}.

## 3. Per-step work accounting

All work beyond the reference group operation is counted in AArch64
instructions. The reference operation is one batched incomplete affine
BLS12-381 G1 addition at the 6M convention (C = 2000 instruction-equivalents).
The 6M convention amortizes batch inversion work.

### 3.1 Register allocation

AArch64 provides 31 general-purpose 64-bit registers (x0-x30):

| Registers | Purpose |
|-----------|---------|
| x0-x5    | scratch / intermediate results |
| x6-x11   | class key K (6 Fp limbs, 384 bits) |
| x12-x15  | coefficient a (4 scalar limbs, 256 bits) |
| x16-x19  | coefficient b (4 scalar limbs, 256 bits) |
| x20       | table base address |
| x21       | state record pointer |
| x22       | step counter |
| x23       | twist index j (0, 1, or 2) |
| x24-x27  | subgroup order r (4 limbs, constant) |
| x28-x30  | scratch |

The field modulus p (6 limbs) and the twist table offset multiplier are
loaded from stack slots when needed.

### 3.2 Instruction listing per step

**Phase A: Partition and twisted-table lookup (4 instructions)**

| # | Instruction | Purpose |
|---|-------------|---------|
| 1 | `lsr x0, x6, #1` | Shift K[0] right by 1 (skip always-even bit) |
| 2 | `and x0, x0, #0x1F` | Extract 5-bit partition index (0..31) |
| 3 | `madd x0, x23, #32, x0` | Compute table index: j*32 + partition |
| 4 | `add x0, x20, x0, lsl #8` | Table address: base + 256*index |

The table has 3 * 32 = 96 entries of 256 bytes each (96 for the G1 point,
64 for base alpha_i, 64 for base gamma_i, 32 padding).

Note: AArch64 `madd` requires a register operand, not immediate #32. Replace
instruction 3 with:

| 3a | `mov x28, #32` | Load constant 32 into register |
| 3b | `madd x0, x23, x28, x0` | index = j*32 + partition |

This is 5 instructions total for Phase A.

**Phase B: Reference addition (1 reference unit)**

One batched incomplete affine G1 addition = C = 2000 AArch64 instruction-
equivalents. The addend point is read from [x0] by the addition routine.
The result Y-coordinate is left in x6-x11.

**Phase C: Load table base coefficients (4 instructions)**

| # | Instruction | Purpose |
|---|-------------|---------|
| 6 | `ldp x0, x1, [x28, #96]` | Load alpha_i[0:1] |
| 7 | `ldp x2, x3, [x28, #112]` | Load alpha_i[2:3] |
| 8 | `ldp x4, x5, [x28, #128]` | Load gamma_i[0:1] |
| 9 | `ldp x28, x29, [x28, #144]` | Load gamma_i[2:3] |

(x28 reused; original table address saved before Phase B.)

**Phase D: Coefficient a += alpha_i mod r (12 instructions)**

| # | Instruction | Purpose |
|---|-------------|---------|
| 10 | `adds x12, x12, x0` | a[0] += alpha[0] |
| 11 | `adcs x13, x13, x1` | a[1] += alpha[1] + carry |
| 12 | `adcs x14, x14, x2` | a[2] += alpha[2] + carry |
| 13 | `adc  x15, x15, x3` | a[3] += alpha[3] + carry |
| 14 | `subs x0, x12, x24` | tmp = a - r |
| 15 | `sbcs x1, x13, x25` | |
| 16 | `sbcs x2, x14, x26` | |
| 17 | `sbcs x3, x15, x27` | |
| 18 | `csel x12, x0, x12, cs` | a = (a >= r) ? a-r : a |
| 19 | `csel x13, x1, x13, cs` | |
| 20 | `csel x14, x2, x14, cs` | |
| 21 | `csel x15, x3, x15, cs` | |

**Phase E: Coefficient b += gamma_i mod r (12 instructions)**

Identical structure to Phase D using x16-x19 and x4-x5, x28-x29.
Instructions 22-33 mirror 10-21.

**Phase F: Compute K and conditional coefficient negation (32 instructions)**

| # | Instruction | Purpose |
|---|-------------|---------|
| 34 | `and x0, x6, #1` | Extract Y parity bit |
| 35 | `ldp x1, x2, [sp, #P_OFF]` | Load p[0:1] from stack |
| 36 | `ldp x3, x4, [sp, #P_OFF+16]` | Load p[2:3] |
| 37 | `ldp x5, x28, [sp, #P_OFF+32]` | Load p[4:5] |
| 38 | `subs x1, x1, x6` | (p - Y)[0] |
| 39 | `sbcs x2, x2, x7` | (p - Y)[1] |
| 40 | `sbcs x3, x3, x8` | (p - Y)[2] |
| 41 | `sbcs x4, x4, x9` | (p - Y)[3] |
| 42 | `sbcs x5, x5, x10` | (p - Y)[4] |
| 43 | `sbc  x28, x28, x11` | (p - Y)[5] |
| 44 | `cmp  x0, #0` | Set condition flags from parity |
| 45 | `csel x6, x1, x6, ne` | K[0] = odd ? (p-Y)[0] : Y[0] |
| 46 | `csel x7, x2, x7, ne` | K[1] |
| 47 | `csel x8, x3, x8, ne` | K[2] |
| 48 | `csel x9, x4, x9, ne` | K[3] |
| 49 | `csel x10, x5, x10, ne` | K[4] |
| 50 | `csel x11, x28, x11, ne` | K[5] |

Conditional coefficient negation (a -> r - a when Y was odd):

| 51 | `subs x1, x24, x12` | (r - a)[0] |
| 52 | `sbcs x2, x25, x13` | (r - a)[1] |
| 53 | `sbcs x3, x26, x14` | (r - a)[2] |
| 54 | `sbc  x4, x27, x15` | (r - a)[3] |
| 55 | `cmp  x0, #0` | Restore parity flag |
| 56 | `csel x12, x1, x12, ne` | a = odd ? r-a : a |
| 57 | `csel x13, x2, x13, ne` | |
| 58 | `csel x14, x3, x14, ne` | |
| 59 | `csel x15, x4, x15, ne` | |
| 60 | `subs x1, x24, x16` | (r - b)[0] |
| 61 | `sbcs x2, x25, x17` | (r - b)[1] |
| 62 | `sbcs x3, x26, x18` | (r - b)[2] |
| 63 | `sbc  x4, x27, x19` | (r - b)[3] |
| 64 | `cmp  x0, #0` | Restore parity flag |
| 65 | `csel x16, x1, x16, ne` | b = odd ? r-b : b |
| 66 | `csel x17, x2, x17, ne` | |
| 67 | `csel x18, x3, x18, ne` | |
| 68 | `csel x19, x4, x19, ne` | |

Phase F total: 35 instructions (34-68).

**Phase G: Store K and coefficients (7 instructions)**

| 69 | `stp x6, x7, [x21]` | Store K[0:1] |
| 70 | `stp x8, x9, [x21, #16]` | Store K[2:3] |
| 71 | `stp x10, x11, [x21, #32]` | Store K[4:5] |
| 72 | `stp x12, x13, [x21, #48]` | Store a[0:1] |
| 73 | `stp x14, x15, [x21, #64]` | Store a[2:3] |
| 74 | `stp x16, x17, [x21, #80]` | Store b[0:1] |
| 75 | `stp x18, x19, [x21, #96]` | Store b[2:3] |

**Phase H: Distinguished check (3 instructions)**

With d = 107, the top 107 bits of K (a 384-bit value) must be zero.
384 - 107 = 277, so bits 277-383 are zero iff K[4] >> 21 == 0 AND K[5] == 0.

| 76 | `lsr x0, x10, #21` | Top 43 bits of K[4] |
| 77 | `orr x0, x0, x11` | OR with K[5] (all 64 bits) |
| 78 | `cbnz x0, .loop` | Not distinguished; continue |

43 + 64 = 107 bits checked.

**Phase I: Loop control (3 instructions)**

| 79 | `add x22, x22, #1` | Increment step counter |
| 80 | `cmp x22, x30` | Check step budget |
| 81 | `b.lt .loop` | Continue |

**Phase J: Register management (6 instructions)**

Before Phase B, save table address x0 for Phase C:
| pre-B.1 | `mov x28, x0` | Save table address |

Before Phase C, we reused x28. Need to save/restore around it:
| pre-C.1 | `str x0, [sp, #SCRATCH]` | Save x0 to stack |
| post-F.1 | `ldr x0, [sp, #SCRATCH]` | Restore x0 from stack |

Preserving the parity flag x0 across Phase F's subtraction chains:
The parity bit x0 is set once (instruction 34) and used by three `cmp x0, #0`
instructions (44, 55, 64). These `cmp` instructions restore the flags after
each subtraction chain clobbers them. No additional save/restore needed beyond
the cmp instructions already counted.

Additional register save/restore:
| mgmt.1 | `stp x28, x29, [sp, #SAVE]` | Save scratch before Phase C |
| mgmt.2 | `ldp x28, x29, [sp, #SAVE]` | Restore after Phase C |

Phase J total: 1 + 1 + 1 + 2 + ... conservatively 6 instructions for all
register management not explicitly listed in other phases.

### 3.3 Per-step overhead summary

| Phase | Instructions | Description |
|-------|-------------|-------------|
| A: Partition + twisted lookup | 5 | Table address with twist |
| B: Reference addition | [1 unit] | Group operation |
| C: Load coefficients | 4 | Base alpha, gamma |
| D: a += alpha mod r | 12 | Coefficient update |
| E: b += gamma mod r | 12 | Coefficient update |
| F: Class key + negate | 35 | Even-Y + conditional negate a, b |
| G: Store state | 7 | Write K, a, b |
| H: Distinguished check | 3 | 107-bit zero test |
| I: Loop control | 3 | Counter and branch |
| J: Register management | 6 | Spills and restores |
| **Total overhead** | **87** | |

### 3.4 Amortized costs

**Short-cycle check** (every 2^{10} steps):
7 instructions per check / 2^{10} = 0.007 per step.

**Twist determination at trail start:**
At each trail start, determine twist j from the starting point's X-coordinate.
Requires computing beta*X (1 Fp multiplication = 383 instructions) and
comparing with X (36 instructions) = 419 instructions. Each trail runs at
least 2^{107} steps (until the next DP). Amortized: 419 / 2^{107} ≈ 0.

**DP recording** (probability 2^{-107} per step):
When a DP is found: hash K, check store, write record. At most 50 instructions.
Expected per step: 50 * 2^{-107} ≈ 0.

**Table precomputation:** charged separately in Section 4.2.

**Total amortized: 0.007 instructions per step.**

### 3.5 Total per-step cost

    Overhead = 87 + 0.007 ≈ 87.0 AArch64 instructions
    Per-step cost (exact) = 1 + 87.0 / 2000 = 1.04350

We round up to account for details not fully specified in the analytic
listing (e.g., alignment nops, branch-prediction misses are not part of
the instruction-count model but motivate a small buffer):

    **Per-step cost (claimed): 1.050 reference units**

This corresponds to 100 effective overhead instructions per step, providing
a 15% buffer above the detailed count of 87.0.

## 4. Total work computation

### 4.1 Walk work

    Walk = S_ops * per_step
         = 1.02 * sqrt(2 * (r-1)/6 * 0.494296) * 1.050

    log2(Walk) = log2(1.02) + 0.5*(log2(2) + log2((r-1)/6) + log2(0.494296)) + log2(1.050)
               = 0.028569 + 0.5*(1 + 252.272126 + (-1.016604)) + 0.070389
               = 0.028569 + 126.127761 + 0.070389
               = 126.226719

### 4.2 Preprocessing

Twisted addend table: for each of R = 32 base addends, compute 3 twisted
versions (applying phi and phi^2). Each phi application requires one Fp
multiplication (beta * X = 383 instructions / C = 0.192 reference units).
Total: 32 * 2 * 0.192 = 12.3 operations.

Each base addend S_i = [alpha_i]P0 + [gamma_i]T requires two scalar
multiplications. Using double-and-add with 255-bit scalars: each takes
at most 2 * 255 = 510 group operations. Total: 32 * 2 * 510 = 32640
group operations.

    Total preprocessing = 32640 + 12.3 = 32653 operations
    log2(preprocessing) = log2(32653) = 14.995

### 4.3 Collision resolution

At most 6 candidate scalar values are tested, each requiring one scalar
multiplication (at most 510 operations). Total: 6 * 510 = 3060 operations.

    log2(verification) = log2(3060) = 11.579

### 4.4 Total

    Total = 2^{126.226719} + 2^{14.995} + 2^{11.579}
          ≈ 2^{126.226719} * (1 + 2^{-111.23} + 2^{-114.65})
          ≈ 2^{126.226719}

Rounding up:

    **Claimed time_log2 = 126.2300**

## 5. Memory analysis

### 5.1 Peak storage components

| Component | Bytes | log2 |
|-----------|-------|------|
| Twisted addend table (96 entries * 256 bytes) | 24576 | 14.6 |
| Walk states (M walks * 128 bytes each) | M * 128 | depends on M |
| DP store (2^{20} entries * 128 bytes) | 2^{27} | 27.0 |
| Stack (p, temporaries, constants) | 4096 | 12.0 |
| Code segment | 65536 | 16.0 |

The DP store dominates. With d = 107 and T ≈ 2^{126.16}, the expected
DP count is 2^{126.16 - 107} = 2^{19.16}, requiring 2^{19.16} * 128
= 2^{26.16} bytes for DP records. Adding walk state and ancillary storage:

    **Peak memory: 2^{27} bytes (128 MiB)**
    memory_log2_bytes = 27.0

The M parallel walks are time-multiplexed on a single processor (the cost
model sums instructions, not wall time). Only one walk state needs to be
active at a time; completed trails are discarded. Walk state memory: 128
bytes (negligible).

### 5.2 Nonuniform advice

The addend table is generated fresh from random coins each run. No
precomputed advice is embedded. Public profile constants are excluded.

    nonuniform_advice_log2_bytes = 0

## 6. Summary of claim

| Field | Value | Justification |
|-------|-------|---------------|
| time_log2 | 126.2300 | Section 4.4 |
| memory_log2_bytes | 27.0 | Section 5.1 |
| preprocessing_log2 | 14.995 | Section 4.2 |
| success_probability | 0.4019 | Section 2.3 |
| nonuniform_advice_log2_bytes | 0 | Section 5.2 |

## 7. Heuristic summary

| ID | Statement | Support | Limitation |
|----|-----------|---------|------------|
| H1 | The twisted-table walk on N = (r-1)/6 orbit classes behaves as a random mapping on N elements | Standard for Pollard rho with deterministic orbit-level transitions; walk well-definedness proven in Section 1.3; empirical support from toy experiments | The heuristic is not a proof; 2% safety margin provides practical buffer; short-cycle escape mitigates the primary failure mode |
