# Instruction-level accounting

The scored quantity is the **expected total classical computation** (the sum of all charged
ledger rows at the operating point), in reference units of one dense `F_p12` multiplication
at `C = 20,000` scalar AArch64 instructions. The bundled analysis's `x1.5`-sieve worst-case
meter is reported for reference only (see the last paragraph) and is not scored.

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

**Preprocessing.** The target-INDEPENDENT (one-time) phases are relation collection
(`2^122.1826`), linear algebra (`2^120.9943`), matrix generator / canonical-`a` list (`2^90`),
Schirokauer maps (`2^88`), filtering (`2^80`) and factor-base construction (`2^72`). Their sum
is `total_log2 = 2^122.707465`, so the declared `preprocessing_log2 = 122.7075` (claim.json) is
the logarithm of all preprocessing rows, rounded up; it is below the scored total
`2^123.359516`. The per-target ONLINE phases -- the two individual logarithms / descent
(hard-capped at `2^121.9`) and verification (`2^11`) -- are the remainder of the total and are
not preprocessing. All preprocessing is included in the total and is not amortised over future
targets. `experiment.py` recomputes the preprocessing sum from the evaluated models and asserts
the declared bound covers it (`preprocessing_declared_covers_computed: true`) and sits below the
total.

The **scored** expected total classical computation is
`total_log2(2^122.1826, 2^120.9943, 2^121.9) = 2^123.359502` (relation collection dominates);
the claimed score `2^123.359516` is this rounded up. The relation-collection row already
carries the dependency's certified `safe_yield_factor = 2401/2500` and
`safe_work_population_factor = 2601/2500`. For reference only, the dependency's voluntary
`x1.5`-sieve worst-case meter is `2^123.793902`, set `0.1462` bits above its `x1.5`-sieve
ledger `2^123.647740`; that cushion is applied on top of the already-certified safe factors
and is not part of the total classical computation the rules score. As stated in proof.md,
these rows are the dependency's analytic / simulation-supported heuristic cost estimates;
this file describes only the instruction-level accounting and asserts no hardness or
determinism beyond the dependency's claim.
