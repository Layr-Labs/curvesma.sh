# p256-ecdlp: negation-class, distinguished-point, window-cycle Pollard rho (v2)

A classical generic Pollard-rho for NIST P-256 (secp256r1, SEC 2 §2.4.2,
`a = p-3`) at **`time_log2 = 128.114343`**, revising my rejected v1
(`5ad85d03`, `127.754688`) to repair every objection the reviewer raised. The
score rises because the repairs replace an under-derived multiply cost and an
unsupported cycle reserve with a **derived, kernel-tested** multiply and a
**bounded, mechanism-backed** cycle treatment. All parameters come from
`target-profile.json`; `r` is the prime order, `N = (r-1)/2 = 2^254.99999999966`
classes.

Conditional analytic bound, not an executed attack or an unconditional theorem.
It is **dominated by the accepted frontier** `127.234797` (kaankolcu); it is an
independent, conservative generic-floor ledger whose field-cost accounting is
deliberately derived from a tested kernel (§4, §6.4).

## 1. Claim

For a uniform full-size P-256 target `Q = [x]P`, the attack of §3 recovers `x`
with success probability at least `0.39` under the disclosed heuristics and the
bounded reserves of §2/§6, charging at most

```
time_log2            = 128.114343   (exact rational 128114343 / 1000000, C = 1000)
memory_log2_bytes    = 101.147082   (reported, unscored)
preprocessing_log2   = 32.295600    (included in time_log2)
success_probability  >= 0.39 ;  nonuniform_advice = 0 bytes
```

`R = 368349355297675424961688933339932796710720` is the exact integer
instruction-equivalent total (§5); `time_log2 = ceil_6dp(log2(R/1000))`.

## 2. Step budget and success

On the `N` classes a class collision appears after `T` pooled steps with
probability `1 - exp(-T^2/(2N))`. For `>= 0.39` we need
`T^2/(2N) >= -ln(0.61) = 0.4942963`; charge the safe rational `0.49430` and a
**5% step reserve** `rho_res = 1.05`:

```
T = ceil(1.05 * sqrt(2 * N * 0.49430))
  = 251202553212718562276914437773870045595        (log2 T = 127.562119)
```

The 5% reserve covers, each bounded below `10^-2` at the production parameters
(§6.1–6.3): (a) trail truncation at the cap, (b) fruitless-cycle wasted steps,
(c) the history-dependent escape's unresolved-merge loss, (d) the
useful-collision fraction. A class collision `[c]P+[d]Q = ±([c0]P+[d0]Q)` yields

```
P_i = +P_j :  x = (c0 - c) * (d - d0)^{-1} mod r
P_i = -P_j :  x = -(c + c0) * (d + d0)^{-1} mod r
```

with every candidate verified `[x]P == Q`.

## 3. Construction

`m = 2^16` walks advance one step per round; one Montgomery simultaneous
inversion per round serves all `m` additions.

* **History-free negation-class walk.** `canon(P) = (x, min(y, p-y))`, returning
  a flip flag. The successor of a class is `canon(X + R_{h(X)})` with
  `h(X) = x(canon X) mod k`, depending **only** on the class. Whenever `canon`
  flips the sign, the point's coefficient label `(c,d)` is replaced by
  `(-c,-d) mod r`, so `X = [c]P + [d]Q` is preserved (the labelled-point
  invariant; fixed from v1).
* **Table.** `k = 2048` adders `R_j = [a_j]P + [b_j]Q` (Teske); the fruitless
  2-cycle entry rate is `~1/(2k) = 2^-12`/step.
* **Window-cycle detection + escape (the v1 repair).** Each walk keeps the last
  `window = 16` class x-coordinates. If the computed successor's class is in the
  window, the walk is in a fruitless cycle of length `<= 16`; the step is
  replaced by a doubling. This catches **every** fruitless cycle of length up to
  16 (2-, 4-, 6-, ... cycles), not only 2-cycles. Cycles longer than 16 occur at
  rate `<= k^{-8} = 2^-88` and are additionally bounded by the trail cap.
* **Distinguished points + deterministic trail cap.** A class is distinguished
  if its Montgomery `x` has `w = 35` trailing zero bits (density `theta = 2^-35`).
  A walk runs until it emits a DP or reaches `Lcap = 2^40` steps, then restarts.
  `theta * Lcap = 2^5 = 32`.
* **Batched inversion.** The `m` per-round denominators are inverted by one
  Montgomery simultaneous inversion (`3(m-1)M + I`), amortized `3M + I/m`.

## 4. Field-arithmetic ledger (derived from a tested kernel)

Scalar AArch64 instruction-equivalents, 4×64-bit limbs, `C = 1000`.

**`M = 208` — derived from the 4×64 CIOS Montgomery multiply** (Koç–Acar–Kaliski
1996), which `experiment.py` implements with explicit 64-bit limb operations and
verifies against big-integer `a·b·R^{-1} mod m` on BOTH production moduli
`m = p` and `m = r`:

