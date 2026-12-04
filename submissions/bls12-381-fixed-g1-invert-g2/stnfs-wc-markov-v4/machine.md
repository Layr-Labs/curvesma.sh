# Instruction-level accounting

The scored quantity is `W = H + R/C`, `C = 20,000` scalar AArch64 instruction
equivalents per reference dense `F_p12` multiplication.

All sixteen ledger rows (relation collection, linear algebra, matrix generator,
canonical `a` list, Schirokauer maps, filtering, factor base, wide factor-base
lattices, rec7 bases, numerical certificate, verification, `P_g` product tree, the
two individual logarithms, the band-2/ECM split, scan survivor cold path, band
split) are charged with the **same instruction counts and hand-written kernels** as
the declared dependency c37-la (`7a60c00b-b8eb-43e2-b82f-c3fb3092ce51`), whose
`KERNELS.md`, `STORAGE.md`, `DESCENT.md`, `model16.py`, `descent16.py` and
`refinement.json` document them. This submission introduces **no new kernel and no
new per-row instruction count**.

The only machine-level differences from c37-la are:

- **No run-gate draw.** c37-la's step 0 draws a 64-bit word `u` and stops unless
  `u < K`. This submission deletes that draw. Deleting it removes work; it cannot
  add any.
- **Two cap constants changed.** The two work meters are re-calibrated from
  `t = 2^125` (two logs) to `t_log = 2^110.2`, and the band-2/ECM meter to
  `t_band = 2^104`. A work meter is a comparison of an already-maintained unit
  counter against a fixed constant; changing the constant changes no instructions
  per step and only lowers the charged ceiling. Both comparisons sit inside the
  existing wrapper slack (`2^66` units, c37-la section 1), which is unchanged and
  already counted.

Memory and addressing are identical to c37-la (its `STORAGE.md`): native 64-bit
addressing, no distributed/segmented memory introduced here. Nonuniform advice:
none. Preprocessing (relation collection, linear algebra, matrix generator, factor
base, Schirokauer maps) is included in `W` as the per-phase ledger rows and is not
amortized. As stated in proof.md, these rows are c37-la's analytic/simulation-supported
heuristic cost estimates (several carry two-standard-error allowances); this file
describes only the instruction-level accounting and asserts no hardness or determinism.
