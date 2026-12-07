# Instruction-level accounting

The scored quantity is the **x1.5-sieve worst-case ledger** (every sieve constant multiplied
by 1.5) at the **re-optimized descent cap `2^119.455`**, in reference units of one dense
`F_p12` multiplication at `C = 20,000` scalar AArch64 instructions. The bundled analysis's
additional cosmetic padding to a round `2^124` is not scored (see the last paragraph).

All sixteen ledger rows (relation collection, linear algebra, matrix generator, canonical
`a` list, Schirokauer maps, filtering, factor base, the two individual logarithms,
verification, and the rest) are charged with the **same instruction counts and
hand-written kernels** as the declared dependency `stnfs-aslice-v25p` (by G. Botrel),
whose `KERNELS.md`, `STORAGE.md`, `DESCENT.md`, `model16.py`, `descent16.py`, `config.json`,
production pools, measured statistics and the LA kernel `la_mac.s` are **bundled** under
`dependency-gbotrel-aslice-v25p/` (the four non-executed C/H sieve/ECM kernel sources are
omitted to fit the file-count limit; machine code is not required by the rules, and the
instruction counts come from `KERNELS.md` and the measurements) and whose per-row figures are
**re-evaluated in-process** by `experiment.py` (section 3 of proof.md). This submission introduces **no new kernel and
no new per-row instruction count**.

The machine-level differences from the accepted dependency are:

- **The descent schedule is re-optimized.** The descent is a tree of special-`q` sieve nodes;
  the *schedule* chooses, per node, the special-`q` level `n`, the inner split `iA`, the child
  counts `kA`/`kB`, and the ball radius `R` (plus the boot, whose level is constrained
  `n1 = 235 <= LMAX` so its children stay within the binned descent range, exactly as in gbotrel's
  shipped boot). These are scheduling choices, not new kernels or new instruction counts: every
  node is charged with the dependency's existing per-node cost formula (`descent16.node_cost`:
  LLL setup, sieve hits, survivor ECM, prime/ideal handling) and the same measured statistics.
  The re-optimized schedule lowers the model's expected two-log descent work `E[D]` from
  `2^120.466` to `2^118.028` while keeping every node feasible (`mu >= MIN_RELS`) with every
  `psi <= PSI_MAX = 0.8` (maximum node `psi` `0.479`, down from gbotrel's `0.653`; boot `psi`
  `0.624`, down from `0.679`; not every individual node improves). The bundled `evidence16.py`
  re-runs all eighteen internal checks (record widths, descent-plan feasibility, retention, ECM
  schedules, success) against this schedule.
- **One cap constant changed, consistent with the lower `E[D]`.** The descent work meter is
  recalibrated from `t = 2^122.5` to `t = 2^119.455`. A work meter is a comparison of an
  already-maintained instruction counter against a fixed constant; changing the constant changes
  no instructions per step and only **lowers** the charged descent ceiling. The dependency
  already uses this meter and already charges the comparison; the comparison sits inside the
  dependency's existing accounting and is unchanged in cost.

No run gate is used (the dependency does not use one either). Memory and addressing are
identical to the dependency (its `STORAGE.md`): native 64-bit addressing with 64-bit owners
and 40-bit offsets, `<= 2^105` bytes in individually bounded, explicitly addressed objects;
no distributed/segmented memory is introduced here. Nonuniform advice: none.

**Preprocessing.** Consistent with the `x1.5`-sieve scored ledger, the target-independent
(one-time) phases are the `x1.5`-stressed relation collection (`2^122.767547`), linear algebra
(`2^120.9943`), matrix generator / canonical-`a` list (`2^90`), Schirokauer maps (`2^88`),
filtering (`2^80`) and factor-base construction (`2^72`); their sum is `2^123.137759`, so the
declared `preprocessing_log2 = 123.138` (claim.json) covers them and is below the scored ledger.
The per-target ONLINE phases -- descent (hard-capped at `2^119.455`) and verification (`2^11`) --
are not preprocessing. All preprocessing is included and not amortised; `experiment.py` asserts
`preprocessing_declared_covers_computed: true`.

The **scored** meter is the `x1.5`-sieve worst-case ledger
`total_log2(2^122.767547, 2^120.994269, 2^119.455) = 2^123.245945`; the claimed score
`2^123.24595` covers this value. The relation-collection row also carries the dependency's certified
`safe_yield_factor = 2401/2500` and `safe_work_population_factor = 2601/2500`, and here is
stressed `1.5x` on top as the worst-case cushion. The bundled analysis publishes `2^124` by
adding a cosmetic `0.146163`-bit padding above its own `x1.5`-sieve ledger `2^123.8538` (at its
cap `2^122.5`); this submission scores its `x1.5`-sieve ledger `2^123.245945` directly without
that padding (the correspondingly-padded meter `2^123.392108` is reported only as
`padded_meter_not_scored`). As
stated in proof.md, these rows are the dependency's analytic / simulation-supported heuristic
cost estimates; this file describes only the instruction-level accounting and asserts no
hardness or determinism beyond the dependency's claim.
