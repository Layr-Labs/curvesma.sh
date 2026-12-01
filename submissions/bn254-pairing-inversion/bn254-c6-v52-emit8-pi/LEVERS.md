# LEVERS.md: Levers over the Readable Base

## EMIT8-SWEEP Lattice-Band-2 Emitter (Switch `EMIT8_ON`)

**What changes.** On qualifying lattice-band-2 orbits the leaf is the 6/4-op `emit8_step` / `emit8_last` of
`kernels_levers.s` (the `E8` body of `kernels_v32.s`) instead of the 7/5-op `emit9`, with no per-leaf page test.
Overflow is excluded by a per-orbit bound on the records of one canonical row (Lemma E2), per-tier cursor sweeps
(Lemma E3) and the parent's per-candidate reset of the dummy cursor (Lemma E4); everything else is the parent's. Prices: `C_LAT_LEAF = 7.012` is the parent's emit9 leaf price;
`C_LAT_LEAF - EMIT8_LEAF_SAVING = 6.589` is the pooled band-2 leaf price with EMIT8-SWEEP (emit8 orbits and the
emit9 orbits together, pool-validated below); the ledger's active per-leaf charge is that plus the PT fallback allowance,
`c_lat_use = 6.589 + 0.025 = 6.614`. This gives `lat_b2 = 3.3628` Ir/cell and claim `2^{81.798279371}`, and adds
`EMIT8_FIXED_IR = N_sc x (256 + 8 x 140) <= 2^{57.78}` Ir to `misc` (relabel pass `256`/row; closing full
flush of every row in each of the `8` bands, `139.0000` Ir/row modeled, `140` charged). `EMIT8_ON = False` (`part="ablation"`, state
`EMIT8_off`) gives back the base claim and every base row.

**Tiers.** At `a_tab` build time the score rows (canonical `a_c`) are numbered by tier `j = 0..15`:
`q_a = 1764 F(a_c)/c in [u_j, u_{j+1})`, `u_j = j QA_MAX/16`, `QA_MAX = 0.855 (572/568.83)^2` (C47 row domain). This
permutes the cursor array only (`a_tab` holds cursor addresses; slots and score nodes unchanged). Tier ranges are
padded to multiples of 32 cursors with `PAD = slot + 0x18` of an unused 32 KiB-aligned slot (bit 14 clear, low bits
`0x18`: never flushed). Tiers 0, 1 (`u_2 <= 0.11`, ~0.2 % of rows) are *full-flush*, the others *bit-14* tiers.

**Band schedule (two phases).** Within each weight band the orbit stream is split at `P8 = 2^{57.125}`:
- *phase 1*: orbits with `p <= P8`: 12-D reduction, `pt_cert`, `orbit_check`, the `HB_theta` work (hard budget
  `HB_IR`), selection. A selected orbit builds its PT tables (E8 flavour) and runs emit8; a rejected one builds nothing
  and is *deferred*: a 16 B record (prime, root, cert bit) on `E_0`.
- the band-closing full flush of every row (Lemma E3);
- *phase 2*: each deferred orbit repeats its 12-D reduction (worst case `2^{34.44} <= C_LAT_LLL`, proven by
  `live_bareiss_12d_lll`, charged again), builds its PT tables (E9 flavour) and runs emit9; then every orbit with
  `p > P8` (parent emit9, no `HB_theta` work). An orbit builds its PT tables at most once (none if `pt_cert` or `orbit_check` fails); one build each is charged, as in the parent.
The deferral list holds at most every orbit with `p <= P8`: `<= 12` per prime (`<= 6` roots of `H` mod `p` x 2 signs,
`ht_orbit`) x `pi(P8) < 1.26 P8 / ln P8` x 16 B `<= 2^{59.74}` B on `E_0` (in its storage bound), reused per band. emit9 orbits therefore start from empty rows, the
parent's state, and leave rows as the parent does; the parent's
end-of-band flush empties every row before the next band's phase 1. The price of each case is in the pool (below).

**Orbit selection (computable on the node, phase 1).** An orbit runs emit8 iff all of these hold:
- `pt_cert` and `orbit_check` pass (proof.md §8.3);
- the zero-node a-map has rank 3 (Lemma E2b; an orbit with rank `< 3` runs emit9);
- `M_j(o) = 3 HB_theta(o, cp - u_j c) + 3 <= 2046` for every bit-14 tier and `<= 4090` for the full-flush tiers;
- `W2(o) <= 4090` (Lemma E4);
- `S(o) <= 0.6` Ir, where `S(o) = (sum_j 2 M_j(o)/budget_j x SW_j + 2^{28} + 8) / (N_G(o)/2)` (`8`: Lemma E4 stubs).

