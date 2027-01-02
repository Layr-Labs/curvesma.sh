# v7000-honest-9dslab storage certificate

All logarithms are base two and all byte bounds are per cold run. Physical
`Ra = 295.24`; `SB.HL=350` is used only for conservative storage hulls.
The 9D computation uses `Ra_ram=296`, `aj=0.01`, and a 1.65-bit row pad.

The live 16-subshell table has maximum unstripped log2 bytes
66.50515269101506 and maximum stripped score-node log2 bytes
63.8936625291573. Its strip cap is `(2^64-2^56)` bytes, and every strip is
charged. The eight q-shells and 16 t-subshells are emitted by
`stor_bound.slab9d`; the crossing fractions are 0.2904630994509349 for eight
subshells and 0.24883926798293365 for sixteen.

Exact live node-class values are:

| Class | log2 bytes |
|---|---:|
| 9D score_node_log2 | 63.8936625291573 |
| list_node_log2 | 63.91888217422493 |
| emitter_log2 | 63.54927518385888 |
| f_node_log2 | 63.284142504744665 |
| crt14_node_log2 | 62.80736842916264 |
| machine_total_log2 | 98.03358478248748 |

Additional live bounds are score rows 98.02305074912191, b-coordinate node
51.450718320984336, list pool 63.906891095608515, and descent flush node
44.0. Every node class is below 64 log2 bytes, and machine total is below
100. The global RAM row remains 98.03358478248748. `w5170` uses `Nr=16` and
`136.25*1.05=143.0625 <= 143.1`.

The 3D box is included in list storage rather than treated as free memory.
The two-sided lookup returns both adjacent entries and rejects overflow;
16-subshell strip crossings are charged in both storage and instructions.
No remote aperture, unbilled shared arena, or uncharged context transfer is
used. `flat_shared_arena` and all hardware-feature sensitivities remain live.

The 130-row strict ladder is stored without truncation in `c6_data.b85`.
The NC37 cap is `1.08e-9`. The packed 14-shell plus seven-bin witness table
contains costs and positive Gram-norm sums, and default audit regeneration
must reproduce it exactly. The table's SHA-256 prefix is
`8d7548e7f3b3b32f`; boot blob SHA-256 prefix is `8cca9ae063529eb6`.
