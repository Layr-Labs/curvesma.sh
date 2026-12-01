# p256-ecdlp: batched parallel rho, x-coordinate detection by radix sort (v14)

Status: ready for independent review. A classical generic Pollard's-rho
for P-256 at `time_log2 = 129.443807`. It obtains the negation `sqrt(2)`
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
one inversion), amortized `3M + I/m` per walk (`I/m < 4`). Zero
denominators (equal-`x~`, probability `< k/p ~ 2^-251` per step) are
skipped from the batch and that walk uses the ordinary law; expected count
over the attack `< 2^-123`, covered by a reserve (Section 4). Every
visited point's `(x~, y~, c, d)` is appended to memory.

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
| Zero-denominator check | `m*2` | 131072 |
| **Per round** | | **176528848** |

```text
rounds = ceil(T_neg/m) = 4601553280441643000569009989846857
R_walk = rounds * 176528848 = 812306899606984170117710678008157362630736
```

| Phase | Instruction-equivalents |
| --- | ---: |
| Main walk (`R_walk`) | 812306899606984170117710678008157362630736 |
| Radix sort of `T_neg` records by 256-bit `x~` (16 passes @ 16-bit radix, `~22` instr/record/pass) | 106151723317032277521222304820500468275008 |
| Scan + `+-` sign decision + candidate flag | 7237617498888564376446975328670486473296 |
| Table + `m` initial starts | 16768787495040 |
| Setup | 16777216 |
| Verification (`[x]P =? Q`) | 272531456 |
| Final recovery (one inversion mod `r`, `+-` case) | 238272 |
| Exceptional-case reserve (`2^60`; union bound: `P(any equal-x event) <= T_neg*k/p ~ 2^-123`) | 1152921504606846976 |
| **Total `R`** | **925696240422905012015381111095602001268000** |

No reuse credit. Every row is a deterministic hard bound: the budget is
exactly `T_neg` steps; the radix sort and scan are input-independent
`O(T_neg)`; the only random event is a zero denominator, union-bounded
above and covered by a `2^60` reserve (astronomically more than the
`2^-123` expected count). Entire `R` charged `R/C_div`:

```text
time_log2          = ceil_6dp( log2(R/1000) )                       = 129.443807
preprocessing_log2 = ceil_6dp( log2((16768787495040+2^24)/1000) )    = 33.965061
```

Score `= 129443807 / 1000000 = 129.443807`. The integers are the audit
authority.

## 5. Memory (deterministic hard bound)

The attack stores one `~192`-byte record per step for `T_neg` steps, plus
an equal-size radix-sort output buffer: exactly `2*T_neg` records. This is
a deterministic hard bound (one record written per step, exactly `T_neg`
steps), not an expectation:

```text
memory_log2_bytes = ceil_6dp(log2(2*T_neg*192 + 2^17*192 + 2^20)) = 136.410711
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
- `384`-bit sampling bias `<= 2^-128`. The equal-x exceptional event and
  the unusable-collision (`d`-sum/difference `0`) cases are
  union-bounded/verified, never mis-reported (the experiment shows zero
  wrong recoveries).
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
