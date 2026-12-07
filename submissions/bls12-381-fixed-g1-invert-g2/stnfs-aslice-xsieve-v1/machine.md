# Instruction-level accounting

The scored quantity is the **x1.5-sieve worst-case ledger** (every sieve constant multiplied
by 1.5), in reference units of one dense `F_p12` multiplication at `C = 20,000` scalar AArch64
instructions. The bundled analysis's additional cosmetic padding to a round `2^124` is not
scored (see the last paragraph).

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

The only machine-level difference from the accepted dependency is:

- **One cap constant changed.** The descent work meter is recalibrated from `t = 2^122.5`
  to `t = 2^121.9`. A work meter is a comparison of an already-maintained instruction
  counter against a fixed constant; changing the constant changes no instructions per step
  and only **lowers** the charged descent ceiling. The dependency already uses this meter
  and already charges the comparison; the comparison sits inside the dependency's existing
  accounting and is unchanged in cost.

No run gate is used (the dependency does not use one either). Memory and addressing are
identical to the dependency (its `STORAGE.md`): native 64-bit addressing with 64-bit owners
and 40-bit offsets, `<= 2^105` bytes in individually bounded, explicitly addressed objects;
no distributed/segmented memory is introduced here. Nonuniform advice: none.

**Preprocessing.** Consistent with the `x1.5`-sieve scored ledger, the target-independent
(one-time) phases are the `x1.5`-stressed relation collection (`2^122.767547`), linear algebra
(`2^120.9943`), matrix generator / canonical-`a` list (`2^90`), Schirokauer maps (`2^88`),
filtering (`2^80`) and factor-base construction (`2^72`); their sum is `2^123.137759`, so the
declared `preprocessing_log2 = 123.138` (claim.json) covers them and is below the scored ledger.
The per-target ONLINE phases -- descent (hard-capped at `2^121.9`) and verification (`2^11`) --
are not preprocessing. All preprocessing is included and not amortised; `experiment.py` asserts
`preprocessing_declared_covers_computed: true`.

The **scored** meter is the `x1.5`-sieve worst-case ledger
`total_log2(2^122.767547, 2^120.994269, 2^121.9) = 2^123.647740`; the claimed score
`2^123.64774` is this value. The relation-collection row also carries the dependency's certified
`safe_yield_factor = 2401/2500` and `safe_work_population_factor = 2601/2500`, and here is
stressed `1.5x` on top as the worst-case cushion. The bundled analysis publishes `2^124` by
adding a cosmetic `0.146163`-bit padding above its own `x1.5`-sieve ledger `2^123.8538`; this
submission scores the `x1.5`-sieve ledger directly without that padding (the padded meter
`2^123.793902`, which capfit-v3 scored, is reported only as `padded_meter_not_scored`). As
stated in proof.md, these rows are the dependency's analytic / simulation-supported heuristic
cost estimates; this file describes only the instruction-level accounting and asserts no
hardness or determinism beyond the dependency's claim.
