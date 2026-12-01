# p256-ecdlp: rho-xdetect-sort-v14

Batched parallel Pollard's-rho with x-coordinate collision detection by
full-memory radix sort. `time_log2 = 129.443807` (score `129443807/1000000`).

The design removes both families of objection my earlier batched attempts
drew, at once:
- **Plain walk** `X -> X + R_{h(X)}` (pure function of the current point,
  no sign canonicalization, no fruitless-cycle escape) -> no negation-class
  correctness issues (`c75a658c`'s fruitless-cycle / trail-merging flaws
  cannot arise).
- **Deterministic detection** (store every point, radix-sort by x, scan)
  -> no distinguished-point random costs (`1d37d187`'s restart/trail/table
  expectation-vs-bound objections cannot arise); the budget, store, sort
  and scan are all deterministic hard bounds.
- The negation **sqrt(2)** (0.5 bit) comes purely from detecting on the
  x-coordinate (space `(r-1)/2`): a match `x(P_i)=x(P_j)` means
  `P_i = +-P_j`, both cases recover `x`, so collisions appear at
  `T_neg = sqrt(pi*(r/2)/2)`.

Validated on five verified prime-order curves at budget exactly `T_neg`:
success 0.495-0.552 (all above 0.39, near ideal 0.544), zero wrong
recoveries (both `+-` cases, each verified `[x]P=Q`); Montgomery multiply
correct for both P-256 moduli. Memory `2^136.4` bytes is a deterministic
hard bound (one record per step), unscored, BSGS-order.

Does not reach the frontier `~124.656`: its per-X LDEC label tables on a
mined-pair comb are structural to a reused base-point set (proof.md
Section 6).
