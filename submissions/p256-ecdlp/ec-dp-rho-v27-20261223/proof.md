# p256-ecdlp: gated distinguished-point negation-orbit rho (v27)

No other-harness/competitor code, constants, or ledgers are used; routing is our accepted
v16/v18 hypercube rescaled to dimension 40, TurboSHAKE256 price our accepted v18 itemisation.
Inherited methods credited where used (Pollard rho/DP, negation-orbit folding, Montgomery
SOS/Comba, batch inversion).

## Claim

For uniform `x in [0, r)`, input `Q = [x]P` for the fixed standard NIST P-256 generator `P`, the
classical algorithm below succeeds with probability at least `0.39015` over the uniform
challenge and fresh algorithm coins (derived cold success `0.390400`, margin `2.5e-4` for
losses), with **expected** total work at most `2^126.15` equivalents (`C = 1000` scalar AArch64
instruction equivalents; recomputed `2^126.136804` conservative at 793.3 charged
instructions/step, `2^126.125851` optimistic at 787.3/step without the retained +6 margin;
full-expected ledger 780.05/step scores 126.112505, subs-worst-common 805.3/step scores
126.158464), incl. run gate, preprocessing, DP routing/storage, aborted runs,
verification and output.

Declared bounds (deterministic caps unless labelled expected; arithmetic asserted in experiment
items 10/11/13):

- Peak memory `< 2^101.01` bytes (recomputed `2^101.000000011`: per node table `2^61` B + step
  replica `2^34` B + rings 81x256x64 B + waiter/control allocated `2^18` B + walker arrays
  allocated `2^24` B, x `2^40` nodes; see Memory).
- Preprocessing `< 2^86.2` equivalents deterministic, included (recomputed `2^86.121679`,
  table-zeroing dominated; definition: all work before the gate draw — zeroing, step-table
  build/broadcast, queue/walker init; itemised in Cost ledger: step entry worst 3,461,512
  instructions inside the `2^22`/entry cap, broadcast `2^70.045` instructions over the delivery
  tree).
- Worst-case opened-run work `< 2^129.55` equivalents (recomputed `2^129.534216`: hard cap
  `2^129.5` steps at per-step worst allowance 1024 instructions vs 793.3 charged — the branchy
  worst-case ledger is 847.8/step (kernel handler 12/op, canonical subs 9, parity fold 5,
  dx-handler worst path 4, perturb worst, +6 margin; itemised in Cost ledger and asserted in
  experiment item 2), inside the allowance; margin also covers parity-fold-always (5 vs 3.0
  expected), (4, same as the full check it replaces), perturb maxima, one `dx=0` substitution;
  plus cap DP records at probe-cap worst 26,176/DP `= 2^98.21` equiv, restarts, preprocessing;
  conditional on distinct-orbit step table, irregular probability ~`2^-199`). Hard cap bounds
  worst case regardless of STOP delay.
- Nonuniform advice 0 bytes (step table is generated in charged preprocessing, not advice).
- No total-work function `W(n)`: fixed-size track (accepted v18 P-256 declares none; `W(n)` was
  a Cheon powers-track requirement). All parameters pinned; no applicability range claimed.
- Sensitivity: kernel-dominated (`M=S=160` reference scores 126.551; claim margin covers no
  kernel repricing); hash/routing/per-DP x1000 moves score <10^-6 bits. Every use inventoried in
  Cost ledger. Analytic claim only.

## Problem, orbits, canonical rep

Group order `r`, `log2(r) = 255.999999999664`. Only negation acts: `(x, y) -> (x, -y)` leaves
`x` unchanged. Orbit count `N_o = (r - 1)/2`, `log2 sqrt(N_o) = 127.5000`.

Montgomery representation (pinned): `R = 2^256`, `f(v) = vR mod p`. Every stored field value is
in Montgomery form: walker record `(X, Y) = (f(x), f(y))`, step entry `(RX, RY) = (f(Rx),
f(Ry))`, DP key/descriptor/slot/notice key the 32B little-endian limbs of `X`, all
integer-canonical in `[0, p)`. The kernels compute `MontMul(a,b) = abR^-1 mod p`, so
`MontMul(f(a),f(b)) = f(ab)`, `Sqr(f(a)) = f(a^2)`, and the canonical sub gives `f(a)-f(b) =
f(a-b)` integer-canonical: phases A/B/C are closed in `f`-form (prefix products, Fermat
inversion from `f(1) = R mod p`, `lambda`, `lambda^2`, `X3`, `t`, `Y3`), at the priced `5M +
1S`; no per-step conversion exists or is charged (`lambda^2` via `Sqr` forces `f`-form).
Conversions occur only off the step path, each at most `2M = 266` instructions at the standalone
handler-worst price M=133 below (to `f`-form: `MontMul(v, R^2 mod p) = f(v)` per coordinate;
from `f`-form: `MontMul(V, 1)`): step-table entries and trail starts (inside the per-entry
`2^22` preprocessing cap / `2^20` restart allowance, whose headroom absorbs 268), and the
solver's final plain verification (once). `G`/`Q` `f`-form constants are fixed public constants,
not advice.

Canonical representative `c(P)`: the orbit member with `Y = f(y)` even (parity fold: `tbz
Y0,#0,done; mvn Y0,Y0; subs Y1,p1,Y1; sbcs Y2,xzr,Y2; sbcs Y3,p3,Y3; done` — executed 1 on the
even path, 5 on the odd path, expected 3.0 charged at flip rate 1/2; worst 5. Negate
correctness: limb 0 `p0-Y0 = ~Y0` (`mvn`) with borrow never, since `p0 = 2^64-1` is maximal, so
limb 1 is plain `subs` and limbs 2-3 the `sbcs` chain; no p0 register is held). Exactly one
orbit member qualifies: `p` is odd, so negation sends `Y` to `p-Y` of opposite parity, and `Y =
0` would need `y = 0` (order 2, absent as `r` is odd); `Y = 0` itself is even and stays. No
threshold register is held. Trail-start fold, rewalk flip and collision sign are all by this
parity: a flip negates the coefficients, and the solver's sign for a recovered trail is the
parity-flip parity along the rewalk. Experiment transliterates this limb-for-limb and as exact
text, 6,511 cases/seed incl. `Y = 0` and `Y0 = 2^64-1`, item 2). Likewise the DP test (`X <
2^220`), partition index (low 28 bits of `X`) and DP key (full `X`, 32B) are defined on the
represented integer `X`, tested directly on its limbs at the priced counts. Same `X` iff same
`x` (`f` injective) iff same orbit, exact compare, **no false collisions**, `X = 0` iff `x = 0`
allowed. The distributions of `X` low bits, `X < 2^220` frequency and `Y` flip rate over orbits
are the heuristics stated in Success model / Limitations (`f` permutes `F_p`; measured support
item 12), replacing the former plain-`x` versions at identical prices. ## Algorithm

Parameters: batch `B = 2^16` walkers per node, `2^40` nodes, `m = 2^56` walkers total; step
table `K = 2^28` entries `R_j = alpha_j G + beta_j Q` stored `(f(Rx), f(Ry))` (64B/entry, 16 GiB
replica per node, declared explicitly); distinguished points `theta = 2^-36` (DP iff `X <
2^220`, tested `tst X3_3, #0xfffffffff0000000` on the Montgomery-form top limb); epoch `E =
2^46.7` steps per walker (batch iterations, lockstep).

Gate/cap: draw a fresh 256-bit run seed before preprocessing (step table below) and,
independently, a fresh 128-bit gate value `U` (separate coins, so the gate is independent of the
seed, step table and trails exactly, not by a PRF heuristic); open the run iff `U < floor(g *
2^128)`, `g = 0.390531`, so the opening probability is `g` up to discretisation `< 2^-128`,
absorbed in the `2.5e-4` success margin. Gate charge is one 128-bit compare (`< 2^10`
instructions once, inside the expected total margin). Walk at most `L = 4 sqrt(N_o) = 2^129.5`
total steps (per-walker cap `floor(L/m)`, total cap `>= L - m`, relative deficit `2^-73.5`).
Early-stop overshoot is bounded deterministically in Routing below (stop flood + one in-progress
batch iteration per node + in-flight descriptors, each >34 bits below the claim; detection delay
`<= m/theta` total steps).

