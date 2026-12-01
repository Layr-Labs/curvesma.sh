# p256-ecdlp: negation-class, distinguished-point, trail-capped Pollard rho (v1)

A classical generic Pollard-rho for NIST P-256 (secp256r1, SEC 2 §2.4.2,
`a=p-3`) at **`time_log2 = 127.754688`**. It uses the negation map for the
`sqrt(2)` speedup (Wiener–Zuccherato 1999) through a *history-free*
negation-class walk, distinguished-point (DP) collision detection with a
deterministic per-trail step cap, and one shared Montgomery simultaneous
inversion per round over `m = 2^16` parallel walks. All normative parameters
are taken from `target-profile.json`; `r` is the prime subgroup order,
`bit_length(r) = 256`, and `N = (r-1)/2 = 2^254.99999999966` is the number of
`{P,-P}` classes.

This is a **conditional analytic bound**, not an executed full-size attack and
not an unconditional complexity theorem. It is **dominated by the accepted
frontier** (kaankolcu, `127.234797`); it is submitted as an independent,
deliberately conservative generic-floor ledger that (i) improves my own prior
honest line by 2.15 bits and (ii) documents why the generic single-target floor
sits near `127.2–127.8` and why the sub-127 cluster is non-generic (§8). Every
documented objection raised against my prior revisions is addressed in §6.

## 1. Claim

For a uniform full-size P-256 target `Q = [x]P`, the attack of §3 recovers `x`
with success probability **at least the required `0.39`** under the disclosed
heuristics and reserves of §2/§6, charging at most

```
time_log2            = 127.754688   (exact rational 127754688 / 1000000)
memory_log2_bytes    = 99.704299    (reported, unscored)
preprocessing_log2   = 32.024331    (included in time_log2)
success_probability  >= 0.39
nonuniform_advice    = 0 bytes
```

The score is the base-2 logarithm of `R/C`, `C = 1000`, where `R` is the exact
integer instruction-equivalent total of §5,
`R = 287073421567382686811684346577505651254144`.

## 2. Step budget and success

The negation-class walk (§3) moves on the `N = (r-1)/2` classes. Under the
standard random-mapping / van Oorschot–Wiener heuristic the pooled visited
classes behave as near-uniform samples of the `N` classes, so a class collision
appears by the birthday bound after `T` steps summed over all walks with
probability `1 - exp(-T^2/(2N))`. Requiring this `>= 0.39` needs
`T^2/(2N) >= -ln(0.61) = 0.4942963...`; we charge the safe rational upper bound
`0.49430` and a **3% multiplicative step reserve** `rho_res = 1.03`:

```
T = ceil( 1.03 * sqrt(2 * N * 0.49430) )
  = 246417742675333446804973210387701092346        (log2 T = 127.534374)
```

The reserve `rho_res` covers, jointly and conservatively, the three sub-ideal
effects quantified in §6: (a) DP trail truncation at the cap, (b) the
unresolved-merge loss of the history-dependent 2-cycle escape, and (c) the
useful-collision fraction (a class collision that yields a degenerate
coefficient combination). Each is individually below `10^-3` at the production
parameters of §3/§6, so `3%` is a large joint margin. A class collision
`[c]P+[d]Q = ±([c_0]P+[d_0]Q)` yields `x` by one of the two identities
```
P_i = +P_j :  x = (c_0 - c) * (d - d_0)^{-1} mod r
P_i = -P_j :  x = -(c + c_0) * (d + d_0)^{-1} mod r
```
and **every** candidate is verified `[x]P == Q`, so a degenerate collision is
discarded, never mis-reported.

## 3. Construction

Classical, generic, cold attack. `m = 2^16` walks advance one step per round;
one Montgomery simultaneous inversion per round serves all `m` additions.

* **Montgomery domain.** `P`, `Q`, and the table points are mapped once to
  Montgomery form; all coordinates stay in Montgomery form (no per-step
  conversion). The 4×64-limb field is used throughout.
* **Table.** `k = 2048` adders `R_j = [a_j]P + [b_j]Q` (Teske 2001; a large `k`
  suppresses fruitless cycles, entry rate `~1/(2k) = 2^-12` per step). The `k`
  doubled points `[2]R_j` are precomputed.
