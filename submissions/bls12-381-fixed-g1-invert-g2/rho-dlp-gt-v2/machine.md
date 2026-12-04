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
instructions, including the write of its 576-byte output. Setup multiplications
(pairing, increment construction, verification) are likewise counted as
reference units and folded into the slack `S` of Section 4. This is the single
structural reason the bound sits near `sqrt(r)` units rather than near `sqrt(r)`
multiplied by a per-multiplication instruction count.

## 2. Store-all layout: the arena

The scored algorithm stores every visited state (`proof.md`, Sec. 2). To keep
per-step work small, states live in a preallocated **arena** of `N + 1` slots,
each `640` bytes (a 576-byte canonical `GT` encoding plus two 32-byte labels).
Slot `t` holds state `t`. The Fp12 multiplication of step `t` writes its 576-byte
product directly into slot `t`'s encoding field (that write is part of the
reference operation and is not re-charged); the step then writes its two labels
into the slot (`<= 64` bytes) and inserts the slot into a hash index.

The hash index maps a short **window** of the encoding (the low 16 bytes) to a
bucket; the stored value is the 8-byte slot number. Two states with identical
`GT` encodings have identical windows and hash to the same bucket, so every true
repeat is found; a bucket hit between non-identical states is resolved by a
single full 576-byte encoding comparison and rejected. The index has `>= 2(N+1)`
buckets, so the load factor is `<= 1/2` and the expected number of full
comparisons per step is `<= 1/2`.

## 3. Per-step non-group work `R_step`

Word size `B = 2^64`; scalars modulo `r < 2^255` are four little-endian words.

| Work | Description | Instruction bound |
|---|---|---:|
| Partition `part(Y)` | Load 1-2 low words of the encoding, one multiply, two shifts, one xor, mask to 10 bits (`L=1024`) | 64 |
| Window hash + bucket | Mix the low 16 bytes (2 words) into a bucket index, mask | 64 |
| Label writes `a,b` into slot | Two 4-word copies into the arena slot | 96 |
| Label update `a += c_j` | 4-word add with carry, conditional subtract of `r`, select | 96 |
| Label update `b += d_j` | as above | 96 |
| Increment fetch | index `j` into the increment table, pointer form | 32 |
| Index insert | store the 8-byte slot number into the bucket (with linear-probe step) | 64 |
| Full compare on bucket hit (amortized) | load factor `<= 1/2`, each full compare `<= 72` word compares; amortized `<= 36` | 64 |
| Counter + loop control | increment a 3-word step counter, compare against `N < 2^128`, branch | 64 |
| Spills / addressing slack | generous allowance for stack-resident temporaries | 320 |
| **Total `R_step`** | | **<= 1024** |

So each step costs `1 + R_step/C = 1 + 1024/20000 = 1.0512` reference units. The
counts are deliberately loose upper bounds; a real implementation is smaller.
The partition and the window hash need only be *balanced*, not cryptographic:
the walk's randomness comes from the `L = 1024` fresh uniform increments
(`proof.md`, Sec. 3). No per-step cryptographic hash, no conversion out of the
internal representation, and no wide-memory address arithmetic beyond ordinary
64-bit slot indexing is assumed.

## 4. Setup, recovery and output: the slack `S = 2^40`

All non-walk reference operations and instructions are bounded, in reference
units, by `S = 2^40`, with the true total far smaller:

* **Base pairing** `g = e(P,Q0)`: one Miller loop plus final exponentiation,
  `< 2^13` Fp12-multiplication equivalents.
* **Increment construction**: `L = 1024` double exponentiations
  `M_j = g^{c_j} z^{d_j}`, `< 2^10` multiplications each with a 3-element
  precomputation table, `< 2^20` units total; plus the start `Y_0`.
* **Scalar sampling**: a 256-bit salt and `O(L)` scalars in `[0,r)` by 255-bit
  rejection sampling (accept probability `> 0.45`, at most 128 draws each);
  charging even 64 instructions per generated bit gives `< 2^31` instructions
  (`< 2^17` units).
* **Recovery**: one modular inverse mod `r` (exponentiation to `r-2`, `<= 508`
  multiplications, or extended gcd `< 2^22` instructions) and the verification
  `g^a = z` (`< 2^9` multiplications).
* **Output** `Q = [a]Q0`: one `G2` binary scalar multiplication in affine
  `Fp2`, `<= 254` doublings and `<= 254` additions; with `Fp2` inverse
  `< 2^23`, multiplication `< 2^15`, the whole scalar multiplication and the
  optional `[r]Q = O` subgroup check are `< 2^35` instructions (`< 2^21` units).
* **Parsing / allocation / shutdown**: bounded canonical input decoding of the
  fixed `12 x 96`-hex format, code and arena allocation, and teardown,
  `< 2^32` instructions. Arena allocation touches memory lazily; only the `<= N`
  used slots are written, and that writing is the per-step work already counted.

These disjoint quantities sum to `< 2^22` units; `S = 2^40` leaves vast slack.
All of it is charged to this one target with no amortization.

## 5. Memory (reported, unconditional, non-scoring)

The loop performs at most `N` steps, so at most `N + 1` states exist and the
arena holds at most `N + 1` records of `640` bytes. This is a hard cap from the
loop bound, **not** an expectation. The hash index adds `O(1)` words per record.
Hence

    peak_bytes <= (N + 1) * 640 + O(N) words < 2^138,  (actual < 2^137.02)
    memory_log2_bytes = 138.

No capacity can be exceeded: the arena is sized to `N + 1` slots up front and the
loop never requests slot `> N`. Retained randomness is one scalar / one salt at a
time (`rho.py`); no separate random tape is stored. Nonuniform advice is absent:
`advice_bytes = 1`, `log2 = 0`. Memory has no scalar contribution and no
tie-break under the cost model.

## 6. Total and score

    N        = ceil((6/5) * ceil(sqrt(r)))          # >= 1.2 * sqrt(r) walk steps
    per_step = 1 + 1024/20000 = 21024/20000          # reference units
    S        = 2^40                                   # setup/recovery/output
    W        = N * per_step + S
    time_log2 = ceil(10^6 * log2(W)) / 10^6 = 127.763617

`preprocessing <= 2^40` units is included in `W`. `memory_log2_bytes = 138`,
`nonuniform_advice_log2_bytes = 0`, `success_probability >= 0.50` (heuristic,
`proof.md`). `experiment.py` recomputes `W` and the rational score from the
protected `r`. No history, prior score, hardware timing, or normalization-unit
substitution is used to price any step.
