# p256-ecdlp: batched parallel rho, x-coordinate detection by radix sort (v16)

Status: ready for independent review. A classical generic Pollard's-rho
for P-256 at `time_log2 = 129.908321`. It obtains the negation `sqrt(2)`
speedup (Wiener-Zuccherato 1999) **without** a negation-class walk, and
makes collision detection **fully deterministic**, so it avoids every
objection my earlier batched attempts drew. Normative parameters from
`target-profile.json` (SHA-256-bound in `claim.json`): `a=p-3`, `b`, `p`,
`r`, generator `P`; `r` prime, `bit_length(r)=256`.

## 0. Design, and why it avoids the prior objections

My batched attempts were rejected for two disjoint families of problems:
a distinguished-point family with **random** detection costs charged at
expectations (`e740be81`, `1d37d187`: restart counts, trail-length tails,
table occupancy -- "expectation is not an upper bound"), and a
negation-class family with **walk-level** correctness flaws (`c75a658c`:
fruitless cycles beyond length 2, and a history-dependent escape that
broke trail merging). This construction removes both families at once:

- **Plain walk (no negation class).** The walk `X -> X + R_{h(X)}` is a
  pure deterministic function of the current point: no sign
  canonicalization, no fruitless-cycle escape, no history. There are no
  fruitless cycles beyond the ordinary rho structure, so the
  negation-class objections cannot arise.
- **The `sqrt(2)` speedup comes from the detection criterion, not the
  walk.** Collisions are detected on the x-coordinate: a match
  `x(P_i)=x(P_j)` means `P_i = +-P_j`, and both cases recover `x`. The
  x-coordinate space has `(r-1)/2` values, so by the birthday bound
  x-collisions occur after `T_neg = sqrt(pi*(r/2)/2)` steps -- `sqrt(2)`
  fewer than full-point rho -- with a plain walk.
- **Deterministic detection (no distinguished points).** Every visited
  `(x~, y~, c, d)` is stored; after the fixed `T_neg` steps the records
  are radix-sorted by `x~` and scanned once for an adjacent equal-`x~`
  pair. The budget is exactly `T_neg`; the store is exactly one record
  per step; the radix sort is input-independent `O(T_neg)`; detection is
  exact (no loss). Every cost is a deterministic hard bound -- there is no
  restart count, trail tail, table-occupancy, or detection-loss random
  quantity to bound. The price is astronomical but unscored memory
  (Section 5), of the same order as this repository's accepted BSGS
  control.

This construction's two predecessors, `ae8ffe8b` and then `993c8068`, were
each rejected for a single residual accounting point, both now fixed:
(i) `ae8ffe8b`'s exceptional-addition cost was a probabilistic `2^60`
reserve -- replaced (from `993c8068` on) by **deterministic** handling (the
exceptional output is a precomputed `[2]R_j` or infinity, selected in
`O(1)` and charged on every step, Section 1/4), so no reserve, abort, or
expected-count argument enters the work bound; (ii) `993c8068`'s
radix-sort per-record constant was not completely counted at production
width (the review noted bucket-counter carries, offset write-back,
loop-control, source-address progression, and multiword byte addresses
were missing) -- now a **complete multiword count** itemizing every one of
those (Section 4), charged with a `>= 65%` margin over the derived
`930`/record. The success analysis, recovery correctness, and arithmetic
were accepted in both reviews and are unchanged.

## 1. Construction

Classical, generic, cold attack. `m = 2^16` walks run in parallel (van
Oorschot-Wiener sense; all work summed, Section 2), so one field inversion
serves all `m` per round.

**Montgomery domain.** `P`, `Q`, the table points are converted once to
Montgomery form (`x~ = xR mod p`); all coordinates stay in Montgomery form
throughout (no per-step conversion). The partition index is `x~ mod k`.

**Sampling.** Each scalar uniform in `[0,r)` is `384` random bits reduced
once mod `r` (bias `<= 2^-128`; RFC 9380). **Table.** `k = 20` (Teske
2001). `R_j = [a_j]P + [b_j]Q`.

**Walk.** Each walk holds a full point `X` and `(c,d) mod r` with
`X = [c]P + [d]Q`; step `j = x~ mod k` (`0` at infinity),
`X <- X + R_j`, `c += a_j`, `d += b_j (mod r)`. All `m` walks advance one
step per round, and the round's `m` denominators `x_{R_j}-x` are inverted
by one Montgomery simultaneous inversion (Montgomery 1987: `3(m-1)` mults +
one inversion), amortized `3M + I/m` per walk (`I/m < 4`).

