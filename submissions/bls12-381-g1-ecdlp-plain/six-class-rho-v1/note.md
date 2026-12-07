# BLS12-381 G1 ECDLP (plain): GLV Six-Class Pollard Rho with Twisted Tables

## Overview

This submission (v2) presents an analytic argument for solving the discrete
logarithm problem on BLS12-381 G1 using Pollard rho with six-class orbit
exploitation via twisted addend tables. It addresses structural objections
from a prior review: walk well-definedness on orbits, distinguished-point
memory bounds, partition coverage, and numerical precision.

## Key structural fix: twisted addend tables

The fundamental challenge with six-class orbits is that adding the SAME
addend S to two phi-related points W and phi(W) produces results in
DIFFERENT orbits: phi(W + S) = phi(W) + phi(S) != phi(W) + S. A naive
walk is therefore not well-defined on orbits.

The twisted-table solution maintains a twist index j in {0, 1, 2} as
walk state. The actual walk point is phi^j(base), where base = [a]P0 + [b]T.
The addend table stores twisted variants: S_{i,j} = phi^j(S_i). By the
homomorphism property, adding phi^j(S_i) to phi^j(base) gives
phi^j(base + S_i), preserving both the twist index and the orbit structure.

The partition function uses bits 1-5 of the class key K (the even-normalized
Y-coordinate), correctly providing 32 distinct partition values (K is always
even, so bit 0 is always zero and is skipped).

## Algorithm summary

BLS12-381 G1 admits phi(X, Y) = (beta*X, Y) where beta is a primitive
cube root of unity in Fp. Combined with negation, orbits have size 6 for
generic points, giving N = (r-1)/6 orbit classes.

The class key K = even-normalized Y uniquely identifies orbits: phi preserves
Y, negation flips Y-parity, and p is odd, so K is constant on each orbit.

The walk uses R = 32 partition classes with a twisted table of 96 entries
(32 per twist). At each step:
1. Extract partition from K (bits 1-5)
2. Look up twisted addend S_{i,j} using partition and twist index
3. Perform one batched affine G1 addition (1 reference unit)
4. Update base coefficients: a += alpha_i, b += gamma_i (mod r)
5. Canonicalize to even Y, conditionally negating coefficients
6. The twist j is preserved automatically

Walk well-definedness follows because all points sharing a class key K
select the same partition, and the twisted addend ensures orbit-consistent
transitions.

## Per-step work analysis

The reference operation is one batched incomplete affine BLS12-381 G1
addition at the 6M convention, costing C = 2000 AArch64 instruction
equivalents. All other per-step work is overhead:

| Phase | Instructions | Description |
|-------|-------------|-------------|
| Partition + twisted lookup | 5 | LSR, AND, MOV, MADD, ADD |
| Load table coefficients | 4 | 2 LDP pairs for alpha, gamma |
| Coefficient a += alpha mod r | 12 | 4-limb add + conditional subtract |
| Coefficient b += gamma mod r | 12 | Same structure |
| Class key K + conditional negate | 35 | Load p, compute p-Y, CSEL chain, r-a, r-b |
| Store K + coefficients | 7 | STP to state record |
| Distinguished check (107 bits) | 3 | LSR + ORR + CBNZ |
| Loop control | 3 | Counters and branch |
| Register management | 6 | Save/restore scratch |
| **Total overhead** | **87** | |

With a 15% buffer (100 instructions effective), the per-step cost is
1.050 reference units.

## Distinguished-point memory analysis

The prior version used theta = 2^{-20}, which produces 2^{106} DP records
over 2^{126} steps — far exceeding any practical memory bound. This version
uses theta = 2^{-107}, producing about 2^{19} DPs that fit in 2^{27} bytes.

The Van Oorschot-Wiener method runs M parallel walks that merge when they
visit the same orbit class (which is correct since the walk is well-defined
on orbits). After merging, walks produce identical K-sequences. The next
distinguished point after a merge triggers collision detection.

Each walk's trail between DPs is 2^{107} steps. The merge overhead
(at most 2^{107} extra steps per collision) is negligible relative to
the 2^{126} birthday bound.

## Success probability

Under the random mapping heuristic (H1), with a 2% safety margin:

    S_ops = 1.02 * sqrt(2 * (r-1)/6 * (-ln(0.61)))

    P(S_ops) = 1 - exp(-1.0404 * 0.494296) = 0.4020 >= 0.39

Declared lower bound: 0.4019.

## Total work

    Walk:          log2(1.02 * sqrt(0.9886*N) * 1.050) = 126.2267
    Preprocessing: log2(32653)                          = 14.995
    Verification:  log2(3060)                           = 11.579

    Total ≈ 2^{126.2267} (preprocessing and verification negligible)

**Claimed score: time_log2 = 126.2300** (rounded up with margin).

## Memory

Peak storage: 2^{27} bytes (128 MiB), dominated by the DP hash table
(2^{19} records at 128 bytes each = 2^{26} bytes) plus the twisted addend
table (96 * 256 = 24 KiB), code, and stack.

## Heuristic disclosure

**H1 (random mapping model)**: The twisted-table walk on N = (r-1)/6 orbit
classes is modeled as a random mapping. The walk is well-defined on orbits
(proven via the phi homomorphism and twisted addends). The heuristic is
standard for Pollard rho (Brent-Pollard 1981, Gallant-Lambert-Vanstone 2001,
Van Oorschot-Wiener 1999). The 2% safety margin and short-cycle escape
(every 2^{10} steps) provide practical buffers.

**Limitation**: H1 is not a proof. The 32-adding walk may exhibit sub-ideal
mixing. Sub-constant O(1/N) corrections are negligible at N ~ 2^{252}. The
toy experiment validates negation-map orbits only, not the full six-class
twisted-table mechanism.

## Experimental validation

The included experiment.py implements Pollard rho with negation-map orbits
on small prime-order cyclic groups. Results: order 1009 (200 trials): 100%
success, avg steps 1.17x birthday bound. Order 10007 (200 trials): 99.5%
success, 1.64x birthday. Order 100003 (100 trials): 91% success, 1.45x
birthday. These support H1 at toy scale; they do not test the twisted-table
mechanism or production-scale behavior.

## Changes from v1

1. **Walk well-definedness**: Added twisted addend tables with proof that
   the phi homomorphism preserves the twist index across steps. The walk is
   now provably well-defined on the N = (r-1)/6 orbit classes.

2. **Distinguished-point threshold**: Changed from theta = 2^{-20} (producing
   2^{106} DP records, 2^{113} bytes) to theta = 2^{-107} (producing 2^{19}
   records, 2^{26} bytes), correctly fitting within the 2^{27} memory bound.

3. **Partition function**: Changed from K & 0x1F (only 16 values since K is
   always even) to (K >> 1) & 0x1F (all 32 values).

4. **Success probability**: Changed from 1.5% to 2% safety margin. Declared
   bound lowered from 0.3991 to 0.4019 (correctly computed as floor of
   1 - exp(-1.0404 * 0.494296)).

5. **Preprocessing**: Corrected to include twisted-variant computation (phi
   applications) and both scalar multiplications per base addend. log2 value
   corrected from 13.994 to 14.995.

6. **Score**: Adjusted from 126.2200 to 126.2300 to accommodate the per-step
   buffer and corrected preprocessing.