`SW_j` = one sweep of tier `j`: `N_j x 42/32` Ir (bit-14) or `N_j x 139` (full flush, every row charged
as flushed: test/loop `7`, `bl` `1`, flush `8`, handoff `73`, receiver part `50`) plus entry/exit/padding; `N_j = w_j N_sc`,
`w_j = ((j+1)^3 - j^3)/16^3` (EXTRAP: rows ~ ellipsoid volume). `N_G/2`: Gaussian leaf count, one sign per pair.
`HB_IR = 2^{28}` bounds the per-orbit work by construction. The 6-d reduction (integral LLL, Cohen 2.6.7,
`delta = 99/100`) and the `HB_theta` table run under a live meter: every integer operation (products, sums,
comparisons, divisions; `MUL(w) = 4 w^2 + 4`, `DIV(w) = 12 w^2 + 20`, add/compare `w + 1`, actual words `w`) and every
table element (`5` Ir per shifted-add element incl. its loop head, `3` per max element, `65` per level-0 point) is
charged as executed; the budget check is inside each charge and on exhaustion the orbit is deferred. Every other machine
instruction is attached to a metered operation with at most `k = 4` extra (loop control, addressing, moves, the check),
and `2^{18}` covers kernel mod `p`, rank test, tier lookups, `W2`, `S`: work `<= 5 x metered + 2^{18} <= 2^{28}` for a
meter budget `2^{25.67}`. Pool maximum `2^{22.7}` metered (work `<= 2^{25.1}`): no orbit hits it.

**Price (FINITE, default check `emit8_sweep_pricing_ok`).** Every `ht_pool` orbit is priced by `price_orbit` with the
parent's HT loop (same seeds and draws): `p > P8`: `x9`; selected: emit8 leaf costs, bit-14 slow path
`(35 + 4 + 8 + 73 + 50)/2045 = 0.0831` Ir/leaf and `S(o)`; deferred: `x9 + (HB_IR + C_LAT_LLL)/(N_G/2)`, `C_LAT_LLL = 2^{34.5} >= 2^{34.44}` (proven). Stored in
`emit8_pool.b85`; the default run regenerates orbits and must reproduce price and selection bit (metered work within its `ceil(10 log2)` bin) on regenerated orbits (2 in the
default run, `n` in part `emit8`); the pooled statistics use the 4,096 stored records.
`P8` maximises the smaller of `Delta - 3 SE` and its `N_G x 0.9` stress over the 32 stratum edges of this same pool
(SE not adjusted for the choice), so `0.4301` is a same-pool diagnostic; the charge `0.423` also
clears the next-best edge (`2^{57.6719}`: `0.4230`) and the `N_G x 0.9` stress (`0.4235`; stresses keep the nominal selection).
Parent's stratified estimator, `3,003/4,096` emit8 orbits: emit9 `6.9284 +/- 0.0124`, EMIT8-SWEEP `6.4850 +/- 0.0149`,
`Delta = 0.4435 +/- 0.0044`, `Delta - 3 SE = 0.4301`, pooled bound `R8 + 0.03 x 1.4742 + 3 x 1.03 SE =
6.5752 <= 6.589`; tier sizes `x 1.02`: `0.4289`. `N_G` amortisation: the parent's `Af`
heuristic (EXTRAP).

**Lemma E1 (leaf radius).** Every leaf emitted on an emit8 orbit has `Q(x) <= (1 + DELTA) T`, `DELTA = 1/200`.

*Proof.* emit8 orbits are PT orbits; Theorem B (proof.md §8.2) gives `eps <= 0.35 % < DELTA`. ∎

**Lemma E2a (row map).** The score row of a leaf `(a, b)` is a function of the raw `a` alone, and it is one of
`{+-S^k a : k = 0, 1, 2}`. Hence the raw `a` addressing a row `a_c` lie in `{+-S^k a_c}`: at most `6`, in `3` pairs
`{a', -a'}`.