**Zero denominators are handled deterministically, with no reserve.** A
zero denominator occurs exactly when `x_i = x_{R_j}`, i.e. `X_i = +-R_j`,
in which case `X_i + R_j` is either `[2]R_j` (if `X_i = R_j`) or the point
at infinity (if `X_i = -R_j`) -- a value that does **not** depend on an
inversion. The `k = 20` doubled points `[2]R_j` are precomputed once at
setup (Section 4). Every step, for every walk, after the zero-check the
output is a conditional select among {the batched-inversion result, the
precomputed `[2]R_j`, the point at infinity} driven by the zero-check and a
`y~` comparison (`~8` instructions, charged on **every** step regardless of
whether the exceptional case occurs, Section 4). The zero walk is excluded
from the batch product (its slot set to `1`, the standard
batch-inversion-with-zeros), so the shared inversion stays correct. There
is thus a deterministic per-step cost and no probabilistic reserve, no
abort, and no bound on an expected count: the exceptional output is a
precomputed constant selected in `O(1)`. Every visited point's
`(x~, y~, c, d)` is appended to memory.

**Detection and recovery.** After exactly `T_neg` steps, radix-sort the
stored records by the 256-bit key `x~` and scan: an adjacent pair with
equal `x~` is `P_i = +-P_j` (decided by comparing `y~`). If `y~_i = y~_j`
(`P_i=P_j`): `x = (c_i-c_j)(d_j-d_i)^{-1} mod r`. If `y~_i != y~_j`
(`P_i=-P_j`, i.e. `[c_i+c_j]P+[d_i+d_j]Q = O`): `x =
-(c_i+c_j)(d_i+d_j)^{-1} mod r`. Each candidate is verified `[x]P =? Q`
before returning, so an unusable collision (`d`-sum/difference `0 mod r`)
is discarded, never mis-reported. `x=0` is returned at decode.

## 2. Work budget and success probability

The x-coordinate space has `(r-1)/2` values; under the standard
random-mapping / van Oorschot-Wiener heuristic the `m` walks' visited
points have x-coordinates that behave like uniform samples from it, so an
x-collision appears by the birthday bound after `T_neg` total steps summed
over walks (`m` gives wall-clock speedup, no `sqrt(m)` work penalty):

```text
T_neg = ceil(sqrt(pi*(r/2)/2)) = 301567395787023515685290638694603603054   (200-dp, up)
Pr[x-collision] ~= 1 - exp(-pi/4) = 0.5440618722340038...   (ideal)
```

The **claimed lower bound is the required `0.39`** (heuristic estimate
`0.5441`), cleared with margin. Disclosed, not proven for this
deterministic walk; the `sqrt(2)`-from-x-detection is the standard
negation speedup (Wiener-Zuccherato 1999), here with a plain walk.

**Measurement** (`experiment.py`, Section 7). The exact construction
(m=8 parallel lockstep plain-rho walks, shared Montgomery batch inversion,
x-coordinate detection with both `+-` recovery cases, each candidate
verified `[x]P=Q`) with the budget capped at **exactly** `T_neg` total
point evaluations, on five fixed verified prime-order curves (orders
`1033,991,3019,4987,9973`): measured success `0.5425, 0.495, 0.5525,
0.520, 0.5525` -- every curve above `0.39` with margin, clustered at
`0.5441` -- **zero** wrong recoveries (the `+-` recovery and the
`[x]P=Q` verification are exercised). Full-memory exact detection in the
experiment is equivalent to the production store+sort+scan (both detect an
x-collision exactly). Toy scale only.

## 3. Field-arithmetic ledger

Scalar AArch64 instruction-equivalents, `s=4` limbs of 64 bits; `C_div=1000`.
- **`A = 32`**: 256-bit modular add/subtract (carry-correct, derived and
  simulation-verified in my predecessor submissions).
- **`M = 400`**: Montgomery CIOS multiply, `s=4` (`2s^2+s=36` limb-mults,
  `4s^2+4s+2=82` adds + one conditional subtraction; Koc-Acar-Kaliski
  1996; analytic `~246-328`, `400` conservative). One `M` serves `p` and
  `r`; `experiment.py` verifies it for both.
- **`I = 238208`**: Fermat inverse `= 2*256*(M+64)+128*(s+1)`.
- **`C_pt = I + 16M + 33A + 4096 = 249760`**: non-batched affine
  add/doubling (33rd `A` is the `a=-3` term), used only to bound
  setup/verification scalar multiplications.