PRF (step coefficients and trail starts; not the DP index hash): SHAKE256 (FIPS 202, 24 rounds,
rate 136B, capacity 512), fixed-width input `seed(32B) || domain(1B) || counter`, output 128B
read as two 64B little-endian halves reduced mod `r` (residue counts differ by at most 1 in
`2^512/r`, relative bias `~2^-256`). Domains: `0x01` step, `0x02` trail start — distinct
constructions from the TurboSHAKE256 DP index, no output reuse. Inputs are 38B (step) / 50B
(trail), output 128B, so one permutation per call: 8192 + 256 absorb/squeeze = 8448
instructions/call (accepted v18 SHAKE256 price), charged inside the step-build cap / restart
allowance below, not added separately. Query count at caps: step calls `<= 4K = 2^30`, trail
calls `<= 4 x 2^93.5 = 2^95.5`; generic capacity bound `q^2/2^513 <= 2^-322` at `q = 2^95.5`.
Heuristic: outputs uniform independent for distinct inputs (fixed width + domain byte make all
inputs below distinct by construction). Experiment checks the encodings, field extremes,
domain/attempt separation and this arithmetic (Verification item 7).

### Walk step (batch-affine, phases A/B/C)

Adding walk: partition index `j = X0 & 0xfffffff` from `X` low bits (1 `and`; stored unshifted
in the record, step-entry address `add Rptr, base, j, lsl #6` in phase A), step `c(P) + R_j`.
Coefficients `(a, b)` are not updated per step; recovered by deterministic rewalk from trail
start on DP collision (once, negligible; rewalk reproduces flips/perturbs/ substitutions from
`X` values alone). Trail start: coefficients `(a0, b0)` from PRF input `seed || 0x02 ||
trailID(uint128 LE, stored form incl. tag bit 127) || v(uint8)`, attempt `v = 0..3` in order,
first non-identity start point `a0 G + b0 Q` accepted, converted to `f`-form (<=2M, above), then
canonical-folded on `Y`; a fold flip negates `(a0, b0)` in rewalk bookkeeping). Trail ID
packing: `node(40) | walker(16) << 40 | counter(40) << 56 | 1 << 127`, bits 96..126 zero;
counter starts at 0, increments per trail (incl. epoch discards), monotonic across epochs, and
trails+discards per walker at cap `2^37.5 + 2^26.8 < 2^38 << 2^40`, so no wrap and no ID reuse.
Identity probability per attempt `1/r` up to the `2^-256` reduction bias; all 4 attempts
identity (probability `<= r^-4` per trail, `<= 2^-930` over cap trails) abandons that trail ID
and the walker advances to the next counter — success loss inside the `2.5e-4` margin, no
uncapped loop. Regeneration is exact from `(seed, trail ID)`: replay `v = 0..3`, first
non-identity wins; no accepted-`v` storage. Charge: expected one attempt (PRF 8448 + two scalar
muls `~2^19`) inside the `2^20`/trail restart allowance; worst 4 attempts `< 2^21.03`/trail,
negligible in the worst-case bound at cap trail count. Step coefficients likewise: `(alpha_j,
beta_j)` from `seed || 0x01 || j(uint32 LE, j < K = 2^28) || u(uint8)`, `u = 0..3`, first
non-identity `R_j` accepted, all-4-identity aborts the run in preprocessing (probability `<= K
r^-4 < 2^-995`); regeneration replays `u`, no per-entry attempt storage in the 64B replica.
Construction is one simultaneous (Shamir) pair multiplication `alpha_j G + beta_j Q`, not two
separate scalar muls (two separate Jacobian muls at standalone prices would break the
`2^22`/entry cap at 4 attempts): 256 bit iterations MSB-first, accumulator Jacobian starting at
identity `(1,1,0)`, each iteration one `a = -3` doubling (`4M+6S`, identity-safe at `(1,1,0)`)
plus one complete addition (Renes-Costello-Batina form, charged at a `<= 12M+3S` allowance) of
the addend selected by the `(alpha, beta)` bit pair from `{identity, G, Q, G+Q}` (Jacobian,
`G+Q` precomputed once per run by the same complete addition, `< 2^13` instructions once).
Complete addition makes every degenerate case uniform, with no special-case branch: `alpha =
beta = 0` and `alpha G = -beta Q` give identity (`Z = 0`, detected by limb OR + `cbz`, attempt
rejected and redrawn at `u+1`); exactly one of `alpha, beta` zero is an ordinary single mul; `Q
= G` (`x = 1`) gives addend `G+Q = 2G` and `Q = -G` (`x = r-1`) gives `G+Q = identity`, both
correct by the same formulas. Only the accepted attempt is converted: Fermat inversion of `Z`,
affine `x = X/Z^2, y = Y/Z^3`, then `f`-form conversion `<= 2M` (above), stored `(f(Rx), f(Ry))`
with no parity fold (the fold applies to walker points only; `Ry = 0` is impossible, `r` odd).
Duplicate/same-orbit entries are the distinct-orbit condition of Declared bounds (irregular
probability `~2^-199`); an entry equal to the current walker orbit is the `dx = 0` substitution
above.

- Phase A (forward): `dx = RX - X = f(Rx - x)`, `dy = RY - Y = f(Ry - y)` as canonical subs; `dx
  = 0` test is top-limb only (`cbnz dx3, normal` = 1 expected, handler fallthrough; `dx = 0` iff
  `Rx = x`, and true `dx = 0` always triggers). The rare handler full-checks `dx`
  (`orr`/`orr`/`cbz`, +3, worst path 4 = the full check it replaces): `dx3 = 0, dx != 0`
  proceeds with the original step unsubstituted, semantics identical; `dx = 0` substitutes as
  below. False-trigger rate ~`2^-64`/ step, handler amortised `< 2^-58`/step. Phases A/B/C are
  unrolled x4 (sequential bodies, same live sets; `B = 2^16` divisible by 4, no remainder; loop
  control and record pointer advance once per 4-walker block, offset addressing `[rec+80k]`; the
  prefix accumulator has no rotation period, so no epilogue). `dx = 0` poison (`P = +/- R_j`):
  substitute `R_{j+1}` (repeat, cap `K`) BEFORE batch inversion; used/stored index becomes the
  substituted index. Rare path (~`2/r` per step), amortised negligible. Cap exhaustion: under
  the distinct-orbit step-table condition (Declared bounds; irregular probability `~2^-199`) at
  most one entry shares the current orbit, so substitution succeeds by `j+1` and the cap `K` is
  never reached; exhaustion is possible only in the irregular case, where the trail is abandoned
  (walker advances to the next trail counter) — success loss inside that `~2^-199`, well within
  the `2.5e-4` margin.
- Phase B (prefix): Montgomery batch inversion prefix products (all `f`-form; accumulator starts
  `f(1) = R mod p`, Fermat powering by MontMul/Sqr yields `f`-form inverse). Fermat inversion of
  prefix product amortised 384 field ops x charged M=118 / `2^16` = 0.691 instruction/step
  (charged 0.8; handler-worst 384x124/`2^16` = 0.727, still inside), incl. const/pointer setup,
  kernel.md).
- Phase C (backward): `inv_dx` (1M), `inv_acc` update (1M), `lambda` (1M), `lambda^2` (1S), `Y`
  (1M); total step field ops `5M + 1S`, every operand/result `f`-form. Canonical subs `X3 =
  lambda^2 - X - RX` (2 subs), `t = X - X3`, `Y3 = lambda*t - Y` (branchy canonical subs,
  charged 7.0 expected / 9 worst each, Kernels below). Negation fold on `Y3`: parity layout
  above, expected 3.0 charged. DP test 2 (`tst` + `b.eq` handler), partition `and` 1 (j stored
  unshifted; no `lsl`), dy pointer rematerialisation 1 (`add dy_ptr, dx_ptr, #2^21`, arrays
  pinned parallel `dy_base = dx_base + 2^21`, kernel.md), perturb check expected 1 (below),
  prev-j reload allowance 0.5 (perturb extras total 1.5).
- Perturb rule: `j_new = partition(X3)` after the fold (`X3` unchanged by negation, as `x` is);
  parity flip AND `j_new == j_used` => store `(j_new + 1) & (K-1)` unshifted. This is the exact
  2-cycle condition (unperturbed next step gives `-(c(P) + R_j) + R_j = -c(P)`). Detection in
  phase C only on the negate path. Coefficients negate on fold flip, add step `(alpha, beta)`
  otherwise (rewalk bookkeeping).
