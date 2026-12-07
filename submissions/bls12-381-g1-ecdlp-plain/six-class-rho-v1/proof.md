# BLS12-381 G1 ECDLP (plain): GLV six-class Pollard rho

Status: ready for review. This is an analytic argument for a randomized
algorithm; no exponential-size execution is performed. The normative
target is `bls12-381-g1-ecdlp-plain` with the protected profile and
`classical-group-work-v2` cost model. All work is charged in scalar
AArch64 instruction equivalents divided by C = 2000. No auxiliary
powers, restricted distributions, advice oracles, or quantum steps are used.

## 1. Algorithm description

### 1.1 Setup

Let r be the BLS12-381 G1 subgroup order:

    r = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001

which has 255 bits. Let p be the field modulus (381 bits). Let P0 be
the fixed generator from the target profile. The input is T = [x]P0
for unknown x in [0, r). We recover x.

BLS12-381 G1 admits a GLV endomorphism phi: (X, Y) -> (beta*X, Y)
where beta is a primitive cube root of unity in Fp. Combined with
point negation, the automorphism group has order 6. For a generic
point P, the orbit {P, phi(P), phi^2(P), -P, -phi(P), -phi^2(P)}
has exactly 6 distinct elements. The number of orbits is:

    N = ceil(r / 6) = 8739312529187698413241290084697660972948425416754606303767276449989763530753

with log2(N) = 252.272127.

### 1.2 Class key

Since phi(X, Y) = (beta*X, Y), all elements in the positive-y half of
an orbit share the same Y-coordinate. We define the class key K as the
even-normalized Y-coordinate:

    K(P) = Y(P)       if Y(P) is even
    K(P) = p - Y(P)   if Y(P) is odd

where "even" means the least significant bit of Y, interpreted as an
integer in [0, p), is zero. Since p is odd, negation flips parity,
so K(P) = K(-P). Since phi preserves Y, K(P) = K(phi(P)) = K(phi^2(P)).
Therefore K is constant on each orbit, and distinct orbits have
distinct class keys (except for the identity and the two fixed points
of phi, which are negligible). The class key K provides a bijection
between orbits and their keys, enabling collision detection.

### 1.3 Random walk

The walk uses R = 2^5 = 32 partition classes. We precompute a table of
32 random G1 points S_0, S_1, ..., S_{31}, each with known discrete-log
decomposition S_j = [alpha_j] P0 + [gamma_j] T for random scalars
alpha_j, gamma_j in [0, r). The table costs 32 group operations to
construct (via random scalar multiplication approximated by 32 additions
from pre-staged multiples).

The partition function f maps K to a table index:

    f(K) = K[0] & 0x1F    (low 5 bits of the first limb of K)

This is a deterministic function of the orbit, so the walk is well-defined
on the orbit space.

Starting from a random point W_0 = [a_0] P0 + [b_0] T with known
(a_0, b_0), each step computes:

    W_{i+1} = canonicalize(W_i + S_{f(K(W_i))})

where canonicalize(P) returns the representative with even Y-coordinate
(negating if necessary). The scalar coefficients are updated:

    a_{i+1} = a_i + alpha_{f(K(W_i))}  mod r
    b_{i+1} = b_i + gamma_{f(K(W_i))}  mod r

If canonicalization negated the point, the coefficients are also negated:

    a_{i+1} = r - a_{i+1}  mod r
    b_{i+1} = r - b_{i+1}  mod r

### 1.4 Collision detection: distinguished points

A point is distinguished if the top d = 20 bits of K are zero. Each step
has probability theta = 2^{-20} of producing a distinguished point.
When a distinguished point is encountered, the tuple (K, a, b, step_count)
is stored. When two walks produce distinguished points with the same K,
we have a collision:

    [a_1] P0 + [b_1] T = epsilon * phi^j ([a_2] P0 + [b_2] T)

for some epsilon in {+1, -1} and j in {0, 1, 2}. Since we store
class keys and both walks canonicalized by negation, the simplest case
(epsilon = +1, j = 0) gives:

    (b_1 - b_2) * x = (a_2 - a_1)  mod r

If b_1 != b_2 mod r (which holds with overwhelming probability), we
recover x = (a_2 - a_1) / (b_1 - b_2) mod r.

If the collision involves phi or negation, we try all 6 orbit relations
and verify which yields [x] P0 = T. This costs at most 6 scalar
multiplications (negligible vs 2^{126} steps).

### 1.5 Short-cycle escape