*Proof.* C47's canonical representative (`checks_lattice._canon_cone_ref`) ranges over `B in {a, S a, S^2 a}` and
`A = +-B` (sign set by `a_3 - a_4 + a_5`) and keeps the largest key `(K D, A_3, A_3, A_4, A_5, A_0, A_1, A_2) + N`.
The key lists every coordinate of `A`, so two candidates tie on its a-part only if they have the same `A`; the
normalised b-part `N` (its sign set independently of `a`) only orders candidates with equal `A`. The row is `A`. ∎ The default run checks 120 random `(a, b)`: the row
never depends on `b`, lies in `{+-S^k a}` and is constant on that set.

**Lemma E2b (one sign per pair).** Fix an orbit, a row `a_c` and a pair `{a', -a'}` of its raw `a`. The leaves of the
row with a-part `a'` or `-a'` number at most `HB_theta(o, C(a_c)) + 1`, `C(a_c) = (1 + DELTA) T - 1764 F(a_c)`, if the
a-part of `b_0, b_1, b_2` has rank 3.

*Proof.* `Q(a, b) = 1764 F(a) + 1000 F(b)`, and `F` is sigma-symmetric, so `F(+-S^k a_c) = F(a_c)`. Map a leaf
`(a', b)` to `b` and a leaf `(-a', b')` to `-b'`. Both images lie in the coset `t + Lam_a` (`Lam_a = {b : (0, b) in
L_o}`, `(a', t) in L_o`) and in `1000 F <= C(a_c)` (Lemma E1). The map is injective on each sign; a collision means
`x` and `-x` are both emitted. Levels `11..3` enter the half-space (first nonzero of `x_11..x_3` positive, proof.md
§8.1), so this needs `x_{>=3} = 0`: the zero-prefix level-3 node, whose leaves are `x_0 b_0 + x_1 b_1 + x_2 b_2`.
With rank 3 the a-part determines `(x_0, x_1, x_2)`, so at most one collision per pair. The coset count is at most
`HB_theta` (Lemma E2c). ∎

**Lemma E2c (`HB_theta`, an upper bound).** For GS norms `r_0..r_5` of an LLL basis of `Lam_a` (under `1000 F`) and radius
`C`, the table of `checks_emit8.hb_theta_table`, the worst-centre upper bound HB_theta (integer arithmetic on exact rationals), is `>=` the number of points of any translate
within `C`. It is not exact: e.g. for `Z^2` and `C = 0.499` at most 2 points fit, while the table gives 3.

*Proof.* Level 0: an interval of length `2 sqrt(rem/r_0)` holds `<= floor(2 sqrt(rem/r_0)) + 1` integers. Level
`k`: whatever the higher coordinates, the centre `c_k` has distance `theta in [0, 1/2]` to `Z`, and the integers
sorted by distance are `j + theta`, `j + 1 - theta` (`j >= 0`). On each of 32 intervals `theta in [i, i+1]/64`
they are at least `(64 j + i)/64` and `(64 (j+1) - i - 1)/64`; the count is `<=` the maximum over intervals of the
sum of level-`k-1` counts at the remaining radius. Radii are on a grid of `2,048` steps of `C/2048`; a used energy
`e` is replaced by `floor(e / step)` grid steps, so the remaining radius is rounded up, and the table is
non-decreasing. All of it is integer arithmetic on the exact rationals `r_k`, `C`; every step can only over-count. ∎ Live: the default run recomputes `HB_theta` from the seed (6-d LLL over `Q`).

**Corollary E2.** A row `a_c` of tier `j` receives at most `M_j(o) = 3 HB_theta(o, cp - u_j c) + 3` leaves of `o`
(`HB_theta` grows with the radius; `C(a_c) <= cp - u_j c`).

**Lemma E3 (row capacity, tier sweeps, band ordering).** No row slot overflows. A row slot is the already charged
32 KiB skewed slot; records sit at `slot + 0x18 + 8 n`; rows are capped at `n <= 4090` (Lemma E5 needs indices `n, n + 1`), so
`slot = cursor & ~0x7fff`, and bit 14 of the cursor is set iff `n >= 2045`.
1. Per tier and band, emit8 orbits run in sequence; before an orbit whose `M_j` would bring the tier's running sum
   above its budget (`2046` bit-14, `4090` full flush), tier `j` is swept (next fit).