- Walker record 80B exact: bytes 0-31 `X` (LE limbs), 32-63 `Y`, 64-71 step index `j` `u64` LE
  stored unshifted (`j < 2^28`; byte offset into the 16 GiB replica is `j << 6`, formed by the
  phase-A shifted-add), 72-79 zero pad; `32+32+8+8 = 80`. `dx/dy/prefix` arrays 32B/walker,
  pinned parallel (`dy_base = dx_base + 2^21`). Roundtrip at production widths in experiment
  item 11 (j extreme `2^28-1`).

### Kernels (priced implementation)

SOS/Comba Montgomery (separated operand scanning, column accumulation; inherited method,
credited above), fully unrolled, sparse `p` limbs `[2^64-1, 2^32-1, 0, 0xffffffff00000001]`,
`-p^-1 mod 2^64 = 1` so reduction row multiplier `m = t_i`.

- Mul charged `M = 118` inlined (standalone expected ~124.75, charged 127, handler-worst 133 at
  the assumed +9/op; claim uses the inlined charged form inside walk/batch loop, `p1/p3`
  hoisted, p0 not materialised, no call/ret: register allocation for phases A/B/C in
  `kernel.md`, item 14). Product 77: column 0 `mul`+`umulh` into the accumulator (2), other 15
  limb products `mul, umulh, adds acc_lo, adcs acc_hi, adc ovf` (5 each). Column accumulators
  rotate `(acc_lo, acc_hi, ovf) = (t_k, t_{k+1}, t_{k+2})`; column 1's `acc_hi` is the
  unmaterialised 0 from column 0 (`adcs acc_hi, hi, xzr`, same count). Exactness: each column
  sum is `< 4*(2^64-1)^2 + carries < 2^130`, and `ovf` captures every carry out of `acc_hi` (one
  `adc` per product, ovf itself `< 4`), so the 9-limb product is exact with `t8 = 0` for
  canonical inputs (exact canonical output asserted on every experiment item-1 case). Reduction
  35: sparse rows, row 0 = 8, rows 1-3 = 9 with the deferred-overflow fold. Row `i`, `m = t_i`:
  `lsr hi32,m,#32; mul lo3,m,p3; umulh hi3,m,p3` (hi3 in x20, not overwriting `m`); rows 1-3
  `adds hi3,hi3,o` folds the previous row's carry (which belongs in limb `i+5` and can itself
  overflow, e.g. `a = b = 2^255-1`; `hi3 <= 2^64-2^32` since `p3 = 0xffffffff00000001`, so `hi3
  + o`, `o <= 1`, cannot overflow); `adds t_{i+1},t_{i+1},m,lsl #32` folds the `tmp = m<<32`
  addend into the add as a shifted-register operand (second operand only; `adcs` has no shifted
  form, so `hi32` stays materialised by the `lsr`); `adcs` x3; `adc o` into dead `t_i`. `m` is
  never written by its own row before that final `adc` (dests `t_{i+1..i+4}` are disjoint from
  `t_i`), asserted from the shipped text. Final `o` is the `t8` limb. `T < 2p`: reduction adds
  `mp` (net) making the low 4 limbs zero, and `T = (ab + mp)/2^256` with `m < 2^256`, `ab < p^2`
  gives `T < p^2/2^256 + p < 2p` (as `p < 2^256`); `o in {0,1}` by the same bound. Condsel
  branch-priced, charged 6 (worst-common): `cbz o,1f`; o=1 path `adds out0,t0,#1; sbcs` x3 in
  place; `b 2f` (executed 6; `adds #1` is `t0-p0` with carry iff `t0 = 2^64-1`, flag-equivalent
  to `subs t0,p0`, and `T-p in [2^256-p, p)` is canonical); `1: cmp t3,p3; b.lo 2f` (o=0,
  `t3<p3` hence `t<p` lexicographically, output already in place; executed 3); rare handler
  (`t3>=p3`, rate ~`2^-32`/op on random inputs, since the top limb must lie in
  `[0xffffffff00000001, 2^64)`): `adds/sbcs` x4 computes `t-p` into dead regs, `b.cc 2f` on
  borrow (`t<p`, executed 8), else `mov` x4 (`t>=p`, executed 12). Label `2:` is the next
  instruction after the instance; no fallthrough into the o=1 block (layout audited in
  experiment item 1). Charged 6 needs no o-rate heuristic: every non-handler path costs <= 6,
  handler excess over charged is <= 6/op, and the 7.29/step claim headroom absorbs a handler
  rate up to 0.20/op (real ~`2^-32`). Expected condsel ~3.75 at o-rate ~1/4 (`T/R ~ AB+U`,
  `P(T>=R) = E[AB] = 1/4`; measured item 1), not banked. Canonical output in `[0,p)` on all
  edges incl. `a = b = p-1`, `a = b = 2^255-1`, and synthetic handler inputs `T in [p,2^256)`,
  `T = p`, `t3 = p3` with `t < p`, o=1 `t=0`/`t=2^256-p` (exact shipped condsel text, item
  1). Assembled (clang `--target=aarch64`): static text 129 instructions; exact `.s` text
  emulated incl. branches/C/Z, poison-filled non-input registers (experiment item 1: 10,011
  cases/seed), exact `a*b*R^-1 mod p`, executed condsel count per case.
- Squaring charged `S = 106`: 4 diagonal + 6 off-diagonal products, off-diagonal accumulated
  twice from one `mul/umulh` pair; product 65 (`2 + 3x5 + 6x8`) + reduction 35 + condsel charged
  6, same rotation/fold/`T < 2p` argument and branch layout. Condsel expected ~4.0 at o-rate
  ~1/3 (`E[A^2] = 1/3`; measured item 1), charged 6 worst-common, handler paths 8/12 as above.
  Assembled static text 117 instructions; exact-text emulation 10,008 cases/seed (experiment
  item 1). No retained pairs, pool 17, no spill around the squaring (kernel.md).
- Canonical sub branch-priced, charged 7.0 expected / 9 worst: `subs/sbcs` x4; `b.cs done` (no
  borrow, `a>=b`, difference canonical in place; executed 5); borrow path adds p in place: `subs
  d0,d0,#1` (limb 0 `d0+p0 = d0-1`, carry iff `d0>=1`, flag-equivalent to `adds d0,d0,p0`),
  `adcs d1,d1,p1; adcs d2,d2,xzr; adcs d3,d3,p3` (executed 9, still below the former 11
  branchless form on every path). Expected `5+4r` at borrow rate `r = P(a<b) ~ 1/2` (measured
  item 2; same heuristic class as the parity-flip 1/2 already charged), charged 7.0. Six per
  step (phase A `dx,dy`; phase C `x3` x2, `t`, `y3`) = 42/step expected inside overhead, 54
  worst. Experiment transliterates limb-for-limb incl. C/Z and runs the exact branchy text at
  all six sites (renamings) on both borrow paths incl. `d0 = 0/1` edges: 8,009 cases/seed + 66
  site cases, exact canonical `(a-b) mod p` asserted, borrow rate measured against charged 7.
  `dx` top-limb test + handler (incl. false-trigger `dx3 = 0, dx != 0` proceeding unsubstituted)
  and DP/partition masks likewise transliterated (2,005 handler cases/seed).
- Shipped in package: `mont_mul.s` (SHA256 `7109de0c...2e3f46`), `mont_sqr.s`
  (`452cc94e...dc2d`), generators `gen_mont_asm.py`/`gen_sqr_asm.py` (regenerate both `.s`
  byte-identically). `experiment.py` embeds the exact `.s` texts, asserts their SHA256 and, when
  siblings are present, the shipped files' SHA256, then emulates instruction-by-instruction
  incl. branches/C/Z/shifted operand with poison-filled non-input registers: 10,011 mul +
  10,008 squaring cases per seed (edges 0/1/p-1/p-2 + seeded random), exact canonical output and
  executed condsel counts asserted, o/handler rates measured against charged 6, synthetic
  handler cases on exact condsel text; in-package + isolated pass. Count convention: inlined
  executed, no call/ret (static 129/117; split 77/35/17, 65/35/17 asserted; condsel charged 6,
  paths 3/6/8/12). Allocation (`kernel.md`): A24 B24 C<=30, squaring 27, spill 0, +6 margin;
  p0 dropped (21/17), dy rematerialisation charged, slack not banked.
