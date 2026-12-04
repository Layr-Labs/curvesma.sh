# Scalar implementation and instruction accounting

These are conservative **analytical scalar AArch64 instruction-equivalent
bounds**, not timings and not CPU cycles. The implementation uses only 64-bit
general-purpose registers and ordinary addresses. Python (`rho.py`,
`experiment.py`) is an executable mathematical reference, not the priced
implementation. There is one processor; parallel copies sum their work.

The scored quantity is `W = H + R/C` with `C = 20,000`. `H` counts dense Fp12
multiplications (the track reference operation), one unit each. `R` counts the
remaining scalar instructions. A reference operation and its internal
instructions are never both charged (per `COST_MODEL.md`).

## 1. The dense Fp12 multiplication is the reference operation

Each walk step performs one group multiplication `Y * M_j` in `GT`, which is a
dense Fp12 multiplication in the protected tower/polynomial basis — exactly the
operation calibrated by the organizer as `blst_fp12_mul` at `C = 20,000`
instruction equivalents. We therefore charge each such multiplication as **one
reference unit on the `H` side** and do not re-charge its ~23,000 internal
instructions. Setup multiplications (pairing, increment construction,
verification) are likewise counted as reference units and folded into the slack
`S` of Section 4. This is the single structural reason the bound sits near
`sqrt(r)` units rather than near `sqrt(r)` multiplied by a per-multiplication
instruction count.

## 2. Per-step non-group work `R_step`

Beyond the one Fp12 multiplication, each step performs only cheap fixed-width
scalar work. Word size `B = 2^64`; scalars modulo `r < 2^255` are four
little-endian words.

| Work | Description | Instruction bound |
|---|---|---:|
| Partition `part(Y)` | Load 1-2 low words of the canonical encoding of `Y`, one multiply, two shifts, one xor, mask to 10 bits (`L=1024`) | 64 |
| Label update `a += c_j` | 4-word add with carry, conditional subtract of `r`, select | 96 |
| Label update `b += d_j` | as above | 96 |
| Increment fetch | index `j` into the increment table (`j * record_size + base`), pointer form | 32 |
| Distinguished-point test | mask low 40 bits of one word, compare to zero | 16 |
| Table probe (amortized) | a probe happens only at a distinguished point (rate `theta = 2^-40`); even charging ~2^16 instructions per probe, the amortized per-step cost is `2^16 * 2^-40 < 2^-23` | <1 |
| Counter + loop control | increment a 3-word step counter, compare against `N < 2^128`, branch | 64 |
| Spills / addressing slack | generous allowance for stack-resident temporaries | 144 |
| **Total `R_step`** | | **<= 512** |

So each step costs `1 + R_step/C = 1 + 512/20000 = 1.0256` reference units. The
counts are deliberately loose upper bounds; a real implementation is smaller.
The partition needs only to be *balanced*, not cryptographic: the walk's
randomness comes from the `L = 1024` fresh uniform increments (`proof.md`,
Sec. 3), so a cheap integer mix of the low encoding words suffices. No per-step
cryptographic hash, no conversion out of the internal representation, and no
wide-memory address is assumed. The 48-word element comparison implicit in
collision detection is subsumed by the distinguished-point test plus the
amortized probe and is bounded above by the table row.

## 3. Memory (reported, non-scoring)

Distinguished-point density `theta = 2^-40`. Stored distinguished points number
at most `N * theta <= 2^127.69 * 2^-40 ≈ 2^87.7`. Each record holds a canonical
encoding (12 * 48 = 576 bytes) plus two 32-byte labels, under 640 bytes, so the
table is at most `2^87.7 * 640 < 2^97` bytes. The live walk state (a few GT
elements, the increment table `L * 640 ≈ 2^20` bytes, counters, scalar
temporaries, code) is under `2^21` bytes and is dominated by the table.

    peak_bytes <= 2^97,  memory_log2_bytes = 97  (reported, no score, no tie-break).

An `O(1)`-memory Brent/Floyd variant attains the same success with at most a
`3x` factor in Fp12 multiplications and is not used, because memory has no cost
in this metric. Retained randomness is one scalar/one salt at a time
(`rho.py`); no random tape or full trajectory is stored. Nonuniform advice is
absent: `advice_bytes = 1`, `log2 = 0`.

## 4. Setup, detection margin, recovery and output: the slack `S = 2^42`

All non-walk reference operations and instructions are bounded, in reference
units, by `S = 2^42`, with the true total far smaller:

* **Base pairing** `g = e(P,Q0)`: one Miller loop plus final exponentiation,
  `< 2^13` Fp12-multiplication equivalents.
* **Increment construction**: `L = 1024` double exponentiations
  `M_j = g^{c_j} z^{d_j}`, `< 2^10` multiplications each with a 3-element
  precomputation table, `< 2^20` units total; plus the start `Y_0`.
* **Scalar sampling**: a 256-bit salt and `O(L)` scalars in `[0,r)` by 255-bit
  rejection sampling (accept probability `> 0.45`, at most 128 draws each);
  charging even 64 instructions per generated bit gives `< 2^31` instructions
  (`< 2^17` units).
* **Detection margin**: expected `1/theta = 2^40` extra steps from the rho
  closure to the next distinguished point, `< 2^41` units (the single largest
  contributor; still below the walk term by a factor `> 2^86`).
* **Recovery**: one modular inverse mod `r` (exponentiation to `r-2`, `<= 508`
  multiplications, or extended gcd `< 2^22` instructions) and the verification
  `g^a = z` (`< 2^9` multiplications).
* **Output** `Q = [a]Q0`: one `G2` binary scalar multiplication in affine
  `Fp2`, `<= 254` doublings and `<= 254` additions; with `Fp2` inverse
  `< 2^23`, multiplication `< 2^15`, the whole scalar multiplication and the
  optional `[r]Q = O` subgroup check are `< 2^35` instructions (`< 2^21` units).
* **Parsing / allocation / shutdown**: bounded canonical input decoding of the
  fixed `12 x 96`-hex format, code and table loading, and teardown, `< 2^32`
  instructions.

These disjoint quantities sum to `< 2^42`; `S = 2^42` leaves slack. The
detection margin and increment construction dominate the true setup, and both
are negligible against the walk term `N * 1.0256 ≈ 2^127.69` units.

## 5. Total and score

    N        = ceil((6/5) * ceil(sqrt(r)))          # >= 1.2 * sqrt(r) walk steps
    per_step = 1 + 512/20000 = 20512/20000          # reference units
    S        = 2^42                                   # setup/detection/recovery/output
    W        = N * per_step + S
    time_log2 = ceil(10^6 * log2(W)) / 10^6 = 127.728048

`preprocessing <= 2^42` units is included in `W`. `memory_log2_bytes = 97`,
`nonuniform_advice_log2_bytes = 0`, `success_probability >= 0.50` (heuristic,
`proof.md`). `experiment.py` recomputes `W` and the rational score from the
protected `r`. No history, prior score, hardware timing, or normalization-unit
substitution is used to price any step.