## 4. Total computation

`m = 2^16`. Per round (all `m` walks advance one step):

| Component | Formula | Instruction-equivalents |
| --- | --- | ---: |
| Batched inversion (one shared) | `3(m-1)M + I` | 78880208 |
| Differences `x_{R_j}-x` | `m*A` | 2097152 |
| Finish each addition (`3M+5A`) | `m*(3M+5A)` | 89128960 |
| Bookkeeping `c,d += a_j,b_j mod r` | `m*2A` | 4194304 |
| Partition `x~ mod k` | `m*16` | 1048576 |
| Store `(x~,y~,c,d)` | `m*16` | 1048576 |
| Zero-denominator check + deterministic exceptional select (`[2]R_j`/infinity) | `m*8` | 524288 |
| **Per round** | | **176922064** |

```text
rounds = ceil(T_neg/m) = 4601553280441643000569009989846857
R_walk = rounds * 176922064 = 814116303981706311211822421840324984352848
```

**Radix sort of the `T_neg` records, completely counted with multiword
arithmetic.** The sort moves (key, pointer) pairs -- the 256-bit `x~` key
(4 words) plus a 128-bit record index (2 words), `6` words = `48` bytes --
not the full records, then a final pass gathers. `16` passes (256-bit key,
16-bit radix, `2^16` buckets). Because there are `~2^127.8` records, every
index, counter, offset, and byte address is multiword: record indices and
bucket counts/offsets are 2-word (`128`-bit, counts `<= T_neg`), and byte
addresses into the `T_neg*48 ~ 2^133`-byte pair arrays are 3-word. All of
the following are counted (the specific items a prior review flagged --
counter carries, offset write-back, loop control, source-address
progression, and multiword byte addresses -- are itemized):

- **count sub-pass**, per record: advance the 3-word source byte address
  by `48` (add-with-carry, `3`); load the digit's key word (`1`), extract
  the 16-bit digit (shift+mask, `2`); form the 2-word-counter address
  `base + digit*16` (`digit*16` shift `1`, 3-word add `3` = `4`); load the
  2-word counter (`2`), increment with carry (`ADDS;ADCS`, `2`), store it
  back (`2`) = `6`; 2-word loop counter decrement + compare + branch (`3`).
  Total `3+3+4+6+3 = 19`.
- **scatter sub-pass**, per record: advance 3-word source address (`3`);
  load key word + extract digit (`3`); form the 2-word-offset address and
  load the offset (`4+2 = 6`); compute the 3-word destination byte address
  `pair_base + offset*48` (`offset*48` multiword multiply-by-constant `4`,
  3-word add `3` = `7`); move the 6-word pair (`6` load + `6` store = `12`);
  increment the offset (2-word, `2`) and **write it back** to the bucket
  array (`2`) = `4`; loop control (`3`). Total `3+3+6+7+12+4+3 = 38`.
- Per pass `= 19 + 38 = 57`/record; the `2^16`-bucket prefix-sum and array
  clear per pass are `~2^18` total, negligible against `T_neg`.
- **16 passes** = `912`/record.
- **final scan + gather**, per record: advance 3-word address (`3`), load
  this key (4 words, `4`), compare to the previous key held in registers
  (`4`), loop control (`3`) = `14`; on an equal-key pair (rare) dereference
  both pointers (3-word address formation + load the two 16-word records),
  decide `+-` by `y~`, and flag a recovery candidate, amortized `<= 4`.
  Total `<= 18`/record.

Complete derived total `<= 912 + 18 = 930`/record; charged **`1536`**/record
(a `>= 65%` margin over the complete count), so no omitted multiword
operation can exceed the charge.

| Phase | Formula | Instruction-equivalents |
| --- | --- | ---: |
| Main walk (`R_walk`) | `rounds * 176922064` | 814116303981706311211822421840324984352848 |
| Radix sort + scan of `T_neg` (key,ptr) pairs (`1536`/record, complete multiword count) | `1536 * T_neg` | 463207519928868120092606421034911134290944 |
| Table + `m` initial starts + `k` precomputed `[2]R_j` | `(60+2m)*512*C_pt + 40*C_pt` | 16768792490240 |
| Setup | fixed | 16777216 |
| Verification (`[x]P =? Q`) | `4*256*C_pt + 2^24` | 272531456 |
| Final recovery (one inversion mod `r`, `+-` case) | `I+64` | 238272 |
| **Total `R`** | | **1277323823910574431304428842892005200680976** |