- Sensitivity: Cost ledger (inlined counts load-bearing).

### Routing and storage (DP table)

- Table `2^95` slots x 64B = `2^101` bytes; load 0.107 expected (`2^91.77` records), 0.354 at
  cap (`2^93.5`). Per node `2^55` slots, `2^61` bytes (half the 64-bit local space), plus
  step-table replica `2^34` B, queues ~`2^20.4` B, walker arrays ~`2^24` B.
- Slot layout (64B exact): `X` 32B (`f`-form key) + trail ID 16B + 16B pad. Occupancy sentinel:
  ID tag bit 127 always set in stored record; zeroed slot ID = 0; no discarded-record case.
  Trail ID = node 40 + walker-in-batch 16 + trail counter 40 + tag = 97 bits < 128.
  Trails/walker at cap `2^37.5` plus epoch discards `2^26.8`; counter `2^40` safe, monotonic
  across epochs, no epoch field. Counter starts at 0, monotonic, `< 2^38` at cap vs `2^40`
  field: no wrap (Walk step); start-point PRF regeneration specified there.
- Index: TurboSHAKE256 at the walker, 4608 instructions/DP (accepted v18 price and encoding
  convention): input `X` as 32B little-endian limbs, fixed length, no length prefix, domain byte
  `D = 0x1F`; output 16B (128 bits). One Keccak-p[1600,12] permutation (rate 136B, capacity 512;
  input+padding fits one block, 16B squeeze needs none further), 4352 + 256 absorb/squeeze as in
  accepted v18. Top 40 hash bits = home node, next 55 = slot, low 33 spare (descriptor below).
  Heuristic/status in Limitations. Hashing the full key `X` (not raw `X` bits, top 36 zero by DP
  condition) gives uniform shard/slot distribution.
- Descriptor (64B, words 0-7): words 0-3 `X`; words 4-5 trail ID; word 6 hash128 low; word 7
  hash128 high. Destination `word7 >> 24`; home slot `((word7 & 0xffffff) << 31) | (word6 >>
  33)`; low 33 bits spare; 40+55+33 = 128 exactly, reconstruction asserted on 20,002 cases incl.
  all-ones and spare-only. Formation charged 32 (ID pack ~8, 4 stp stores, source-ring
  occupancy/tail/ldadd/doorbell ~10, margin).
- Routing: dimension-order store-and-forward, 40-dim hypercube, <= 40 hops worst case charged
  for every DP (mean 20 not used). Per node 40 outbound + 40 inbound rings + 1 local source ring
  (identity 40; injection only via source ring preserves dimension-order acyclicity — inbound
  injection can close a credit-wait cycle), 256 descriptors/ring, credit flow control per link
  (256 initial credits, batch-64 + partial-flush returns inside the hop charge). Waiter ring
  identities 0..40 (6 bits), waiters/link <= 41 < 256 capacity. In-flight descriptors `< 2^54.3`
  by construction. No per-DP ack; credit return is the acknowledgement. Home node probes/inserts
  serially per shard, single writer. Source ring full: walker batch stalls holding descriptor in
  its record (backpressure, no loss, no extra storage).
- Liveness (under eventual service invocation, Limitations; doorbell accounting pinned in
  routing.md, no suppression saving, no scheduler semantics on ordinary stores). Parked states:
  (i) forwarding park (37)-(46): descriptor at ring head, one waiter, ring blocked; resumed only
  by credit dispatcher (47)-(64) on credit return for its link. (ii) Source-ring-full walker
  stall: batch holds descriptor, issues no steps; routing/home service are separate contexts
  and keep draining, so the stall cannot block the freeing drain. (iii) Destination probe/insert:
  serial per shard, <=1024 probes, never parks on upstream credit; probe-cap overflow drops the
  descriptor after drain/owed accounting (loss `~2^-1442`, Destination), sink always progresses.
  (iv) Transport (65)-(78) never parks: enqueue required a held credit and held + in-flight +
  receiver occupancy + owed `= 256`/link, so receiver slot is free. (v) Dispatcher/credit-return
  bounded (`batch_remaining <= 256`, guard (101)-(106) re-tests from memory, cumulative mailbox
  overwrite-safe), no unbounded scan. Deadlock-freedom: a descriptor arriving via link `l`
  (source ring `l=-1`) next needs link `>l` or is at destination (bits `<=l` already match,
  step (9)); wait-for edges go to strictly higher links or the sink, so the graph is acyclic.
  Induction from link 39 down: higher links drain, owed credits return (full-batch or ring-empty
  partial, (79)-(100)), parked waiters dispatch in order (<=41/link `<256`, waiter ring cannot
  overflow). Every descriptor is eventually delivered or probe-cap dropped; no credit lost or
  duplicated (exactly-once debit/return, routing.md).
- Early stop: on verified full-`X` collision (4-word compare, distinct IDs) the home node floods
  a stop token immediately (not gated on solver verification) on a hypercube spanning tree
  (`2^40-1` edges, 64B/message, <=128 instructions/message, `<2^47` equiv) over priority control
  rings serviced before data queues, control-hop latency <=1024 instruction-times (accepted-v18
  premise), reaching all nodes within `40x1024<2^16` instruction-times. Each batch checks its
  stop flag before each iteration (3 per `B=2^16` walkers, `<5e-5`/step; score unmoved, item 8).
  Overshoot: flood-latency work `<2^46` equiv + one in-progress batch iteration/node (`2^56`
  steps `<2^56` equiv) + in-flight descriptors (`<2^54.3`, already charged). Detection delay
  (merge to next DP) `<=m/theta=2^92` steps expected (relative `2^-35.8`), inside negligible
  terms. All overshoot >34 bits below claim; hard cap bounds worst case regardless of STOP delay.
- Per-hop sequence: 122 numbered <= 128 charged (6 headroom = address-audit H1-H6; margins
  (36)/(105)/(106)/(122)), in full in `routing.md`: forwarding/enqueue 36, park 10 (incl. (46)
  blocked-flag set), dispatcher/resume 18 (fresh tail/credit reload, single debit, (63)
  dispatcher-owned blocked-flag clear before dequeue, idempotent `C-1` re-store), transport 14
  (publish `stlr` + doorbell, no scheduler semantics on ordinary stores), credit return 22
  (full-batch or ring-empty partial, never both; cumulative mailbox), dispatcher guard 6, entry
  guards/margin 16 (one invocation per charged doorbell store, every guard charged to a distinct
  hop allowance, no coalescing saving).
- Destination: fixed <=32 (13 itemised: slot extraction, head advance, occupancy `ldadd`;
  final-drain owed/return is the final hop's (79)-(106) inside `40x128`, not double-counted;
  0-hop arrival owes no return) + linear probing 16/probe, flat 256/DP allowance (E[probes]
  1.13 expected load, 1.70 cap). Probe cap 1024: tail `~2^-1536`/insert at cap load. Compare:
  occupancy tag, then `X0,X1,X2,X3` in order with early exit (`X0` first; `X3` has 28 bits under
  DP condition), advance on mismatch, <=16/probe inside allowance. Prefix/index match never
  stops/aborts; probing continues on any mismatch. Alias frequency from cross pairs: expected
  `2^91.77` records (`2^182.54` pairs; cap `2^93.5`/`2^186` pairs); same 95-bit home index
  `2^87.54` expected pairs (routine probing, charged, never a collision), same `X0` anywhere
  `2^118.54`, actually-compared `X0`-alias pairs (same index and `X0`, x16 displacement factor)
  `<2^27.54` expected, `<2^31` at cap, each <=7 instructions beyond `X0` compare, inside probe
  allowance (`<2^24` equiv at cap). Only full-`X` equality with distinct IDs is a collision;
  arriving record consumed, stored record unchanged.