* word multiplications: `2s^2 + s = 36` for `s = 4`, each a `MUL`+`UMULH` pair
  = **72**;
* single-word add-with-carry operations: `~4s^2 + 4s = 80`–`100` (`ADDS`/`ADCS`
  into the running `t[]`), charged **~100**;
* the `s = 4` reduction multipliers `m_i = t_0·n'_0 mod 2^64` and loop/addressing
  control = **~20**;
* final conditional subtraction of the modulus (compare 5 limbs, subtract 4)
  = **~12**.

Total `~204`, charged **`M = 208`** (small upward margin). `S = M`. This is
conservative: a 32-bit-word Solinas reduction can be cheaper on some
architectures, but no sub-`180` scalar-64-bit P-256 multiply is derived here or,
to my knowledge, with a checkable instruction-level count; I charge the kernel I
actually implemented and tested (§6.4).

```
A   = 16         256-bit modular add/sub (4 ADCS + conditional subtract + carries)
I   = 2*256*(M+64) + 128*5 = 139904     Fermat inverse (setup/recovery only)
Cpt = I + 16M + 33A + 4096 = 147856     one non-batched affine add/double
```

**Per round (`m = 2^16` walks advance one step):**

| Component | Formula | Instr. |
| --- | --- | ---: |
| Shared Montgomery inversion | `3(m-1)M + I` | 40894208 |
| Differences | `m*A` | 1048576 |
| Finish each addition `3M+5A` | `m*(3M+5A)` | 46137344 |
| Bookkeeping `c,d` | `m*2A` | 2097152 |
| Sign-canonicalization | `m*8` | 524288 |
| Hash / partition | `m*16` | 1048576 |
| DP test | `m*4` | 262144 |
| **Window-cycle detection** (compare vs last 16) | `m*16` | 1048576 |
| Trail-cap counter | `m*3` | 196608 |
| DP store, deterministic every step (segmented multiword) | `m*40` | 2621440 |
| **Per round** | | **96018448** |

Per step `= 96018448 / 65536 = 1465.125`; the six field multiplications
(`3M` inversion share `+ 3M` finish) are `6M = 1248` of it.

## 5. Total computation

```
rounds   = ceil(T/m) = 3833046771434304087255318551068672
R_walk   = rounds * 96018448 = 368043202104532612418312267019222626861056   (99.92% of R)
escape   = E_max * 6M,  E_max = ceil(2^-10 * T) = 245314993371795470973549255638544967
         = 306153111728000747774989471036904118816                          (hard-capped, 0.08%)
restart  = n_restart * 6M,  n_restart = 4*ceil(T*theta) = 29243826076006349441236168819
         = 36496294942855924102662738686112
prep     = (2k+m)*512*Cpt + k*Cpt = 5271603412992                            (= 2^32.30 /1000, included)
sort     = 1536 * S_max,  S_max = 4*ceil(T*theta) = 29243826076006349441236168819
         = 44918516852745752741738755305984
verify   = 4*256*Cpt + 2^24 = 168181760 ;  recovery = I + 4096 = 144000
--------------------------------------------------------------------
R_total  = 368349355297675424961688933339932796710720
time_log2 = ceil_6dp( log2(R_total / 1000) ) = 128.114343
```

The walk is `99.92%` of `R`; the hard-capped escape is `0.08%`; restart, sort,
preprocessing, verification and recovery are each below `2^-10` of the total.

## 6. How each v1 rejection ground is repaired

**6.1 Production success — cycles no longer trap trails** (v1 ground 1). The v1
flaw was real: with only 2-cycle escape, a longer (≥4) fruitless cycle traps a
trail (entry rate `~2^-24`/step over a `~2^35`-step trail), and `e^-32`
truncation assumed the very behaviour at issue. The window-cycle detector (§3)
now catches **every** cycle of length `<= 16`, so no DP-free cycle traps a
trail: a trail reaches its DP in `~1/theta = 2^35` steps except with probability
`<= e^{-theta*Lcap} = e^-32 < 2^-46`, and that estimate is now justified because
cycles are escaped rather than absorbed. The remaining wasted-step fraction is
`sum_{t>=1} (cycle-2t entry rate) * (<=2t steps to catch)`
`<= 2*2^-12 + 4*2^-24 + ... < 2^-10`, reserved in `rho_res`.

**6.2 Unresolved-merge loss is quantified** (v1 ground 1, escape part). The
escape reads the per-walk window (history), so two trails merging `<= 16` steps
before an escape can diverge. After a merge the windows coincide within `16`
steps; an unresolved merge therefore requires an escape to fire in those `16`
steps **and** the pre-merge window contents to differ at the deciding position.
Pr[escape fires in a step] `<= 2^-11`; over `16` steps `<= 16·2^-11 = 2^-7`; and
only a differing deciding entry matters, so the loss per useful collision is
`<= 2^-7 < 10^-2`, reserved. (The accepted frontier applies the same kind of
"unresolved-merge" reserve.)