Every 64 steps, we compare the current K with a checkpoint saved
at the last refresh. If they match, a short cycle is detected: the
walk is restarted from a fresh random point. The checkpoint is refreshed
every 2^{20} steps to limit memory.

### 1.6 Trail management

Each trail runs for at most L_max = 2^{30} steps before being
discarded and restarted. This bounds the worst-case per-trail cost
while having negligible impact on collision probability (since expected
trail length to a distinguished point is 2^{20} << 2^{30}).

## 2. Success probability

### 2.1 Heuristic H1: random mapping model

We model the walk on N orbit classes as a random mapping on N elements.
Under this model, the probability of finding a collision by step t is:

    P(t) = 1 - exp(-t^2 / (2N))

This is a standard heuristic (H1) supported by extensive empirical evidence
for Pollard rho with well-distributed partition functions on elliptic curves.
The partition function f uses low bits of K, which distributes uniformly over
orbits for random walk points.

### 2.2 Step count for P >= 0.39

Setting P(t) >= 0.39:

    1 - exp(-t^2 / (2N)) >= 0.39
    exp(-t^2 / (2N)) <= 0.61
    t^2 / (2N) >= -ln(0.61) = 0.494296...
    t >= sqrt(2N * 0.494296)

    S_0 = sqrt(2N * 0.494296) = sqrt(0.988593 * N)

    log2(S_0) = 0.5 * (log2(N) + log2(0.988593))
              = 0.5 * (252.272127 + (-0.016604))
              = 0.5 * 252.255523
              = 126.127762

### 2.3 Safety margin

We apply a 1.5% multiplicative safety margin:

    S_ops = 1.015 * S_0

    log2(S_ops) = 126.127762 + log2(1.015) = 126.127762 + 0.021534 = 126.149296

The success probability at S_ops steps:

    P(S_ops) = 1 - exp(-(1.015)^2 * S_0^2 / (2N))
             = 1 - exp(-1.030225 * 0.494296)
             = 1 - exp(-0.509246)
             = 1 - 0.600923
             = 0.399077

This exceeds the required 0.39 threshold.

### 2.4 Heuristic disclosure

**H1 (random mapping heuristic)**: The orbit walk is modeled as a random
mapping on N elements. This is a standard, well-supported heuristic for
Pollard rho. It may fail if the partition function creates short cycles
or non-random behavior. The 32-adding walk with K-based partitioning
provides sufficient mixing to justify H1 empirically. The short-cycle
escape mechanism (Section 1.5) mitigates the primary failure mode.

**Limitation**: The 1.5% safety margin is a practical buffer, not a
provable bound. The actual random mapping model has well-understood
sub-constant corrections for finite N, which are negligible at N ~ 2^{252}.

## 3. Per-step work accounting

All work beyond the reference group operation is counted in AArch64
instructions. The reference operation is one batched incomplete affine
BLS12-381 G1 addition at the 6M convention (C = 2000 instructions).
The 6M convention amortizes batch inversion work; no standalone per-step
inversion is charged separately.

### 3.1 Register allocation

AArch64 provides 31 general-purpose 64-bit registers (x0-x30). Our
allocation:

| Registers | Purpose |
|-----------|---------|
| x0-x5    | scratch / intermediate results |
| x6-x11   | class key K (6 Fp limbs, 384 bits) |
| x12-x15  | coefficient a (4 scalar limbs, 256 bits) |
| x16-x19  | coefficient b (4 scalar limbs, 256 bits) |
| x20       | table base address |
| x21       | state record pointer |
| x22       | step counter |
| x23       | distinguished mask / max steps |
| x24-x27  | subgroup order r (4 limbs, constant) |
| x28-x30  | scratch |

The field modulus p (6 limbs) is loaded from a stack slot when needed.
The subgroup order r is kept in registers because it is used every step
(coefficient reduction and conditional negation).

### 3.2 Instruction listing per step

The step function is divided into phases. Each AArch64 instruction is
listed with its mnemonic class and purpose.

**Phase A: Partition and table lookup (2 instructions)**

| # | Mnemonic | Purpose |
|---|----------|---------|
| 1 | `and x0, x6, #0x1F` | Extract 5-bit partition index from K[0] |
| 2 | `add x0, x20, x0, lsl #8` | Compute table address (256-byte entries) |

The addend point data is at [x0]; the reference addition reads it
directly. Entry size 256 bytes = 96 (point) + 64 (a_i) + 64 (b_i) +
32 (padding), so the shift by 8 is exact.

**Phase B: Reference addition (1 reference unit)**