- Collision handoff/recovery: solver at root node 0. Detecting home node (single writer/shard)
  packages 64B notice `X | stored ID | arriving ID` (both sides) over priority control rings:
  flag check/set, ID loads, 4 `stp` <=16; enqueue on parent-edge ring <=32 (parent = lowest set
  bit cleared, depth <=40; `ST64B`, tail advance/mask/store, occupancy `ldadd`, `stlr` publish,
  doorbell — transport (69)-(74) pattern, no scheduler semantics on ordinary stores). Each node
  forwards first notice toward root, suppresses later (flag check <=8; <=41 received/node),
  <=128/forwarded message. Control before data, stop tokens before notices: overshoot unchanged,
  verification does not gate stopping. Root dequeue <=32, acts on first notice only (<=40
  child-edge notices reach root). Delivery <=`16+32+40x128+32=5200<2^13`, inside former `2^20`
  allowance. At most one notice generated/home node and one forwarded/node: <=`2^40` forwarded
  worst case (`2^37` equiv); later matches suppressed by 3-instruction flag check inside
  destination margin, sink still drains owed accounting. Expected: one notice, <=40 hops.
  Recovery from delivered IDs only: regenerate both starts by PRF attempt replay (seed in node
  control state, replica at root), rewalk both trails in two lanes of an ordinary batch (dummy
  lanes, solver flag suppresses DP formation), regenerating step `(alpha,beta)` by PRF replay
  verified against replica, tracking coefficients (add step, negate on flip; perturb/`dx=0`
  reproduced from `X`), stopping at DP, verifying endpoint `X` equals notice `X`, solving
  `(a1-a2)+(b1-b2)x=0 mod r`, verifying `[x]P=Q` (plain, after one `MontMul(X,1)`, inside
  `<2^20` final-solve allowance). Charge: former `2^20` covered notice+final solve, not rewalk
  (mean trail `2^36` steps). Start regeneration expected <=`2x2^20` (worst `2^22.03`); rewalk
  iterations <= sum of trail lengths, expected <=`2^37`, worst <= epoch `2^46.7`, per iteration
  <=`2^16x1024+2x2^21` (batch at worst allowance + PRF replay/entry verification/coefficients):
  expected rewalk <=`2^63.2` instructions `=2^53.2` equiv, worst `2^62.9` equiv; final
  inverse/solve/verify `<2^20`. Total expected recovery `<2^54` equiv (>72 bits below claim,
  score shift `<10^-18`). Degenerates: equal IDs = duplicate, dropped at home (ID compare <=5
  inside destination margin), no notice/stop. Distinct IDs with `b1=b2 mod r` (forces `a1=a2`):
  solver declares degenerate, outputs nothing; stop already run, loss <=`~2^-256` (identical-start
  cross pairs at cap `2^186 x r^-2=2^-326`), inside margin. Endpoint mismatch impossible for
  genuine records; discard notice if seen.
- Per-DP total: 4608 hash + 32 formation + 40x128 routing + 32 destination fixed + 256 probe
  allowance = **10,048** instructions/DP, amortised `2^-22.71`/step at `theta = 2^-36`.

## Success model

Random-mapping heuristic for the adding walk on `N_o` orbits; starts are independent orbits, no
symmetric step set, no paired-leaf clustering term. Opened run: hazard `S/N_o` per step after
`S` steps, `s(L) = 1 - exp(-L^2/(2 N_o))`, `E[min(T,L)]` as in verifier. Cap `L = 4 sqrt(N_o)`:
`s_open = 0.99966454`, `E[min] = 1.25323475 sqrt(N_o)`. Gate `g = 0.390531`: cold success
`0.390400 > 0.39015`. Expected cold steps `2^126.469166`. Larger `k` gains < 0.0013 bits (k=5:
`2^126.467853`) at higher worst case; k=4 chosen.

Fruitless cycles (binding constraint, not theta): return to previous orbit iff parity flip AND
partition index repeats, prob ~`1/(2K)`/step; perturb-on-detect removes 2-cycles. Length-4
cycles (~`3/(4K^2)`/step entry) bounded by parameters + epoch restart: waste(E) = trail_mean/E +
entry_rate*E/2; `K = 2^28`, `theta = 2^-36`, trail mean `2^36`, `E = 2^46.7` steps/walker: L4
entry `2^-56.4`/step, waste 0.12% = 0.0017 bits (priced as work; DP table persists across
epochs). Longer cycles: a `2l`-cycle needs `l` partition coincidences (`l=1`: `1/(2K)`; `l=2`:
`3/(4K^2)` above), so length-6 entry is heuristically `O(K^-3) = 2^-84`/step and longer less;
waste at entry `2^-84` is `entry*E/2 ~ 2^-38`, negligible. Robustness without that rate: even if
all longer cycles together entered at the length-4 rate, waste rises 0.12% to 0.18% (+0.0009
bits, score 126.1377 < claim 126.15); the claim margin absorbs ~3.6x the priced waste as
additional waste. Perturb interaction: a perturbed step adds `R_{j+1}`, whose coefficients are
independent PRF output like any step entry, so the next-state distribution is that of an
ordinary adding step; perturb frequency is flip-and-repeat `~1/(2K) = 2^-29`/step, so the hazard
model is perturbed on a negligible fraction of steps. Partition distribution: measured on real
P-256 points in production representation (item 12).

Losses/delays (inside `2.5e-4` margin or priced): detection delay after merge `<= m/theta =
2^92` total steps at `m = 2^56`, relative `2^-35.8`; trail restart generation (~`2^19`
instructions/trail; generous `2^20` in routing ledger) amortised `2^-13`-`2^-16`/step; collision
recovery expected `< 2^54` equivalents once (Collision handoff). Degenerate cases, each capped,
with recovery and loss inside the margin: (i) `Q` identity (`x = 0`, prob `1/r`): output 0 at
input check, `< 2^20` once inside preprocessing margin; `Q = +-G` uniform in the Shamir build
(Algorithm). (ii) Identity step entry / trail start: redraw cap 4 distinct PRF inputs, then
abort in preprocessing (prob `< 2^-995`) / abandon that trail ID (loss `< 2^-930` at cap). (iii)
`dx = 0` (`P = +-R_j`, incl. the result-identity case; `Y3 = 0` impossible, `r` odd): substitute
`R_{j+1}`, cap `K`, exhaustion only in the irregular-table case (`~2^-199`), trail abandoned;
the batch prefix product is then nonzero, so batch inversion has no zero divisor. (iv)
Duplicate/same-orbit step entries: same irregular condition, walk still defined, loss `~2^-199`.
(v) Collision degenerates (duplicate ID, `b`-difference 0, endpoint mismatch): Collision
handoff, loss `<= ~2^-256`. (vi) Probe-cap drop: loss `~2^-1442` at cap (Destination). No other
degenerate branch: fold/DP/partition are total on represented limbs (above). Redraw/epoch
accounting: identity redraws multiply expected attempts by `1/(1-1/r)`; extra work is `2^91.827`
starts x `2^20` instr / `r` `< 2^-154` equiv (trail), `< 2^-218` equiv (step entries), `dx = 0`
substitutions expected `< 2^-125` events at cap: all inside existing caps, score unmoved. Epoch
discard: DPs already emitted persist in the table; only the final partial trail per walker-epoch
is lost, expected length at most the trail mean `2^36` (geometric age), fraction `2^36/E =
2^-10.7 = 0.060%` of steps. That is exactly the `trail_mean/E` half of the priced waste above
(0.12% = 0.0017 bits), not an extra term, and the restart charge already counts epoch starts
(`theta + 1/E`, Cost ledger). Detection loss: a merged trail is discarded before its DP with
prob `~2^-10.7` conditional on merge, i.e. effective steps scale by `1 - waste`; at cap this
lowers `s_open` by `6.5e-6`, cold success by `2.5e-6 << 2.5e-4` margin, counted conservatively
on top of the priced waste. Gate arithmetic (no gate-averaging): the claim is expected work at
cold success >=0.39015, not a total bound; an opened run alone has expected step work 2^127.610
equiv and worst case <2^129.55 (Declared bounds), neither <=2^126.15. The g-weighting is exact
linearity over the independent gate coin: E[total] = preprocessing (paid before the gate draw,
unscaled) + gate compare + g*E[opened work], summed in Cost ledger.

Toy simulation: negation-orbit adding walk on `Z_n` (`n = 4194301`, `N_o = 2097150`),
hash-supplied x-proxy bits, canonical parity per orbit. `K = 256`, `theta = 2^-6`: mean steps
1907+/-34 vs rho model 1815 (ratio 1.05; sequential DP delay accounts ~3.5%, cycle aborts
0.24%/trail); success at cap 1.0000 (model 0.99966). `K = 16` ratio 1.12, consistent with `K^-2`
entry scaling. At production parameters delay/abort terms vanish; priced epoch/trapped waste
survives. Experiment (item 4 below): random-mapping DP trails + negation-orbit adding walk at
these parameters, model evaluated at simulated `N_o`, 96+48 sub-trials/seed, seeds
0/1/20261223/max pass; walk transliteration ported (item 3). Finite-K adding-walk excess in the
toy (mean ratio ~1.06-1.12 at K=256) is disclosed, not folded into the claim: production
delay/abort terms vanish as above, adding-walk efficiency remains the heuristic stated in
Limitations.

