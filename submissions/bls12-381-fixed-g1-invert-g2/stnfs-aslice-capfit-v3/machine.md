# Instruction-level accounting

The scored quantity is the global instruction meter, in reference units of one dense
`F_p12` multiplication at `C = 20,000` scalar AArch64 instructions.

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
no distributed/segmented memory is introduced here. Nonuniform advice: none. Preprocessing
(relation collection, linear algebra, matrix generator, factor base, Schirokauer maps) is
included in the meter as the per-phase ledger rows and is not amortised.

The global meter is `2^123.794`, set `0.1462` bits above the dependency's `x1.5`-sieve
stress ledger (`2^123.647753`) -- the same absolute margin the dependency places above its
own `x1.5`-sieve ledger. The meter bounds the modelled worst-case ledger (`2^123.359515`),
the `x1.5`-sieve stress ledger (`2^123.647753`) and the hard-capped descent (`2^121.9`).
As stated in proof.md, these rows are the dependency's analytic / simulation-supported
heuristic cost estimates; this file describes only the instruction-level accounting and
asserts no hardness or determinism beyond the dependency's accepted claim.