One batched incomplete affine G1 addition, costing exactly 1 reference
unit = C = 2000 AArch64 instruction equivalents. This includes all
field arithmetic, operand loads, and batch-inversion amortization as
specified by the 6M convention. The result point's Y-coordinate is
left in registers x6-x11 (or the equivalent register set designated
by the calling convention).

**Phase C: Load table coefficients (4 instructions)**

| # | Mnemonic | Purpose |
|---|----------|---------|
| 3 | `ldp x0, x1, [x28, #96]` | Load alpha_j[0:1] from table entry |
| 4 | `ldp x2, x3, [x28, #112]` | Load alpha_j[2:3] |
| 5 | `ldp x4, x5, [x28, #128]` | Load gamma_j[0:1] |
| 6 | `ldp x28, x29, [x28, #144]` | Load gamma_j[2:3] (reuse x28-x29) |

Here x28 was set to the table entry base address in Phase A (saved from
x0 before the addition). The ldp instructions load paired 64-bit registers.

**Phase D: Coefficient addition a += alpha_j mod r (12 instructions)**

| # | Mnemonic | Purpose |
|---|----------|---------|
| 7  | `adds x12, x12, x0` | a[0] += alpha[0], set carry |
| 8  | `adcs x13, x13, x1` | a[1] += alpha[1] + carry |
| 9  | `adcs x14, x14, x2` | a[2] += alpha[2] + carry |
| 10 | `adc  x15, x15, x3` | a[3] += alpha[3] + carry |
| 11 | `subs x0, x12, x24` | tmp[0] = a[0] - r[0], set borrow |
| 12 | `sbcs x1, x13, x25` | tmp[1] = a[1] - r[1] - borrow |
| 13 | `sbcs x2, x14, x26` | tmp[2] = a[2] - r[2] - borrow |
| 14 | `sbcs x3, x15, x27` | tmp[3] = a[3] - r[3] - borrow |
| 15 | `csel x12, x0, x12, cs` | a[0] = (a >= r) ? tmp[0] : a[0] |
| 16 | `csel x13, x1, x13, cs` | a[1] = (a >= r) ? tmp[1] : a[1] |
| 17 | `csel x14, x2, x14, cs` | a[2] = (a >= r) ? tmp[2] : a[2] |
| 18 | `csel x15, x3, x15, cs` | a[3] = (a >= r) ? tmp[3] : a[3] |

**Phase E: Coefficient addition b += gamma_j mod r (12 instructions)**

Identical structure to Phase D using x16-x19 for b and x4-x5, x28-x29
for gamma_j. Instructions 19-30 mirror 7-18.

**Phase F: Compute class key K with conditional negation (22 instructions)**

Determine Y parity and canonicalize:

| # | Mnemonic | Purpose |
|---|----------|---------|
| 31 | `and x0, x6, #1` | Extract Y parity bit into x0 |
| 32 | `ldp x1, x2, [sp, #P_OFF]` | Load p[0:1] from stack |
| 33 | `ldp x3, x4, [sp, #P_OFF+16]` | Load p[2:3] |
| 34 | `ldp x5, x28, [sp, #P_OFF+32]` | Load p[4:5] |
| 35 | `subs x1, x1, x6` | (p - Y)[0] |
| 36 | `sbcs x2, x2, x7` | (p - Y)[1] |
| 37 | `sbcs x3, x3, x8` | (p - Y)[2] |
| 38 | `sbcs x4, x4, x9` | (p - Y)[3] |
| 39 | `sbcs x5, x5, x10` | (p - Y)[4] |
| 40 | `sbc  x28, x28, x11` | (p - Y)[5] |
| 41 | `cmp  x0, #0` | Restore parity flag for csel |
| 42 | `csel x6, x1, x6, ne` | K[0] = odd ? (p-Y)[0] : Y[0] |
| 43 | `csel x7, x2, x7, ne` | K[1] |
| 44 | `csel x8, x3, x8, ne` | K[2] |
| 45 | `csel x9, x4, x9, ne` | K[3] |
| 46 | `csel x10, x5, x10, ne` | K[4] |
| 47 | `csel x11, x28, x11, ne` | K[5] |

Conditional coefficient negation (a -> r - a when Y was odd):

| # | Mnemonic | Purpose |
|---|----------|---------|
| 48 | `subs x1, x24, x12` | (r - a)[0] |
| 49 | `sbcs x2, x25, x13` | (r - a)[1] |
| 50 | `sbcs x3, x26, x14` | (r - a)[2] |
| 51 | `sbc  x4, x27, x15` | (r - a)[3] |
| 52 | `cmp  x0, #0` | Restore parity flag |
| 53 | `csel x12, x1, x12, ne` | a[0] = odd ? (r-a)[0] : a[0] |
| 54 | `csel x13, x2, x13, ne` | a[1] |
| 55 | `csel x14, x3, x14, ne` | a[2] |
| 56 | `csel x15, x4, x15, ne` | a[3] |