## Cost ledger

Per walker-step (conservative claim ledger):

- Field ops charged `5M + 1S = 5*118 + 106 = 696` (condsel charged worst-common 6/op;
  full-expected kernel 682.75 at condsel 3.75/4.0, not banked).
- Overhead 89.0 expected: phase A 29.75 (loads 5, step loads 5, dx/dy branchy subs 14 expected,
  `dx` top-limb test 1, stores 4, loop 0.5, record pointer 0.25); phase B 4.5 (dx loads 2,
  prefix stores 2, loop 0.5); phase C 54.75 (loads 14, canonical subs 28 expected, parity fold
  expected 3.0 charged, DP test 2, partition-`and` 1, stores 5, dy rematerialisation 1, record
  pointer 0.25, loop 0.5). Branchy expected/worst pairs: condsel 3.75/4.0 expected, 6 charged
  worst-common, 12 handler worst; canonical sub 7.0 expected, 9 worst; parity fold 3.0 expected,
  5 worst. Loop/record-pointer figures are per 4-walker unrolled block (`U = 4`, `B % U = 0`,
  asserted in experiment item 2 with the phase ledger 29.75+4.5+54.75=89.0 and the worst-case
  ledger below; load/store/loop counts are ledger items, not transliterated; register allocation
  in `kernel.md`, item 14).
- Batch inversion amortised 0.8 (Fermat 384x118/`2^16` = 0.691/step charged, handler-worst
  384x124/`2^16` = 0.727, plus <=20/batch const/pointer setup inside the 0.8 charge,
  `kernel.md`; const materialisation is 4 with p0 dropped, the favourable drop uncounted).
  Perturb extras +1.5 expected (perturb check 1, prev-j reload 0.5; j stored unshifted, no
  `lsl`). Itemised spill 0 (no instance spills, kernel.md). Conservative phase-C allowance +6
  retained explicitly as unneeded margin (phase-C dx/prefix block advances 0.5/step sit inside
  it): itemised total 787.3, charged 793.3, the +6 is margin only, not an itemised cost.
- Total **793.3 charged instructions/step** (787.3 without the +6 allowance; full-expected
  780.05 with condsel at expected 3.75/4.0; subs-worst-common 805.3 with subs at 9, parity exp. 3.0). DP
  routing/storage amortised `2^-22.71`/step and restart `2^-16`/step are NOT folded into 793.3
  (a charged/expected per-step figure: condsel 6 worst-common, subs 7.0 and parity 3.0 expected,
  perturb extras 1.5); they are added explicitly in the expected-total sum below, so no rounding
  rule is needed. Headroom to the claim break-even (800.59/step) is 7.29 instructions/step.
- Worst-case ledger (branchy worst paths, margin kept): kernel `5*(77+35+12) + (65+35+12) =
  732`, overhead A 36.75 (subs 18, dx handler 4) + B 4.5 + C 64.75 (subs 36, parity 5) = 106.0,
  inversion 0.8, perturb worst 3 (check 2+reload 1), margin 6: **847.8/step**, inside the declared 1024/step
  worst allowance (asserted experiment item 2).
- Score: `126.469166 + log2(793.3/1000) + 0.0017 = 126.136804`.

Sensitivity (every use of each priced primitive): kernel uses are step `5M+1S=696` charged/step,
Fermat inversion 384 field ops/batch (0.691/step at charged `M=118`, 0.727 handler-worst,
charged 0.8 allowance, repricing counted beyond it), step-table scalar muls inside preprocessing
cap (at standalone handler-worst 133/121), trail-start scalar mul inside restart allowance
`2^20`/trail, collision notice plus final solve `< 2^20` once and rewalk expected `< 2^54`
equivalents once (Collision handoff; doubling it still moves the score `< 10^-18` bits) —
doubling the whole restart+preprocessing caps moves the score `<10^-6` bits. Hash use is
TurboSHAKE256 4608/DP only; the SHAKE256 PRF (8448/call, Algorithm) is charged inside the
step-build preprocessing cap and the restart allowance, so the cap-doubling above covers
repricing it too. Routing/storage is `40x128+320=5440`/DP, per-DP total 10,048 amortised
`2^-22.71`/step. Break-even per-step: 800.59 (claim 126.15), headroom 7.29/step. Distribution
sensitivities against that headroom, each single line: borrow rate `r=0.75` costs +6.0/step
(score 126.147675, inside claim), `r=1` +12 (126.158464); condsel handler rate `h=0.1`/op costs
at most +3.6/step (126.143337; real ~`2^-32`, headroom absorbs `h<=0.20`/op); parity flip rate 1
costs +2.0 (126.140437); o rate any (condsel charged worst-common). Combined borrow `r=1` + flip
1: +14/step, score 126.162043, still steps 0.10 from the prior account best at claim 126.17.
Scores: base 126.136804; full-expected 780.05/step 126.112505; subs-worst-common 805.3/step
126.158464; worst-case 847.8/step 126.232662; `S=M=118` charged 126.158464; standalone charged+9
`M=127/S=115` 126.231811; standalone handler-worst `M=133/S=121` 126.291841; `M=160,S=106`
126.475619; `M=S=160` reference 126.551251; kernel x2 127.045500; non-kernel overhead
(97.3/step) x2 126.303716; hash x10, routing x10, per-DP x1000 each `<10^-6` bits; all-in
reference+overhead x2+per-DP x10 126.678259. The claim margin (0.013 bits, 7.29/step over
recomputed) covers the single-line distribution failures above but no kernel/overhead repricing
to standalone or reference counts: inlined charged `M=118/S=106` and the overhead ledger are
load-bearing and are the first target for adversarial review. Claim `126.15` (rounded up).
Expected-total sum (equiv, log2; experiment item 13): preprocessing <86.2 unscaled + gate <0.04
+ g*[step work 127.493295 (opened steps 127.825657 at 793.3/step, waste 0.0017 bits) + routing
95.154493 (expected DPs theta*E[steps]=2^91.827 at 10,048/DP) + restart 101.860739 (expected
starts <=E[steps]*(theta+1/E)+m=2^91.827 at 2^20/start) + recovery <54 + overshoot <56 +
detection delay <91.90] = 126.136804. Aux terms move the total <10^-7 bits, and <10^-7 bits even
if routing/restart are charged unscaled (no g), so the bound does not rest on averaging them.

Preprocessing (itemised 2026-12-22; deterministic caps, definition in Declared bounds;
experiment item 10 asserts this arithmetic and the Shamir/broadcast mechanisms at toy scale):

- Zeroing, 16x unroll exact: `ST64B` has no post-index, so one loop iteration is 16 `ST64B` + 16
  `add ptr, ptr, #64` (address advancement per store, not store-only) + `subs` + `b.ne` = 34
  instructions per 16 64B stores = 2.125/store. Every region size is a multiple of 16 stores
  (per node: table `2^55` slots, rings `81x256`, walker allocated `2^24/64`, waiter/control
  allocated `2^18/64`), so no remainder loop. Table zeroing `2^95 x 2.125 = 2^96.087`
  instructions `= 2^86.122` equiv dominates. Ring zeroing `2^55.427`, walker-array zeroing at
  the allocated cap `2^59.087`, waiter/control zeroing `2^53.087` instructions; region setup
  (base/counter loads, 4 regions) 32/node `= 2^45`. The step replica is not zeroed: root build /
  broadcast reception writes every byte before use.