2. A bit-14 sweep (`sweep8_tier` -> `sweep8_ls64`) flushes every row of the tier with bit 14 set and leaves every row
   with `<= 2044` records; between two sweeps a row gains `<= 2046` (Corollary E2), so it holds `<= 4090`.
3. A full-flush sweep (`sweepff_tier`) flushes every non-empty row (`cursor & 0x7fff != 0x18`) and leaves every row
   empty; between two sweeps a row gains `<= 4090`.
4. Phase 1 of each band ends with `sweepff_tier` on every tier (every non-empty row flushed through Lemma E5,
   charged in `misc`) and `dummy_reset_close` (2 ops, inside that charge): at phase-2 entry every real row cursor is
   empty (`slot + 0x18`) and the dummy cursor is at its parent initial value (dummy slot `+ 0x18`; its records are
   never read), the parent's state; emit9, PT or not, runs unchanged (emulated: 2,047 dummy stores of `emit9_step1`
   with its flush at `slot + 0x4000`, 3 on a closed row).
5. The dummy cursor `ptrs[0]` lies in no tier range: no sweep reads or flushes it (Lemma E4, step 4). The parent's end-of-band
   flush empties every row before the next band's phase 1.

Next fit gives `<= 2 sum_o M_j(o)/budget_j + 1` sweeps per tier and band (`+1`: the closing sweep); only emit8 orbits
touch rows between closing sweeps. *Proof:* the bounds above and the executed kernels (`{count, tag}` header, cursor
reset to `slot + 0x18`, return address in `x24`/`x22`); `emulate_sweeps` runs both tier sweeps on cursors at `0..4090`
records and a dummy cursor at `300,000` (full rows flushed once, rest and dummy untouched, return reached; a closing full flush leaves every cursor empty with every record delivered once); `register_scan`: no `x18`, no other write of `x30`, `x22`, `x24`, `x25`. ∎

**Lemma E4 (dummy cursor).** The dummy row (out-of-domain `a_tab` entries, `&ptrs[0]`) never overruns its slot.

*Proof.* Its cursor is the word `ptrs[0] = [ORBA + O_PTRS]`. The parent's `node_L2` sets it to `[ORBA + O_PTR0]` (the
dummy slot `+ 0x18`) for every L2 candidate, in both flavours (`kernels_pt.s`, KERNELS.md §5.2). The two entries that
do not pass `node_L2`, `m = 1, 0`, enter through `e8_entry_m1/m0` (4 ops: the same reset, then `b pt_entry_m*`,
`x0 = ORBA` unchanged; each at most once per orbit). So between two resets the dummy receives at most the leaves of
one L2 candidate (or one `m = 1, 0` entry): `<= W2(o) = prod_{k=0,1} (floor(2 sqrt(cp/r_k)) + 1)`, exact over the two
lowest reduced levels for any centre. Selection requires `W2(o) <= 4090`, so it stays in the dummy row's 32 KiB slot.
It is never read. ∎ `dummy_entries` (parent emulator): the stubs reset a dirty word, then the parent loads its
descriptor; a level-3 node from a dirty word passes the parent's check, `node_L2` resetting it at every candidate.

**Lemma E5 (page handoff, receiver cost).** A flushed page holds `n <= 4090` records. If `n <= 2044`, `handoff32k`
(33 ops, counted) writes `{n, tag}` at `slot + 8` and sends one part. Else it first does all writes: `{2044, tag}` at
`slot + 8`; records 2044 and 2045 (if present) moved to indices `max(n, 2046)` and after (`<= 4091`, in the slot);
`{n - 2044, tag}` at record 2044 (`slot + 0x3ff8`). Part 1 (header + records `[0, 2044)`) and part 2 (header +
records `[2046, n)` + the moved ones) are then disjoint framed pages of `<= 16,384` B each, sent with the parent's 16
KiB handoff (`20` Ir); no byte is written after its send. Charge per flushed page `33 + 2 x 20 = 73` Ir, plus `50` Ir
receiver work for the second part; records cost `C_LAT_APPLY` as before. ∎ `emulate_sweeps` records each part, flags
any write into an already sent part, and checks headers and every record for `n = 2045, 2046, 2047, 4090`.

**Grades.** KERNEL: segment counts. EXACT: Lemmas E2a-E2c, `W2`, slots. FINITE: pool price. EXTRAP: `N_G`
amortisation, tier sizes. Charged: send `20`, receiver part `50`, relabel `256`/row.