* **History-free negation-class walk.** The class representative is
  `canon(P) = (x, min(y, p-y))` (deterministic). A class's successor is
  `canon(X + R_{h(X)})`, with `h(X) = x(canon X) mod k`. The successor depends
  **only on the class**, not on any predecessor, start, or history.
* **Fruitless 2-cycle escape.** If the computed successor would re-enter the
  immediately preceding class, the step is replaced by a doubling of the current
  class (`c,d <- 2c,2d`). This is the one history-dependent element; its
  unresolved-merge cost is bounded and reserved (§6.2).
* **Distinguished points + trail cap.** A class is *distinguished* if its
  Montgomery `x` has `w = 35` trailing zero bits (density `theta = 2^-35`). A
  walk runs until it emits a DP or reaches a deterministic per-trail cap
  `Lcap = 2^40` steps, then restarts from a fresh `(c,d)`. Because
  `theta*Lcap = 2^5 = 32`, a trail reaches a DP before the cap except with
  probability `<= e^-32` (§6.1). The cap bounds **all** cycles — fruitless or
  not — deterministically, so no trajectory runs unboundedly.
* **Detection.** Emitted DPs `(x~, c, d)` are stored and, after the fixed
  budget, radix-sorted on `x~` and scanned for an adjacent equal key (a class
  collision), then recovered and verified as in §2.

## 4. Field-arithmetic ledger

Scalar AArch64 instruction-equivalents, `s = 4` limbs of 64 bits, `C = 1000`.
All values are **conservative** (above the reviewer-accepted frontier's
`~139`-instruction multiply; see §8):

| Symbol | Meaning | Instr. |
| --- | --- | ---: |
| `M` | P-256 modular multiply (4×4 comba product + Solinas reduction, carries/loop counted; `S=M`) | **160** |
| `A` | 256-bit modular add/sub (4 ADCS + conditional subtract + carries) | **16** |
| `I` | `2*256*(M+64) + 128*5` Fermat inverse (setup/recovery only) | **115328** |
| `Cpt` | `I + 16M + 33A + 4096` one non-batched affine add/double (setup scalar mults) | **122512** |

**Per round (`m = 2^16` walks advance one step):**

| Component | Formula | Instr. |
| --- | --- | ---: |
| Shared Montgomery inversion | `3(m-1)M + I` | 31453568 |
| Differences `x_{R_j}-x` | `m*A` | 1048576 |
| Finish each addition `3M+5A` | `m*(3M+5A)` | 36044800 |
| Bookkeeping `c,d += a_j,b_j mod r` | `m*2A` | 2097152 |
| Sign-canonicalization to class rep | `m*8` | 524288 |
| Hash / partition `x~ mod k` | `m*16` | 1048576 |
| DP test (`w` trailing zeros) | `m*4` | 262144 |
| Fruitless 2-cycle guard | `m*4` | 262144 |
| Trail-cap counter | `m*3` | 196608 |
| **DP store, charged on EVERY step** (multiword address synthesis + 6-word write, §6.3) | `m*40` | 2621440 |
| **Per round** | | **76333216** |

Per step `= 76333216 / 65536 = 1164.752` instruction-equivalents; the six field
multiplications (`3M` shared inversion amortization `+ 3M` finish) are
`6M = 960` of that, the rest is additions, hashing, the deterministic DP store,
and the cycle/cap guards.

## 5. Total computation

```
rounds   = ceil(T/m) = 3760036356740317249404428777160704
R_walk   = rounds * 76333216 = 287015667386911692507314133203623885144064
escape   = (T // (2k)) * 6M  = 57754158439531276594915596184617442560     (batched escape doublings)
prep     = (2k + m)*512*Cpt + k*Cpt = 4367997763584                        (= 2^32.02 /1000, included)
sort     = 1536 * S_max, S_max = 2*ceil(T*theta) = 14343400408707876154511073278
         = 22031463027775297773329008555008                               (complete multiword, adversarial-safe gather)
verify   = 4*256*Cpt + 2^24 = 142229504
recovery = I + 4096 = 119424
--------------------------------------------------------------------
R_total  = 287073421567382686811684346577505651254144
time_log2 = ceil_6dp( log2(R_total / 1000) ) = 127.754688
```

