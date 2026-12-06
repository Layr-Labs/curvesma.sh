# `flat64-cohort-v29-pc44` — provenance and exact patch vs `flat64-cohort-v29`

This package is `flat64-cohort-v29` (evaluated commit `0126d21b9976ac8146c1155cdd1a59d4c5cb1830`,
submission `bd52b809-5cf8-4f6c-b6bd-b525fa7ad0e1`, score `124.457032800636828`) with **one design
constant retuned** and **one proof step replaced by a Lemma-6-bounded arrival-delay domination**,
with every derived quantity recomputed by the package's own pure-Fraction ledger (`ledger.py`).

## Change 1 — `PROBE_CAP` 128 -> 44 (a cost constant)

| | base `flat64-cohort-v29` | this package |
| --- | --- | --- |
| `ledger.py` `PROBE_CAP` | `128` | `44` |
| `home_b_p256.s` `L_hb_full_A` / `L_hb_full_B` | `mov x16, #128` | `mov x16, #44` |
| zeroed tail-guard buckets (`HH_TABLE`) | `128` (`8 KiB`) | `44` (`2.75 KiB`) |
| charged `C_probe_max = 3 + 4 + 10*PROBE_CAP` | `1,287` | `447` |

Only the immediate of one `mov` changes at each site: identical instruction form, count and `.text`
size (`home_b_p256.s` = 2,223 instructions / 8,892 bytes before and after). The other 14 units are
byte-identical; `encoding_audit.json` was regenerated for the two changed `bytes`/`sha256` entries
(total stays 34,052 instructions / 136,208 `.text` bytes). The cap trades cost
(`C_probe_max`, flush weight, Efron–Stein term, owned window, `no-LS64` companion) against failure
(`delta_probe_fixed` via dropped candidates, hence `lo_run`, `K_gate`, `p_gate`); the package's own
ledger has an interior minimum (40 `124.456942230`, 41 `124.456932412`, 42 `124.456927283`,
43 `124.456924866`, **44 minimum**, 45 `124.456924064`, 46 `124.456924605`, 48 `124.456926454`,
56 `124.456936144`, 64 `124.456946281`, 128 `124.457032801`). `experiment.py`'s exact probing-step
expectations were updated to the new boundary with the simulator's own measured values
(`fill 1 -> 2,855/0`, `43 -> 3,275/0`, `44 -> 3,282/1`, `127 -> 3,282/1` steps/drops).

## Change 2 — Step A replaced by a bounded-arrival-delay domination (a proof repair)

The base wording claimed `c_probe(l) <= c_probe(l; T_g)` for the generation prefix `T_g` "by
monotonicity and Knuth order-invariance". That is unjustified: records are retained in partial
transport buffers across sub-group boundaries, so a leaf generated in sub-group `g` can be inserted
in a later sub-group, after later-generated records have occupied its probe window. Step A' in
`proof.md` now proves the required inequality in three parts:

1. **Delay bound (Lemma 6)**: Lemma 6's Stage 1 (`L_1 = 19`) plus sliding-window Stage 2
   (`L_23 = 36`) argument, `L_lag = 55`, guarantees that every record generated in sub-group `g` is
   delivered to its home and inserted by the end of sub-group `g + 55`; the final sub-group's
   deterministic 100 % partial drain covers the last window. Hence
   `O(l) subseteq T_{min(g+55, G-1)}`. No new rate/Chernoff claim is made.
2. **Set monotonicity (not order-invariance)**: the charged per-insertion count
   `3*1[primary occupied] + 4*1[Slot-1 match] + 10*K(b*) + (3/6/13)*1[L1/L144 verify]` is
   non-decreasing under adding a record, so `c_probe(l; O(l)) <= c_probe(l; T_{g+55})` — the
   superset that contains the later arrivals.
3. **Stopping-weight bookkeeping**: charge
   `sum_g ps_eff[g]*c_probe(l; T_{g+55}) = sum_{g'} ps_eff[g'-55]*c_probe(l; T_{g'})`;
   `ledger.py` evaluates exactly this via `w_delay[g'] = ps_eff[max(0, g'-55)]`. This over-charges:
   every leaf is inserted once, the insertions in sub-group `g'` are the leaves of `g'-55..g'`, and
   `ps_eff[g] <= ps_eff[g'-55]` over that range (weights are measurable w.r.t. the same
   `sigma`-fields as in item 4, so the Tower property applies); and `ps_eff[g-55] >= ps_lag[g]`, so
   the shifted weighting also dominates the previous one. Cost: `home_cold` `1.2960 -> 1.3009`
   insts/inc.

Steps B and C were updated to carry `T_{g+55}` (leave-one-segment-out and the Efron–Stein
conditional expectation).

## Result (`python3 -B ledger.py`)

```
Exact claim rational : 124456938098935849/1000000000000000
Exact claim decimal  : 124.456938098935849
Log2 enclosure       : [124.456938098935848263, 124.456938098935848264]
E_run insts log2     : <= 135.781144  (units <= 125.815360)
K_gate               : 132713162069726619768854655059931865675
p_gate (ceil)        : <= 0.390008930731816
lo_run (floor)       : >= 0.999977101212018
Eff insts/inc (ceil) : <= 495.250163
All-path WC log2     : <= 131.654164
no-LS64              : 124.714451717720785   (+96.35 insts/inc)
256B DC ZVA          : 124.468202754500558   (+3.89 insts/inc)
```

`time_log2` is `9.470e-5` bits below the base package; the all-path worst-case bound tightens from
`2^132.559799` to `2^131.654164` units; both gate inequalities against `SUCCESS_TARGET = 39/100`
are re-established exactly.

## Files changed vs `flat64-cohort-v29`

Byte-identical: `a64_sim.py`, `field_fwd_p256.s`, `fwd_a_p256.s`, `fwd_b_p256.s`, the eight
`bwd_{pos,neg}_{a..d}_p256.s`, `relay1_p256.s`, `route_p256.s`, `home_a_p256.s`.
Changed: `ledger.py` (`PROBE_CAP` and the `w_delay` weighting), `home_b_p256.s` (two `mov`
immediates), `encoding_audit.json` (two entries), `experiment.py` (probe expectations and the
submission id string), `proof.md` (Step A'/B/C and the recomputed figures), `machine.md`,
`submission.json`, and this file.