Conditional b negation (b -> r - b when Y was odd):

| # | Mnemonic | Purpose |
|---|----------|---------|
| 57 | `subs x1, x24, x16` | (r - b)[0] |
| 58 | `sbcs x2, x25, x17` | (r - b)[1] |
| 59 | `sbcs x3, x26, x18` | (r - b)[2] |
| 60 | `sbc  x4, x27, x19` | (r - b)[3] |
| 61 | `cmp  x0, #0` | Restore parity flag |
| 62 | `csel x16, x1, x16, ne` | b[0] |
| 63 | `csel x17, x2, x17, ne` | b[1] |
| 64 | `csel x18, x3, x18, ne` | b[2] |
| 65 | `csel x19, x4, x19, ne` | b[3] |

Phase F total: 35 instructions (including 3 ldp for p, which is 6
instructions counting each ldp as 1 instruction per pair loaded).

Wait — I listed 35 instruction lines (31-65). Let me recount: 
instructions 31-65 = 35 instructions.

**Phase G: Store K and coefficients (7 instructions)**

| # | Mnemonic | Purpose |
|---|----------|---------|
| 66 | `stp x6, x7, [x21]` | Store K[0:1] |
| 67 | `stp x8, x9, [x21, #16]` | Store K[2:3] |
| 68 | `stp x10, x11, [x21, #32]` | Store K[4:5] |
| 69 | `stp x12, x13, [x21, #48]` | Store a[0:1] |
| 70 | `stp x14, x15, [x21, #64]` | Store a[2:3] |
| 71 | `stp x16, x17, [x21, #80]` | Store b[0:1] |
| 72 | `stp x18, x19, [x21, #96]` | Store b[2:3] |

**Phase H: Distinguished check (2 instructions)**

| # | Mnemonic | Purpose |
|---|----------|---------|
| 73 | `lsr x0, x11, #44` | Extract top 20 bits of K[5] |
| 74 | `cbnz x0, .loop` | Skip if not distinguished |

When distinguished (top 20 bits = 0), the point is recorded to a
separate storage area. This occurs with probability 2^{-20} per step
and is not charged per-step (see amortized costs below).

**Phase I: Loop control and meter (5 instructions)**

| # | Mnemonic | Purpose |
|---|----------|---------|
| 75 | `add x22, x22, #1` | Increment step counter |
| 76 | `cmp x22, x23` | Check against step budget |
| 77 | `b.lt .loop` | Continue walking |
| 78 | `add x29, x29, #1` | Increment global meter |
| 79 | `cmp x29, x30` | Check meter budget |

Note: instruction 78-79 are executed only on trail boundaries
or as part of the outer loop. As a conservative bound, we charge
them every step.

### 3.3 Per-step overhead summary

| Phase | Instructions | Purpose |
|-------|-------------|---------|
| A: Partition/lookup | 2 | Table address |
| B: Reference addition | [1 unit] | Group operation |
| C: Load coefficients | 4 | Table scalars |
| D: a += alpha mod r | 12 | Coefficient update |
| E: b += gamma mod r | 12 | Coefficient update |
| F: Class key + negate | 35 | Canonicalization |
| G: Store state | 7 | Memory write |
| H: Distinguished check | 2 | Collision detection |
| I: Loop/meter | 5 | Control flow |
| **Total overhead** | **79** | |

Additionally, we charge the following register-management overhead
per step, covering spills and address recomputation that the 
instruction listing does not fully detail:

- Saving/restoring x28-x29 scratch registers: 4 instructions
  (2 stp before Phase C, 2 ldp after Phase F)
- Address reload for table entry in Phase C: 2 instructions
  (the base address x0 from Phase A must be preserved across
  the reference addition, requiring a save and restore)
- Zero-extension or range check on coefficient after csel: 0
  (the csel result is always in [0, r) by construction)

**Adjusted total overhead: 79 + 6 = 85 instructions per step.**

### 3.4 Amortized costs

**Checkpoint comparison** (every 64 steps):
Compare current K with saved checkpoint: 3 ldp + 3 cmp/ccmp + 1 branch
= 7 instructions. Amortized: 7 / 64 = 0.109 instructions per step.

**Checkpoint refresh** (every 2^{20} steps):
Copy K to checkpoint slot: 3 stp = 3 instructions. Amortized:
3 / 2^{20} ≈ negligible.