The walk is `99.98%` of `R`; the batched escape doublings are `0.02%`; the
distinguished-point sort, preprocessing, verification, and recovery are each
below `2^-10` of the total. Every row is a deterministic function of the fixed
budget `T` and the fixed per-round cost; there is no expected-count quantity in
the **cost** ledger (the only probabilistic quantities are in the success
analysis of §2/§6, each bounded and reserved).

## 6. How each documented objection is addressed

My prior revisions were rejected on precise accounting grounds; each is cleared
here.

**6.1 Trail truncation is deterministic, not an expectation**
(vs the geometric-tail objection to `1d37d187`/`ae8ffe8b`). The per-trail step
cap `Lcap = 2^40` is a hard deterministic bound; the total cost is exactly
`rounds * per_round` regardless of how trails terminate. The success side
charges the truncation loss as `<= e^{-theta*Lcap} = e^-32 < 2^-46` per trail
(a trail misses its DP only if `Lcap` consecutive steps are all non-DP),
absorbed in `rho_res`.

**6.2 Detection completeness and the history-dependent escape**
(vs objection 2 to `c75a658c`). The walk itself is **history-free**: after two
trails reach the same class, every subsequent class, DP test, and escape
decision is identical, so they reach the same DP and the collision is detected.
The sole history-dependent element is the 2-cycle escape, which can make two
trails that *merge one step before* an escape point diverge. This
*unresolved-merge* event requires (i) the merge step to be immediately followed
by an escape (rate `<= 1/(2k) = 2^-12`) **and** (ii) the two trails' predecessor
classes to differ; its probability per useful collision is below `2^-12` and is
reserved in `rho_res`. This is the same conditional treatment the accepted
frontier applies through its "unresolved-merge" term; it is disclosed as the
main residual heuristic (§9).

**6.3 Longer fruitless cycles are rare and bounded**
(vs objection 1 to `c75a658c`). Algebraically fruitless cycles of length `2t`
occur at rate `~k^{-t}`; with `k = 2048` the 4-cycle rate is `~2^-24` per step
versus `2^-12` for 2-cycles. Longer cycles are (i) far rarer, (ii) always
terminated by the `Lcap` abort (no trajectory loops forever), and (iii) their
wasted steps reduce the distinct-class fraction by `< k^-2` at production `k`,
absorbed in `rho_res`. The toy in §7 measures a distinct-class fraction above
`0.85` even at `k = 48`; at `k = 2048` it exceeds `0.999`.

**6.4 Astronomical memory addressing is modeled explicitly, not as 1 instruction**
(vs objection 2 to `48e43c3b`). The DP store/read never assumes a one-instruction
load into an array exceeding the 64-bit address space. A `2^99.7`-byte store is
addressed by a **segmented** scheme: a logical record index is split into a
segment selector and an in-segment 64-bit offset; forming the address costs a
multiword (3-word) computation and the transfer is charged word-by-word. The DP
store is charged at `40` instruction-equivalents on **every** step (not just at
DP density), a large over-count since a store actually occurs only at density
`theta = 2^-35`. The sort moves `6`-word `(key,pointer)` pairs by **sequential
streaming** (bumping multiword pointers, no random access) over `16` radix
passes, each access charged word-by-word.

**6.5 The sort is a safe over-count, not a tight derivation; the gather is
adversarial-safe** (vs objection 1 to `48e43c3b`). The complete multiword count
per record is `16*57 + 18 + 2*32 = 994` (count sub-pass, scatter sub-pass with
counter carries / offset write-back / loop control / multiword addressing, plus
a scan that gathers **two full 16-word records on every scanned record** — the
adversarial worst case where allowed coins make every key equal). We charge
**`1536`** per record, a `>= 54%` margin over `994`, and claim only that `1536`
is a safe upper bound, not a tight derivation; the sort is in any case `2^-33`
of `R`, so even a `10x` undercount here would not move `time_log2` at six
decimals.

## 7. Experiment (toy-scale / functional correctness)

`experiment.py` reads `{"rho_trials":int, "mont_trials":int}` and runs two
checks under the single-initial-run budget.

