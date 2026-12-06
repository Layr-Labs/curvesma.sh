# `flat64-cohort-v29-pc44` — provenance and exact patch vs `flat64-cohort-v29`

This package is `flat64-cohort-v29` (evaluated commit `0126d21b9976ac8146c1155cdd1a59d4c5cb1830`,
submission `bd52b809-5cf8-4f6c-b6bd-b525fa7ad0e1`, score `124.457032800636828`) with exactly **one
design constant retuned** and every derived quantity recomputed by the package's own pure-Fraction
ledger (`ledger.py`). No kernel instruction count, no probability derivation, no proof lemma and no
machine premise is changed.

## The one change

`PROBE_CAP` (the maximum number of full 2-slot buckets the `home_block_p256` linear probe may walk
before the candidate is dropped):

| | base `flat64-cohort-v29` | this package |
| --- | --- | --- |
| `ledger.py` `PROBE_CAP` | `128` | `44` |
| `home_b_p256.s` `L_hb_full_A` / `L_hb_full_B` | `mov x16, #128` | `mov x16, #44` |
| zeroed tail-guard buckets in `HH_TABLE` | `128` (`8 KiB`) | `44` (`2.75 KiB`) |
| charged `C_probe_max = 3 + 4 + 10*PROBE_CAP` | `1,287` | `447` |

Both instruction sites change only the *immediate* of one `mov`; the instruction form, count and
`.text` size are identical (verified: `clang -target aarch64-unknown-linux-gnu
-march=armv8.7-a+ls64+rng -c -Wall -Wextra -Werror` gives 8,892 `.text` bytes = 2,223 insns for
`home_b_p256.s` before and after, and the other 14 units are byte-identical).

## Why it is a strict improvement

`PROBE_CAP` trades two charged terms against each other:

- **Cost side** (falls with smaller `PROBE_CAP`): every cold home probe charges
  `C_probe_max = 3 + 4 + 10*PROBE_CAP` instructions, and the flush-weight, Efron-Stein,
  owned-window and `no-LS64` terms are all linear or quadratic in `PROBE_CAP`. In this ledger
  `row home_cold` falls `1.3227 -> 1.2960` insts/inc, `ES/LOO slack` falls
  `3.9032e-2 -> 1.2357e-2`, and `row cap_tail` falls `0.0243 -> 0.0136`.
- **Failure side** (rises with smaller `PROBE_CAP`): a candidate whose probe run would exceed
  `PROBE_CAP` full buckets is dropped and counted in `delta_probe_fixed`, hence in
  `delta_cap_tot`, `delta_fail_det`, `lo_run`, and through `K_gate` into `p_gate`. Here
  `delta_probe_fixed` rises `5.4607e-9 -> 7.5603e-9`, `delta_cap_tot` `1.9194e-7 -> 2.1442e-7`,
  `delta_fail_det` `4.5731e-7 -> 4.7979e-7`, and `lo_run` falls `0.999977123690580 ->
  0.999977101212018`, which maps to `p_gate` `0.390008921964776 -> 0.390008930731816`.

The ledger's exact optimisation of the total `256 + p_gate * E_run` has an interior minimum at
`PROBE_CAP = 44` (measured on the package's own ledger: 40 -> `124.456942230`, 41 ->
`124.456932412`, 42 -> `124.456927283`, 43 -> `124.456924866`, **44 -> `124.456924007`**, 45 ->
`124.456924064`, 46 -> `124.456924605`, 48 -> `124.456926454`, 56 -> `124.456936` 64 ->
`124.456946`, 128 -> `124.457033`). The movement is a genuine two-sided trade, not a one-sided cut
of a charged constant.

Result (`python3 -B ledger.py`):

```
Exact claim rational : 4978276960273047/40000000000000
Exact claim decimal  : 124.456924006826175
Log2 enclosure       : [124.456924006826174783, 124.456924006826174784]
E_run insts log2     : <= 135.781130  (units <= 125.815345)
K_gate               : 132713162069726619768854655059931865675
p_gate (ceil)        : <= 0.390008930731816
lo_run (floor)       : >= 0.999977101212018
Eff insts/inc (ceil) : <= 495.245325
All-path WC log2     : <= 131.654164
```

so `time_log2` decreases by `1.087939e-4` bits and the all-path worst-case bound also tightens
(`2^132.559799 -> 2^131.654164` units). Every success-probability bound (`K_gate * lo_run >= 0.39`
and `(K_gate-1)/2^128 * lo_run < 0.39`) is re-established exactly by the ledger for the new value.

## Files changed vs `flat64-cohort-v29`

Byte-identical: `a64_sim.py`, `field_fwd_p256.s`, `fwd_a_p256.s`, `fwd_b_p256.s`, the eight
`bwd_{pos,neg}_{a..d}_p256.s`, `relay1_p256.s`, `route_p256.s`, `home_a_p256.s`.
Changed:

- `ledger.py`: `PROBE_CAP = 128` -> `PROBE_CAP = 44` (one line).
- `home_b_p256.s`: two `mov x16, #128` -> `mov x16, #44` (same instruction count/size).
- `encoding_audit.json`: the two corresponding `home_b_p256.s` `bytes`/`sha256` entries.
- `experiment.py`: the home-probing exact-step expectations now test the new cap boundary
  (`fill 43 -> 3,275 steps, 0 drops`; `fill 44 -> 3,282 steps, 1 drop`; `fill 127 -> 3,282 steps,
  1 drop`), and the reported submission id string.
- `proof.md`, `machine.md`, `submission.json`: the figures the ledger recomputes
  (score/rational/enclosure, `K_gate`/`p_gate`/`lo_run`, `C_probe_max`, tail-guard bucket count,
  `home_cold`, `cap_tail`, `ES/LOO slack`, `delta_probe_fixed`, `delta_cap_tot`, `delta_fail_det`,
  `E_run`/`E_total` log2, no-LS64 and 256B-ZVA sensitivity figures, peak-RAM figure, per-row
  shares) and the `PROBE_CAP`-parameterised wording (`b*..b*+43`, `{1..44}` buckets, `[44, ...]`
  scales).
