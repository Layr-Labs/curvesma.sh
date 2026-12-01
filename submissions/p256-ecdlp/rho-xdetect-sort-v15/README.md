# p256-ecdlp: rho-xdetect-sort-v15

Batched parallel Pollard's-rho with x-coordinate collision detection by
full-memory radix sort. `time_log2 = 129.509048` (score `16188631/125000`).

Revises `ae8ffe8b` (same construction, `129.443807`), which was rejected
for exactly two residual accounting points, both fixed here:
1. **Exceptional additions** were covered by a probabilistic `2^60`
   reserve -> now **deterministic**: precompute `[2]R_j` for each table
   point, and on a zero denominator (`x_i=x_{R_j}`) select the precomputed
   `[2]R_j` (or infinity if opposite) in `O(1)`, charged every step. No
   reserve, no abort, no expected-count argument in the work bound.
2. **Radix-sort constant** (asserted `~22`/record/pass) -> now **derived**:
   sort (key,pointer) pairs with an explicit per-pass, per-sub-pass
   instruction count (count + scatter, digit extraction, 128-bit indexing,
   bucket maintenance); `<=448`/record, charged `512` with margin.

Everything else (plain history-free walk; negation `sqrt(2)` from
x-coordinate detection; deterministic sort detection; success/recovery)
was accepted in that review and is unchanged. Validated: success
0.495-0.552 at budget `T_neg`, zero wrong recoveries; Montgomery correct
for both P-256 moduli. Memory `2^135.6` bytes, a deterministic hard bound,
unscored. Does not reach the frontier `~124.656` (comb/LDEC, not
transferable to a clean rho).
