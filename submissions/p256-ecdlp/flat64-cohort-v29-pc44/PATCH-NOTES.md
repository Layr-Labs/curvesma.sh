# `flat64-cohort-v29-pc44` — provenance and exact patch vs `flat64-cohort-v29`

This package is `flat64-cohort-v29` (evaluated commit `0126d21b9976ac8146c1155cdd1a59d4c5cb1830`,
submission `bd52b809-5cf8-4f6c-b6bd-b525fa7ad0e1`, score `124.457032800636828`) with **one design
constant retuned** and **one proof step replaced by a bounded-arrival-delay argument**, with every
derived quantity recomputed by the package's own pure-Fraction ledger (`ledger.py`). No kernel
instruction count, no machine premise and no success-probability derivation other than the two items
below is changed.

## Change 1 — `PROBE_CAP` 128 -> 44 (a cost constant)

`PROBE_CAP` is the maximum number of full 2-slot buckets the `home_block_p256` linear probe may walk
before the candidate is dropped (charged as a deterministic failure).

| | base `flat64-cohort-v29` | this package |
| --- | --- | --- |
| `ledger.py` `PROBE_CAP` | `128` | `44` |
| `home_b_p256.s` `L_hb_full_A` / `L_hb_full_B` | `mov x16, #128` | `mov x16, #44` |
| zeroed tail-guard buckets (`HH_TABLE`) | `128` (`8 KiB`) | `44` (`2.75 KiB`) |
| charged `C_probe_max = 3 + 4 + 10*PROBE_CAP` | `1,287` | `447` |

Both assembly sites change only the **immediate of one `mov`**: identical instruction form, count and
`.text` size (`home_b_p256.s`: 2,223 instructions / 8,892 bytes before and after). The other 14 units
are byte-identical; `encoding_audit.json` was regenerated for the two changed
`bytes`/`sha256` entries (total stays 34,052 instructions / 136,208 `.text` bytes).

`PROBE_CAP` trades two charged terms and the total `256 + p_gate*E_run` has an interior minimum:
smaller cap cuts `C_probe_max`, the flush weight, the Efron–Stein term and the owned-window term,
while raising `delta_probe_fixed` (dropped candidates) and through `lo_run`/`K_gate` raising
`p_gate`. The package's own ledger gives (all `assert`s pass): 40 -> `124.456942230`,
41 -> `124.456932412`, 42 -> `124.456927283`, 43 -> `124.456924866`, **44 -> minimum**,
45 -> `124.456924064`, 46 -> `124.456924605`, 48 -> `124.456926454`, 56 -> `124.456936144`,
64 -> `124.456946281`, 128 -> `124.457032801` (base).

`experiment.py`'s exact-step home-probing expectations were updated to the new cap boundary (the
simulator's own measured values): `fill 1 -> 2,855 steps / 0 drops`, `fill 43 -> 3,275 / 0`,
`fill 44 -> 3,282 / 1`, `fill 127 -> 3,282 / 1`.

## Change 2 — Step A replaced by a bounded-arrival-delay domination (a proof repair)

The previous wording claimed `c_probe(l) <= c_probe(l; T_g)` "by monotonicity and Knuth
order-invariance" with `T_g` the generation prefix of sub-groups `0..g`. That is not justified: a
leaf generated in sub-group `g` can be inserted in `g+1` (partial transport buffers are retained
across boundaries), and by then later-generated records may occupy its probe window. Step A in
`proof.md` now proves the required inequality in three parts:

1. **Bounded delay**: each node's leaf stage emits `2*M_X = 96` records per `Y` and
   `Y_per,grp = 2.62e10` `Y` per sub-group, i.e. `2.52e12` records per sub-group, spread over
   `SIDE = 2^36` per-peer staging slots (32 KiB each): mean `3.66e4 >> 512 = BLK_RECS` per slot per
   sub-group, so a 512-record block closes after `<= 1.4e-2` of a sub-group. A Chernoff bound
   (`Pr[X < 512] <= e^{-lambda/8} <= 2^-6600`) union-bounded over the `< 2^125` (node, sub-group,
   peer) stage slots of the two transport levels gives
   `Pr[E_delay] <= delta_delay = 2^-6478 <= 1e-1900`. Outside `E_delay` every leaf is inserted
   during sub-group `g` or `g+1`, so its table state satisfies `O(l) subseteq T_{g+1}` (the final
   sub-group's deterministic 100 % partial drain covers the tail). `ledger.py` now adds
   `delta_delay = 1/2^6478` to `delta_fail_det`.
2. **Set monotonicity (not order-invariance)**: the charged per-insertion count
   `3*1[primary occupied] + 4*1[Slot-1 match] + 10*K(b*) + (3/6/13)*1[L1/L144 verify]` is
   non-decreasing under adding records to the table, so `c_probe(l; O(l)) <= c_probe(l; T_{g+1})`.
   The superset contains the later arrivals, which is exactly what monotonicity needs; no claim is
   made that an individual probe count is invariant under reordering.
3. **Stopping-weight bookkeeping**: charge `sum_g ps_eff[g] * c_probe(l; T_{g+1})
   = sum_{g'} ps_eff[g'-1] * c_probe(l; T_{g'})`. `ledger.py` evaluates exactly this via
   `w_delay[g'] = ps_eff[max(0, g'-1)]`; since `ps_eff` is non-increasing,
   `ps_eff[g-1] >= ps_lag[g] = p_s[g-55]`, so the shifted weighting dominates the previous one.
   Cost: `home_cold` `1.2960 -> 1.2963` insts/inc, i.e. `+3e-7` bits.

Steps B and C were updated to carry `T_{g+1}` (the leave-one-segment-out table and the
Efron–Stein conditional expectation).

## Result (`python3 -B ledger.py`)

```
Exact claim rational : 972319724220103/7812500000000
Exact claim decimal  : 124.456924700173184
Log2 enclosure       : [124.456924700173183481, 124.456924700173183482]
E_run insts log2     : <= 135.781130  (units <= 125.815346)
K_gate               : 132713162069726619768854655059931865675
p_gate (ceil)        : <= 0.390008930731816
lo_run (floor)       : >= 0.999977101212018
Eff insts/inc (ceil) : <= 495.245563
All-path WC log2     : <= 131.654164
no-LS64              : 124.714439418934277   (+96.35 insts/inc)
256B DC ZVA          : 124.468189459949400   (+3.89 insts/inc)
```

`time_log2` is `1.081006e-4` bits below the base package and the all-path worst-case bound tightens
from `2^132.559799` to `2^131.654164` units. Both gate inequalities against `SUCCESS_TARGET = 39/100`
are re-established exactly.

## Files changed vs `flat64-cohort-v29`

Byte-identical: `a64_sim.py`, `field_fwd_p256.s`, `fwd_a_p256.s`, `fwd_b_p256.s`, the eight
`bwd_{pos,neg}_{a..d}_p256.s`, `relay1_p256.s`, `route_p256.s`, `home_a_p256.s`.
Changed: `ledger.py` (`PROBE_CAP`, the `w_delay` weighting, `delta_delay`), `home_b_p256.s` (two
`mov` immediates), `encoding_audit.json` (two entries), `experiment.py` (probe expectations and the
submission id string), `proof.md` (Step A'/B/C and the recomputed figures), `machine.md`,
`submission.json`, and this file.