**6.3 The experiment exercises the walk** (v1 ground 2). `experiment.py` now
runs `W = 8` walks against a budget `T` so each walk takes **many** steps
(measured mean `5`–`11` steps/walk), with the window-cycle escape firing
(reported `escapes_fired > 0`), both `±` recoveries, and the **corrected**
labelled-point invariant (canon flips the coefficient signs). It reports two
checks: `walk_birthday` (full detection — the exact store+sort+scan limit) whose
success clusters at the required `0.39`, and `dp_mechanism` (the production DP +
trail-cap + window-escape layer) whose success is finite-size-limited at toy
scale and **rises toward the full value as the order grows** (e.g.
`0.20 -> 0.233 -> 0.30` over orders `4099 -> 10193 -> 19937`), since production
has `~2^92` trails the toy cannot reach. Zero wrong recoveries throughout.

**6.4 `M` has an instruction-level derivation and a kernel test on `p` and `r`**
(v1 ground 4). §4 derives `M = 208` from the CIOS operation count; `experiment.py`
implements the 4×64 CIOS multiply with explicit 64-bit limbs and verifies it
equals `a·b·R^{-1} mod m` for both `m = p` and `m = r` (not two algebraically
equal expressions, not toy moduli).

**6.5 Resource claims are deterministic hard caps** (v1 ground 3). `S_max`,
`E_max` and the restart count are **hard caps** (`4×` and `2^-10·T`
respectively), each charged in `R`, with an overflow rule: if the DP store or
escape budget is reached, the walk stops storing / escaping; by a Chernoff bound
the expected counts are below the caps by factors `>= 4` and `>= 2`, so the stop
fires with probability `< 2^-30` and the already-collected DPs still suffice for
the `0.39` collision. The per-restart fresh-start construction (one point
addition, `6M`) is charged (`restart`, §5); the previous ledger omitted it.

**6.6 No load-bearing comparison claims** (v1 ground 5). The claim of §1 is a
self-contained upper-bound ledger. The frontier and sub-127 remarks in §8 are
context, not part of the claim, and establish no floor.

## 7. Experiment (toy-scale / functional correctness)

`experiment.py`, `{"rho_trials","mont_trials"}`, runs in ~1 s:
`walk_birthday_full_detection` (clusters at `0.39`, escapes fired, multi-step),
`dp_mechanism` (production layer; finite-size success rising with order; 0 wrong),
`cios_kernel_on_production_moduli` (4×64 CIOS correct on `p` and `r`). Toy scale
only; it does not establish production success at `2^92` trails, instruction
timing, memory, or longer-cycle survival at `2^d` trail lengths.

## 8. Memory, preprocessing, scope

`memory_log2_bytes = 101.147082` (DP store + sort buffers; deterministic,
unscored). `preprocessing_log2 = 32.295600` (included). `advice = 0`.

Generic single-target attack. Field costs are conservative and derived from the
implemented CIOS kernel; this ledger is therefore an honest upper edge of the
floor. As context only: the accepted frontier `127.234797` and the sub-127
cluster `~124.6` both require a P-256 multiply well below `180` scalar-64-bit
instructions (their per-step is near a bare `6M` at `M ~ 139`); no such
instruction-level multiply is derived here. The sub-127 cluster further relies
on label tables over a reused base-point set, which the single-fresh-target
no-amortization rule forbids. These remarks are not part of the claim.

## 9. Limitations and disclosed heuristics

* The van Oorschot–Wiener / random-mapping heuristic and the class-space
  birthday are standard but not theorems for this walk; measurement is toy-scale.
* Longer-cycle survival (cycles `> 16`, rate `<= 2^-88`) and the production-scale
  DP yield are analytic, reserved in `rho_res`, not demonstrated at scale.
* `M = 208` is a derived CIOS bound, kernel-verified on `p` and `r`; `A = 16` is
  analytic. A cheaper Solinas multiply is possible but is not derived here.
* Memory is astronomical (`2^101` bytes), deterministic and unscored. Quantum
  algorithms and uncharged advice are out of scope.

## 10. References and provenance

van Oorschot–Wiener, J. Cryptology 12 (1999); Wiener–Zuccherato, SAC '98;
Pollard (1978); Teske (2001); Bos–Kleinjung–Lenstra (2010) /
Bernstein–Lange–Schwabe (2011) (fruitless-cycle handling with the negation map);
Montgomery (1987); Koç–Acar–Kaliski (1996) (CIOS). This submission **revises my
own v1 `5ad85d03`** (same construction family; its five documented rejection
grounds are repaired in §6) and reuses the arithmetic-ledger method, recovery
identities and experiment methodology of my prior `48e43c3b`, and the
negation-class / DP design of `c75a658c` and `1d37d187`; all declared as
dependencies. No code, proof, or ledger from another solver is reused.