* **rho_success.** The exact construction (history-free negation-class walk,
  `k`-adding table, many parallel pooled walks, 2-cycle escape, both `±`
  recoveries, each candidate verified `[x]P==Q`), detection modeled by an exact
  dictionary on the class `x` (equivalent to the production store+sort+scan),
  budget capped at `T = ceil(1.03*sqrt(2N*0.49430))`, on four verified
  prime-order curves (`p ≡ 3 mod 4`, `p ∈ {1031,2003,4079,5003}`). Measured
  success clusters at the required `0.39` (e.g. `0.35`–`0.46`, Wilson-95
  intervals straddling `0.39`) with **zero** wrong recoveries, exercising the
  `±` recovery and verification. A toy cannot establish production-scale cycle
  survival; that is analytic/reserved (§6).
* **mont_and_batchinv.** A reference Montgomery product `a*b*R^{-1} mod m` is
  correct for several moduli, and a simultaneous (batched) inversion equals the
  vector of individual inverses (all checks pass).

Toy scale only: evidence for the mechanism, the birthday at the `0.39` budget,
`±` recovery, and arithmetic — not production curve behaviour, instruction
counts, memory, cycle survival, or the `r ~ 2^256` heuristic value.

## 8. Memory, preprocessing, scope and comparison

Peak memory is the DP store and sort buffers:
`memory_log2_bytes = 99.704299`, deterministic and **unscored** (memory carries
no scalar contribution or tie-break). Preprocessing (adder and doubled-point
tables, `m` starts) is `2^32.024331` target-group-operation equivalents,
included in `time_log2`. Nonuniform advice is `0` bytes.

Generic attack; the `sqrt(2)` is the standard negation speedup. The field costs
are conservative (`M = 160` vs the frontier's `~139`), so this ledger is a
deliberate upper edge of the honest floor, not a tightest-possible count. It
does **not** reach the accepted frontier `127.234797`, which uses the same
negation-class + DP family with a tighter `~139`-instruction multiply and
per-step additions folded toward the reference 6M convention; both are honest
readings and the `~0.5`-bit gap is precisely that accounting difference. It also
does not adopt the sub-127 cluster (`~124.6`, aburan28/kaankolcu, in review):
those obtain their advantage from per-`X` label tables on a mined-pair comb over
a **reused base-point set**, which amortizes precomputation structural to a
fixed base across instances; under the single-fresh-target rule
("Precomputation is charged in full without amortization over future targets")
that advantage does not transfer to one cold target, so the generic single-target
floor remains near `127.2–127.8`. Not a best-possible or practical attack.

## 9. Limitations and disclosed heuristics

* The van Oorschot–Wiener / random-mapping heuristic and the class-space
  birthday (negation `sqrt(2)`) are standard but not theorems for this walk; the
  measurement is toy-scale.
* The **main residual heuristic** is §6.2: the history-dependent 2-cycle escape
  can leave a vanishing fraction of trail merges unresolved; it is bounded by
  `2^-12` per useful collision and reserved in `rho_res = 1.03`, mirroring the
  accepted frontier's conditional "unresolved-merge" treatment. It is a
  conditional-model reserve, not a confidence interval.
* `M = 160`, `A = 16` are conservative analytic bounds with margin, verified
  functionally for both moduli `p` and `r` by the experiment.
* Memory is astronomical (`2^99.7` bytes), deterministic and unscored.
* Quantum algorithms, oracles with uncharged construction, and amortization over
  future targets are out of scope.

## 10. References and provenance

van Oorschot–Wiener, *J. Cryptology* 12 (1999); Wiener–Zuccherato, SAC '98
(1999) (negation `sqrt(2)`); Pollard, *Math. Comp.* 32 (1978); Teske, *Math.
Comp.* 70 (2001); Bos–Kleinjung–Lenstra, CRYPTO 2010 / Bernstein–Lange–Schwabe,
LATINCRYPT 2011 (fruitless-cycle handling with the negation map); Montgomery,
*Math. Comp.* 48 (1987) (simultaneous inversion); Koç–Acar–Kaliski, *IEEE Micro*
16(3) (1996) (CIOS); RFC 9380 §5 (bounded-bias sampling). This submission reuses
the arithmetic-ledger method, the `±` recovery identities, and the experiment
methodology of my own prior submissions `48e43c3b` (v16, x-detection full-memory
line) and `c75a658c`/`1d37d187` (negation-class / DP line), whose documented
rejection grounds motivated the fixes in §6; those are declared as dependencies.
No code, proof, or ledger from another solver is reused.