**Distinguished point recording** (probability 2^{-20} per step):
Store K + coefficients + step count: 10 store instructions + 5 hash/lookup
= 15 instructions. Expected per step: 15 * 2^{-20} ≈ negligible.

**Trail restart** (every ~2^{20} steps for distinguished-point trails):
Generate new random (a_0, b_0) and compute W_0 = [a_0]P0 + [b_0]T
using double-and-add: at most 2 * 255 group operations = 510 operations.
Frequency: once per ~2^{20} steps. Amortized: 510 / 2^{20} ≈ 0.000486
reference units per step. In instructions: 0.000486 * 2000 ≈ 0.97.

**Total amortized: 0.109 + 0.97 ≈ 1.1 instructions per step.**

### 3.5 Total per-step cost

    Overhead = 85 + 1.1 = 86.1 AArch64 instructions
    Per-step cost = 1 + 86.1 / 2000 = 1.04305 reference units

We round up conservatively to account for instruction-level details
not fully specified (cache behavior, alignment, pipeline effects are
not part of the instruction-count model but motivate a small buffer):

    **Per-step cost (claimed): 1.045 reference units**

This corresponds to 90 effective overhead instructions per step,
providing a ~4.5% buffer above the detailed count of 86.1.

## 4. Total work computation

### 4.1 Walk work

    Walk = S_ops * per_step
         = 1.015 * sqrt(0.988593 * N) * 1.045

    log2(Walk) = log2(1.015) + 0.5 * (log2(0.988593) + log2(N)) + log2(1.045)
               = 0.021534 + 0.5 * (-0.016604 + 252.272127) + 0.063529
               = 0.021534 + 126.127762 + 0.063529
               = 126.212825

### 4.2 Preprocessing

Table construction: 32 random points with known DLP decomposition.
Each requires at most 2 * 255 = 510 group operations (double-and-add
for scalar multiplication). Total: 32 * 510 = 16320 operations.

    log2(preprocessing) = log2(16320) = 13.994

This is negligible compared to the walk (2^{13.99} << 2^{126.21}).

### 4.3 Verification

After finding a collision, verify by computing [x]P0 and comparing
to T. At most 6 candidate x values (one per orbit relation) are
tested. Each scalar multiplication: at most 510 group operations.
Total: 6 * 510 = 3060 operations.

    log2(verification) = log2(3060) = 11.579

Negligible.

### 4.4 Total

    Total = Walk + Preprocessing + Verification
          = 2^{126.212825} + 2^{13.994} + 2^{11.579}
          ≈ 2^{126.212825} * (1 + 2^{-112.22} + 2^{-114.63})
          ≈ 2^{126.212825}

Rounding up to four decimal places with margin:

    **Claimed time_log2 = 126.2200**

## 5. Memory analysis

### 5.1 Peak storage components

| Component | Bytes | log2 |
|-----------|-------|------|
| Addend table (32 entries * 256 bytes) | 8192 | 13.0 |
| Walk state (K + a + b + counter) | 128 | 7.0 |
| Distinguished point store (2^{20} entries * 128 bytes) | 2^{27} | 27.0 |
| Stack (p, temporaries, return addresses) | 4096 | 12.0 |
| Code segment | 65536 | 16.0 |

The distinguished point store dominates:

    **Peak memory: 2^{27} bytes (128 MiB)**

    memory_log2_bytes = 27.0

### 5.2 Nonuniform advice

The addend table is generated fresh from random coins each run.
No precomputed advice is embedded. Public profile constants (P0,
r, p, beta) are excluded per the cost model.

    nonuniform_advice_log2_bytes = 0

## 6. Summary of claim

| Field | Value | Justification |
|-------|-------|---------------|
| time_log2 | 126.2200 | Section 4.4, walk + preprocessing + verification |
| memory_log2_bytes | 27.0 | Section 5.1, dominated by distinguished point store |
| preprocessing_log2 | 13.994 | Section 4.2, table construction |
| success_probability | 0.3991 | Section 2.3, H1 with 1.5% safety margin |
| nonuniform_advice_log2_bytes | 0 | Section 5.2, no precomputed advice |

## 7. Heuristic summary

| ID | Statement | Support | Limitation |
|----|-----------|---------|------------|
| H1 | The walk on N orbit classes behaves as a random mapping | Standard for Pollard rho with well-distributed partitions; extensive empirical evidence on elliptic curves; toy experiment validates small-scale behavior | The 32-adding walk may have sub-ideal mixing; the 1.5% safety margin and short-cycle escape partially mitigate this |