No reuse credit. Every row is a **deterministic** hard bound: the budget is
exactly `T_neg` steps; the per-step exceptional handling is a fixed
`O(1)` precomputed-constant select charged every step (no reserve, no
abort, no expected-count dependence); the radix sort and scan are
input-independent with the per-record constant derived above. Entire `R`
charged `R/C_div`:

```text
time_log2          = ceil_6dp( log2(R/1000) )                        = 129.908321
preprocessing_log2 = ceil_6dp( log2((16768792490240+2^24)/1000) )     = 33.965062
```

Score `= 129908321 / 1000000 = 129.908321`. The integers are the audit
authority.

## 5. Memory (deterministic hard bound)

The attack stores one `128`-byte record `(x~,y~,c,d)` per step for `T_neg`
steps, plus a `48`-byte (key,pointer) entry per record and its sort output
buffer (`2*T_neg*48`). This is a deterministic hard bound (one record
written per step, exactly `T_neg` steps), not an expectation:

```text
memory_log2_bytes = ceil_6dp(log2(T_neg*128 + 2*T_neg*48 + 2^17*128 + 2^20)) = 135.633103
```

astronomical and mandatory for full-memory detection, of the same order as
this repository's accepted BSGS control (`2^136` bytes); memory carries no
scalar contribution or tie-break and is unscored.
`nonuniform_advice_log2_bytes = 0`.

## 6. Scope and comparison

Generic attack. The `sqrt(2)` is the standard negation speedup, obtained
from x-coordinate detection with a plain walk. Detection is deterministic
(full-memory radix sort), matching the accepted BSGS baseline's
"build/sort/scan" methodology. It does **not** reach the track frontier
(`~124.656`, aburan28/kaankolcu), whose per-X LDEC label tables on a
mined-pair comb make each step a few table loads; that advantage amortizes
precomputed tables over a fixed reused base-point set and does not transfer
to a walk whose base point changes each step. Reaching it would require
building on their published comb/LDEC package. Not a best-possible attack.

## 7. Experiment (toy-scale / functional-correctness only)

One `experiment.py`, reading `{"rho_trials":int,"mont_trials":int}`.
- `xdetect_success`: the exact construction with x-coordinate detection
  (both `+-` recovery cases, each candidate verified `[x]P=Q`) at budget
  exactly `T_neg` on five verified prime-order curves; per-curve success vs
  `0.39` and the ideal, and wrong count.
- `montgomery_and_batchinv`: CIOS Montgomery multiply correct for `p` and
  `r`; batch inverse equals individual inverse.
Default `{"rho_trials":400,"mont_trials":200}` runs in about one second.
Establishes toy-scale success `>= 0.39`, correct `+-` recovery, and
arithmetic correctness; not production behavior, instruction cost, memory,
or the heuristic at `r~2^256`.

## 8. Limitations and disclosed heuristics

- The van Oorschot-Wiener / random-mapping heuristic and the x-space
  birthday (negation `sqrt(2)`) are standard but not theorems for this
  walk; the measurement is toy-scale.
- `M=400` is an analytic textbook-CIOS bound with margin, verified
  functionally, conservative.
- `384`-bit sampling bias `<= 2^-128`. The equal-x exceptional addition is
  handled deterministically (precomputed `[2]R_j`/infinity, charged every
  step), not by a reserve. The unusable-collision (`d`-sum/difference `0`)
  case is caught by the `[x]P=Q` verification and discarded, never
  mis-reported (the experiment shows zero wrong recoveries).
- Memory is astronomical (deterministic, unscored). Does not reach the
  frontier `~124.656`; its comb/LDEC advantage is not transferable to a
  clean rho (Section 6).

## References

- P. van Oorschot, M. Wiener, J. Cryptology 12 (1999). M. Wiener, R.
  Zuccherato, "Faster attacks on elliptic curve cryptosystems", SAC '98
  (1999) (negation sqrt(2) via x-coordinate). J. Pollard, Math. Comp. 32
  (1978). P. Flajolet, A. Odlyzko, EUROCRYPT '89 (1990). E. Teske, Math.
  Comp. 70 (2001). P. Montgomery, Math. Comp. 48 (1987). C. Koc, T. Acar,
  B. Kaliski, IEEE Micro 16(3) (1996). RFC 9380 Sec 5.3. HAC Sec 3.6.

Construction, accounting and empirical support are complete above and in
the packaged experiment; `experiment.py` reproduces Sections 2 and 3.
