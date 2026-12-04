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

## 2. Memory layout (O(1), no table, ordinary addressing)

Floyd keeps a fixed, tiny working set:

* the increment table: `L = 1024` records `(M_j, c_j, d_j)`, each a 576-byte
  `GT` element plus two 32-byte scalars = `640` bytes, total `~2^19.33` bytes;
* the tortoise state `(Y_T, a_T, b_T)` and hare state `(Y_H, a_H, b_H)`: six
  group/scalar words, `< 2 KiB`;
* a `256`-bit (four-word) iteration counter, wide enough for the completion cap
  `K_cap = r - 1 < 2^255`, and a few scalar temporaries.

Total peak memory `< 2^21` bytes, **independent of the iteration count**.
The only indexed structure is the `1024`-entry increment table; an index lies in
`[0,1024)` (a 10-bit offset) and is dereferenced with an ordinary 64-bit pointer
into a `~2^20`-byte region. There is no arena of `~2^128` records, no wide or
segmented addressing, and no collision table or hash index. Consequently every
load/store in the loop has an ordinary 64-bit address and a bounded count.

## 3. Per-iteration non-group work `R_iter` (fixed, unconditional)

Word size `B = 2^64`; scalars modulo `r < 2^255` are four little-endian words.
One Floyd iteration performs three steps (tortoise once, hare twice); each step
evaluates the partition, fetches one increment record, multiplies (counted on
the `H` side), and updates two 4-word labels. After the three steps it compares
the tortoise and hare group elements once.

| Work | Per iteration | Instruction bound |
|---|---|---:|
| Partition `part(Y)` | 3 (one per step): load 1-2 low words, multiply, shifts, xor, mask to 10 bits | 3 x 64 = 192 |
| Increment fetch | 3: index `j` into the table (`j*640 + base`), pointer form | 3 x 32 = 96 |
| Label update `a += c_j` | 3: 4-word add, conditional subtract of `r`, select | 3 x 96 = 288 |
| Label update `b += d_j` | 3: as above | 3 x 96 = 288 |
| Group-element equality compare | 1: compare two 576-byte encodings, `<= 72` word compares | 160 |
| Counter + loop control | increment a 4-word counter, compare against `K_cap = r - 1 < 2^255` (4-word compare), branch | 160 |
| Spills / addressing slack | generous allowance for stack-resident temporaries | 700 |
| **Total `R_iter`** | | **<= 2048** |

Every entry is a fixed count with no data-dependent loop, no hash probing, and
no amortization: the bound holds for **every** iteration in the worst case. So
each iteration costs `3 + R_iter/C = 3 + 2048/20000 = 3.1024` reference units.
The partition needs only to be *balanced*, not cryptographic: the walk's
randomness comes from the `L = 1024` fresh uniform increments (`proof.md`,
Sec. 3). No per-iteration cryptographic hash and no conversion out of the
internal representation is assumed.

## 4. Setup, recovery and output: the slack `S = 2^40`

All non-walk reference operations and instructions are bounded, in reference
units, by `S = 2^40`, with the true total far smaller:

* **Base pairing** `g = e(P,Q0)`: one Miller loop plus final exponentiation,
  `< 2^13` Fp12-multiplication equivalents.
* **Increment construction**: `L = 1024` double exponentiations
  `M_j = g^{c_j} z^{d_j}`, `< 2^10` multiplications each with a 3-element
  precomputation table, `< 2^20` units total; plus the start `Y_0`.
* **Scalar sampling**: a 256-bit salt and `O(L)` scalars in `[0,r)` by
  **unbounded** 255-bit rejection sampling (accept probability `r/2^255 =
  0.9057`, expected `1.104` draws per scalar; the sampler never fails, and its
  worst-case draw count is unbounded but **unscored**, exactly like the
  run-to-completion walk — only the finite expected cost is charged); charging
  even 64 instructions per generated bit gives expected `< 2^31` instructions
  (`< 2^17` units).
* **Recovery**: one modular inverse mod `r` (exponentiation to `r-2`, `<= 508`
  multiplications, or extended gcd `< 2^22` instructions) and the verification
  `g^a = z` (`< 2^9` multiplications).
* **Output** `Q = [a]Q0`: one `G2` binary scalar multiplication in affine
  `Fp2`, `<= 254` doublings and `<= 254` additions; with `Fp2` inverse
  `< 2^23`, multiplication `< 2^15`, the whole scalar multiplication and the
  optional `[r]Q = O` subgroup check are `< 2^35` instructions (`< 2^21` units).
* **Parsing / allocation / shutdown**: bounded canonical input decoding of the
  fixed `12 x 96`-hex format, code and table allocation, and teardown,
  `< 2^32` instructions.

These disjoint quantities sum to `< 2^22` units; `S = 2^40` leaves vast slack.
All of it is charged to this one target with no amortization.

## 5. Total and score (gated expected work)

The scored quantity is the EXPECTED work. The Floyd walk runs to its first
collision, or to the cap `K_cap = r - 1` (reached only on the prob-`<=2^-r`
event `{T = mu+lambda = r}`), so a detected run performs `k_F <= r-1` iterations
with `E[k_F] <= E[mu+lambda] = sqrt(pi*r/2)`. A fresh run gate `u < K` opens the
walk with probability `K/2^64`.

    per_iter = 3 + 2048/20000 = 62048/20000              # reference units
    S        = 2^40                                       # setup/recovery/output
    E[W_open] = E[k_F] * per_iter + S
             <= sqrt(pi*r/2) * (62048/20000) + 2^40       # log2 <= 129.387677
    K        = 7194230188746725131                        # K/2^64 = 0.390000000000000000041...
    E[W]     = (1 - K/2^64)*1 + (K/2^64)*E[W_open]
            <= 1 + (K/2^64) * E[W_open]
    time_log2 = ceil(10^6 * log2(E[W])) / 10^6 = 128.029224

`preprocessing <= 2^40` units is included in `E[W_open]`. `memory_log2_bytes =
21`, `nonuniform_advice_log2_bytes = 0`, `success_probability >= 0.39` via the
gate: opened-run success is lower-bounded `>= 1 - 1/r - 2^-r >= 1 - 2/r`
(detected-run degeneracy exactly 1/r since k_F <= r-1, plus cap-hit <= 2^-r), so
`(K/2^64)(1 - 2/r) >= 0.39` (`proof.md`). **Only the expected work is
scored**; no finite worst-case total is claimed (the unbounded rejection sampler
terminates almost surely with finite expected cost but has no finite worst-case
draw count, so per-run work is finite-mean but unbounded). `experiment.py`
recomputes `E[W]` and
the rational score from the protected `r` and `K`. No history, prior score,
hardware timing, or normalization-unit substitution is used to price any step.
