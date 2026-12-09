# Toy low-limb-tail probe for the topcut kernel

This is finite toy evidence, not a production probability bound. The probe imports the bundled toy `experiment.py` only inside a read-only, no-network Docker container (`python:3.12-slim`, one CPU, 256 MiB, no privileges). Code: `topcut_toy_probe.py`. JSON files below contain every raw count and exact uniform-residue baseline. The bundled toy walk is unchanged from the package used for these counts.

Probe seed: `20261209123`; the published toy generator's default seed is `1`. A fixed random target and fresh R-row table are drawn per run. `fresh` samples are independent uniform subgroup points, routed through the same canonical six-class partition and selected table. `walk` samples are actual ordinary/traversal additions of the published checkpoint walk; doublings are counted by the walk but are not included among sampled additions. The five recorded outputs are `dx=x(T)-x(W)`, `dy=y(T)-y(W)`, `tt=x(W)-x(W+T)`, `x3=x(W+T)`, and `y3=y(W+T)`, all canonical modulo toy field q.

A `bits,width` tail is `f mod 2^bits in [2^bits-width, 2^bits)`. The program checks `(12,8)`, `(12,16)`, `(16,8)`, and `(16,16)`. The upper tail is analogous to the topcut condition after shifting the raw wrapped difference by its correction. Ratios divide the observed count by `sample count ×` the exact frequency of that interval among all field residues `0..q-1`.

| Curve / R | Fresh additions | Walk additions | Walk doublings | Max walk ratio (12,8) | Max walk ratio (16,16) |
| --- | ---: | ---: | ---: | ---: | ---: |
| q25 / 2048 | 100,000 | 400,275 | 59 | 1.360 (dy, 1063) | 1.361 (tt, 133) |
| q29 / 2048 | 100,000 | 400,039 | 47 | 1.034 (y3, 808) | 0.942 (y3, 92) |
| q29 / 8192 | 200,000 | 800,006 | 12 | 1.020 (dx, 1594) | 1.285 (tt, 251) |

The largest measured enrichment is below 1.5× for the 8-wide low-12 and 16-wide low-16 windows. In q25/R2048, `dy` shows a stable mild enrichment (1.36× over 400,275 walk additions at low12, width8); this is evidence against assuming exact uniformity. The q29/R8192 run has 800,006 additions and a maximum ratio below 1.3× on the same windows. These data support plausibility of a much looser tail cap, but they cannot certify a 2^-160 event on the full secp256k1 walk or independence under adaptive table reuse. The algebraic finite-fiber bound still requires a selected-table/random-walk equidistribution premise.

Raw outputs:

- `topcut-toy-q25-r2048.json`
- `topcut-toy-q29-r2048.json`
- `topcut-toy-q29-r8192.json`