- Step-table build at the root only, per entry worst case: per attempt PRF 8448 + input
  formation 64 + two 512-bit reductions mod `r` charged 8192 (schoolbook/Barrett limb work is a
  few hundred instructions; allowance is >10x) + Shamir pair mul 256 iterations x (doubling
  `4M+6S` + complete addition `<= 12M+3S` at standalone handler-worst `M = 133, S = 121` — the
  build is not in the walk loop, so inlined prices are not claimed — + addend select 24 `csel`
  for 12 Jacobian words + bit/loop bookkeeping 8) = `256 x 3249 = 831,744` + identity check 8,
  total 848,456/attempt. At most 4 attempts (attempt cap, Algorithm) plus accepted-only
  conversion: Fermat inversion `256 x (S+M+6) = 66,560` at standalone handler-worst prices
  (square-and-multiply-always), affine conversion `6M = 798`, `f`-form conversion `2M = 266`,
  entry store/addressing 64, total 67,688. Entry worst `4 x 848,456 + 67,688 = 3,461,512 < 2^22
  = 4,194,304` instructions (margin 732,792), inside the declared per-entry cap; expected one
  attempt 916,144. Build total `2^28 x 3,461,512 + 2^13` (`G+Q` precompute) `= 2^49.734`
  instructions, inside the former `2^50` cap total.
- Broadcast delivery tree: parent of node `n > 0` is `n & (n-1)` (lowest set bit cleared, as for
  the collision notice), `2^40 - 1` edges, root's children the 40 powers of two, depth `<= 40`.
  Each non-root node receives the full `K = 2^28`-entry replica exactly once from its parent and
  forwards each chunk to its children after reception; total entry copies `(2^40 - 1) x 2^28`,
  matching the bound (no per-node rebuild, no copy-count shortcut). Chunks of `2^16` entries (4
  MiB, `2^12` chunks/edge), at most 4 chunks in flight per edge under chunk credits (initial 4,
  in init below), so the receiver descriptor ring (8 slots x 64B + 512B chunk bitmap, inside the
  allocated waiter/control `2^18` B/node; peak bound unchanged) cannot overflow. Per entry copy,
  sender: `LD64B` local + `ST64B` remote into the receiver replica slot at its predetermined
  offset (the priced remote-store pattern of routing transport step (69); receiver replica base
  a per-edge context register) + 2 address `add`s, loop control `subs`+`b.ne` per 16 entries
  (16x unroll) = 4.125 instructions/entry. Per chunk per edge, sender descriptor/publish charged
  32 (credit check, 64B chunk descriptor `chunk index | entry count | pad` formed and `ST64B`
  into the receiver descriptor ring, occupancy `ldadd`, tail advance/mask, `stlr` publish after
  the data stores, doorbell store — the transport (69)-(74) pattern, no scheduler semantics
  stipulated on ordinary stores) and receiver charged 32 per receiver (entry guard, descriptor
  load, head advance/mask/store, occupancy `ldadd -1`, bitmap set, cumulative-mailbox
  chunk-credit return + doorbell, the credit-return pattern of routing (86)-(90)).   Seed/ack
  convergecast (ack only after all `2^12` chunks received and forwarded; walk starts after root
  ack completes) 128/edge each.Broadcast total `(2^40-1) x (2^28 x 4.125 + 2^12 x 64 + 256) =
  2^70.045` instructions `= 2^60.079` equiv. Doorbell premise as in Limitations; stores charged
  here.
- Descriptor/queue/ring init, per node: rings zeroed above, then explicit field writes charged
  4096/node allowance (itemised need ~1240: 81 rings x (head/tail/occupancy/owed/ blocked-flag
  stores + addressing) ~648, 40 outbound credits = 256, mailbox cumulative/last-seen 80 words,
  waiter head/tail 80 words, broadcast credits = 4/child link + chunk counters/bitmap pointer,
  stop/notice flags, seed copy, node id and base registers; receiver-side descriptors are the
  per-chunk writes charged in broadcast, not here) plus per-walker init 8 x `2^16`/node (trail
  counter/offset/flags, charged although the record is already zeroed). Total `2^40 x 4096 +
  2^56 x 8 = 2^59.011` instructions.

Total preprocessing `2^86.121679` equiv `< 2^86.2` declared, unchanged at quoted precision
(zeroing-dominated; every other term is at least 16 bits below the total, broadcast the largest
at `2^60.079` equiv). Claim `126.15` and the recomputed score are unchanged; no term was
absorbed into an amortised margin to repair the declared bound.

Worst case opened `< 2^129.55` equiv (recomputed `2^129.534216`, see Declared bounds): cap steps
at 1024/step worst allowance dominate routing at probe cap (per-DP worst 26,176; cap records =>
`2^98.21` equiv), restarts and preprocessing. Hard cap bounds early-stop overshoot in the worst
case; expected overshoot is bounded in Routing above (stop flood, one batch iteration/node,
in-flight descriptors, detection delay — all >34 bits below the claim). Redraw caps sit inside
the per-entry/restart caps above; epoch-discard/detection accounting is in Success model.

## Memory and advice

Peak `< 2^101.01` bytes (exact sum above): table `2^101` B; step-table replicas total `2^74` B;
queues `2^60.32` B (81 rings x 256 x 64B + waiter lists per node ~`2^20.4` B); walker arrays
`2^64` B total. Per node: table `2^61` B + step replica `2^34` B + queues/walker arrays, within
64-bit local addressing; shard selected from hash bits, routing charged above. Exact per-node
sum: table `2^61` + step replica `2^34` + rings 81x256x64 + waiter/control `2^18` + walker
`2^24` = 2,305,843,026,411,929,600 B; x `2^40` nodes = `2^101.000000011` B < declared
`2^101.01`. No auxiliary tables besides the step replica. Bounded queue storage is inside this
peak sum and the worst-case bound; advice 0. Counter widths (all control words `u64` unless a
packed field is named; every counter initialised 0 in preprocessing init, single writer per
counter as in routing.md; experiment item 11 asserts the arithmetic/layouts):
- Trail counter: 40-bit field in the trail ID (node bits 0-39, walker 40-55, counter 56-95, bits
  96-126 zero, tag bit 127; extraction masks `2^40-1` / `0xffff` / `2^40-1` at shifts 0/40/56).
  Starts 0, +1 per trail incl. epoch discards and abandons, monotonic across epochs, never
  reset. Step-consuming trails+discards per walker at the per-walker cap `2^73.5` steps are `<
  2^37.5 + 2^26.8 < 2^38 << 2^40`. Wrap is impossible by construction, not just by count: a
  walker whose counter would advance past `2^40-1` retires instead of reusing an ID (one compare
  per trail restart, inside the `2^20` restart allowance); reaching the guard needs `>2^39.99`
  step-free abandons beyond the cap count, each an all-4-identity PRF outcome of probability `<=
  r^-4 ~ 2^-1024`, so success loss is negligible inside the `2.5e-4` margin.
- Epoch/step: epoch length pinned `E = floor(2^46.7)` steps (waste formula unchanged at quoted
  precision). Split counters, because the per-walker cap `2^73.5` exceeds `u64`: `epoch_step`
  counts `0..E-1 < 2^47`, resets each epoch; `epoch_index` `<= ceil(2^73.5/E) < 2^27`. No single
  `u64` total-step counter exists; cap enforcement compares `(epoch_index, epoch_step)`
  lexicographically against the precomputed cap pair, once per epoch in the control path. Batch
  lockstep: one pair per node.
- PRF counters: step index `j` `u32` (`j < 2^28`), attempt `u`/`v` `u8` (`0..3`); trail input
  carries the full `u128` trail ID. Fixed widths make distinct inputs distinct (above).
- Rings/waiters: head/tail stored masked `0..255` (advance `+1 & 255`); wrap is intentional and
  unambiguous because occupancy is a separate exact count `0..256` (empty iff 0, full iff 256;
  `ldadd` +-1, bounded by the credit invariant). Waiter head/tail likewise, waiter count `<= 41
  < 256`; waiter entry packed ring bits 0-5, head bits 8-15, link bits 16-21, rest zero. Blocked
  flag 0 or waiter-tail+1 in `1..256`.
- Credits: held `0..256`, owed `0..64` (increment, reset to 0 exactly when it reaches 64 with a
  full-batch return; partial flush clears it), `batch_remaining` register `0..256`. Held +
  in-flight + receiver occupancy + owed `= 256` per link, so none can overflow its range.
- Mailbox `cum_returned`/`last_seen`: `u64` cumulative totals, initial 0, wrapping modulo `2^64`
  over the run (returns per link can reach the `2^93.5` record cap). The consumer diff `(mailbox
  - last_seen) mod 2^64` is exact because outstanding unaccounted returns are `<= 256 << 2^63`
  by the credit invariant; re-service computes diff 0. Single writer each: receiver writes
  `cum_returned`, sender writes `last_seen`.
- Destination/probe: home slot 55 bits, probe index `(slot + probe) & (2^55-1)` wraps inside the
  shard, probe count register `<= 1024 < 2^11`; destination node 40 bits, link index `0..40` (6
  bits). Broadcast: chunk index `< 2^28/2^16 = 2^12` per edge, chunk credits `<= 4`.
- Packed layouts exact: slot `X` bytes 0-31 + trail ID 32-47 + zero pad 48-63 (`64B`);
  descriptor words 0-3 `X`, 4-5 trail ID, 6-7 hash128 (`64B`, dest/slot extraction above);
  walker record 80B above. Pad words are zeroed at init and never written, so no stale-field
  aliasing.

## Heuristics and limitations

- Random-mapping / adding-walk heuristic for merge hazard (toy simulation item 4 at `K=256`; it
  validates hazard/gate arithmetic and finite-`K` behaviour, it does not prove production
  adding-walk efficiency). Fruitless-cycle entry rates and longer-cycle robustness: Success
  model.
- Partition index (low 28 bits of `X = f(x)`), parity-flip rate 1/2 (parity of `Y = f(y)`), DP
  frequency `X < 2^220` at `theta = 2^-36`: heuristics over orbits (`f` permutes `F_p`, no
  theorem gives these distributions), supported by measured statistics on real P-256 points in
  production representation (experiment item 12: 16,384 distinct orbits per seed, seeded offset
  then successive `+G`; flip rate within 0.02 of 1/2, scaled DP count `X < 2^248` within 4 sigma
  of the `2^-8` prediction, partition low/high 4-bit chi-square < 45 on 15 dof, partition mean
  within 0.012 of 1/2; tolerances >=4 sigma). The sample is an arithmetic progression of group
  elements, not independent orbits or walk trajectories: it supports the marginal `X`/`Y`
  distributions only. Sensitivity if the heuristics are off: flip rate 1 instead of 1/2 raises
  parity cost 3.0 to 5/step (+0.0036 bits, score 126.140437 < claim 126.15, so the claim does
  not rest on the flip rate); borrow rate 1 instead of 1/2 raises sub cost 7.0 to 9 (+12/step,
  score 126.158464) and condsel handler rate is bounded by the top-limb range (~`2^-32`/op,
  headroom absorbs 0.20/op) with o rate uncharged beyond worst-common (Cost ledger
  sensitivities); `theta` halved doubles the epoch-restart waste term (+0.0009 bits); `theta`
  doubled doubles DP routing amortisation (still `<2^-21`/step) and cap table load to 0.708,
  inside the 256/DP probe allowance; partition bias would have to change cycle entry rates by
  orders of magnitude to move the priced waste (Success model robustness).
- TurboSHAKE256 (RFC 9861, Informational CFRG/IRTF, not FIPS/NIST; 12-round Keccak-p, assurance
  rests on reduced-round cryptanalysis as in accepted v18) hash heuristic: output uniform
  independent for distinct `X` inputs, for shard/slot uniformity only. Capacity 512 at `q <=
  2^93.5` queries gives generic bound `q^2/2^513 <= 2^-326`. Full-`X` compare means hash
  collisions affect only distribution/probing, never correctness; no false collisions.
- SHAKE256 PRF heuristic (Algorithm): outputs uniform independent for distinct fixed-width
  domain-separated inputs; capacity-512 generic bound `2^-322` at cap query count `2^95.5`. The
  gate draw is independent fresh coins, not PRF output, so gate/step/trail independence does not
  rest on it.
- Scheduling: liveness/overshoot proved under two stated premises, as in accepted v18: eventual
  invocation after a charged doorbell store, control-hop latency <=1024 instruction-times. No
  scheduler semantics on ordinary stores; invocation accounting in routing.md inside 128/hop (no
  suppression saving); worst case rests on hard cap.
- Analytic claim only; `2^40` nodes / `2^101` B table are accounting devices
  under the model.

## Verification

experiment.py implements items 1-15 below, standalone and compilerless, within runner limits
(one JSON object out, seed JSON from stdin, argv/default fallback on empty/malformed stdin,
seeds incl. schema extremes 0 and 2147483647):

1. Kernel asm: exact `.s` text emulation incl. branches/C/Z/shifted operand, poison non-input
  registers, edges + random (10,011 mul + 10,008 squaring/seed), canonical output, SHA256 tie to
  shipped siblings, product/reduction/condsel split and label layout from text, executed condsel
  counts (3/6/8/12), o/handler rates vs charged 6, synthetic handler cases (T in [p,2^256), T=p,
  t3=p3 with t<p, o=1 t=0).
2. Canonical sub / parity fold / overhead: canon sub 8,009 cases/seed (5/9 executed, 7.0
  charged, borrow rate measured) + exact-text both-borrow-path cases at all six sites (66/seed),
  parity fold 6,511 cases/seed (1 even / 5 odd, 3.0 charged) + exact-text edges incl.
  Y=0/Y0=2^64-1, dx top-limb handler 2,005 cases/seed incl. false trigger, DP/partition masks,
  unroll-x4 ledger (U=4, B%U=0, loop/record-pointer per block), phase ledger
  29.75+4.5+54.75=89.0, worst ledger 847.8 <= 1024, sensitivities asserted.
3. Walk phases A/B/C at toy scale (K=64, B=32, Montgomery-form stored values, conversions and
  `f`-form Fermat inversion asserted; production scaling disclosed): 100 batch iterations vs
  affine reference, parity fold rate ~1/2, perturb exercised, coefficient audit every 25 iters,
  `dx = 0` substitution both parities, packed 80B record (j unshifted) roundtrip.
4. Success model: gate/cap arithmetic plus toy simulation (n=4194301, N_o=2097150, K=256,
  theta=2^-6, cap 4 sqrt(N_o)): 96 random-mapping trials/seed and 48 parity-canonical
  adding-walk trials/seed vs finite model. Toy does not prove production efficiency
  (Limitations).
5. Routing: dest/slot extraction 4,002 cases/seed (40+55+33=128), 2,000 dim-40 routes/seed,
  waiter pack/unpack 4,920, dim-4 queue/credit analogue (random, contention, delayed-mailbox;
  parks=resumes, exactly-once debit, credit conservation, blocked-flag modelled).
6. Score recomputation from ledger constants (793.3/step, sensitivity anchors, break-even
  800.59).
7. Gate/PRF: SHAKE256 fixed-width encodings (step 38B, trail 50B), trail-ID extremes,
  domain/attempt separation, 512 seeded cases/seed, gate discretisation, abort arithmetic.
8. Liveness/overshoot arithmetic: wait-for link monotonicity, stop-flood/batch/detection bounds,
  stop-flag check cost.
9. Collision handoff: probe word-compare aliases, prefix never stops, full-`X` notice, duplicate
  suppression, dim-10 forwarding analogue, IDs-only recovery at toy K=64 (DP bound disclosed),
  rewalk charge asserted.
10. Preprocessing: Shamir degenerates (18 cases/seed), per-entry worst 3,461,512 < `2^22`,
  zeroing 2.125/store, broadcast tree analogue, total `2^86.121679` < `2^86.2`.
11. Counter widths/layouts: trail-ID extremes, epoch split counters, ring wrap, mailbox u64
  diff, 80/64/64B layouts (j unshifted), waiter pack extremes.
12. Heuristic distribution: 16,384 real P-256 points/seed in production representation; parity
  flip rate, scaled DP count, partition chi-square/mean, tolerances >=4 sigma; flip-rate-1
  robustness (score 126.140437 < claim).
13. Gate expected-total: opened step work 127.493295 > claim, preprocessing unscaled, total
  126.136804 < 126.15.
14. Kernel register allocation (`kernel.md`): shipped `.s` parsed, mul 129 static instr/21 regs,
  squaring 117/17, no `bl`/`ret`, inputs/consts never written, p0 absent, disjoint live-across,
  live sets A 24, B 24, C <=30, itemised spill 0, +6 kept as margin, setup <=20/batch inside the
  0.8/step allowance even at handler-worst M.
15. Degenerate/redraw/epoch: waste split, cap cold-success loss `2.5e-6`, redraw extra-work
  bounds; mechanism cases in items 3/7/9/10. Runner: no subprocess/compiler; in-package +
  isolated pass.
