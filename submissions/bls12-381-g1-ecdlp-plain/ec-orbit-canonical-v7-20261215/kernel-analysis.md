# Kernel analysis: bls12-381-g1-ecdlp-plain (v7)

Priced kernel: CIOS Montgomery multiplication (R = 2^384) with final conditional subtraction, priced at M = S = 383, exactly the track cost-model reference count for a fully-reducing BLS12-381 base-field multiplication (the reference derivation measures the blst base-field multiplication at 383 scalar AArch64 instructions and rounds 6M = 2298 to C = 2000); no count below that reference is claimed, squaring is priced at the same 383 with no squaring discount, and the supplied C assembly (220 instructions in-function including ret, plus call = 221) is correctness evidence only and is not the priced count.

- Supplied exact C source: `fp_mont.c`; supplied AArch64
  assembly: `fp_mont.s` (count method: non-directive,
  non-label instruction lines in the function body, operand-less
  `ret` included; branchless code, so static count equals dynamic
  count where the compiled count is the pricing basis).
- Precondition: canonical inputs in `[0, p)`. Postcondition: exact
  residue in `[0, p)`, final conditional subtraction inside the
  priced count. No lazy representative leaves the kernel, so every
  leaf-pipeline value and the canonical orbit representative are
  over canonical residues.
- `verify_kernel.py` compiles and runs the exact supplied C code
  on edge cases (0, 1, p-2, p-1 pairs, including a = p-1,
  b = p-2) plus random and near-p canonical inputs, asserting exact
  equality and output `< p`. `experiment.py` checks a limb-for-limb
  transliteration of the kernel algorithm against Python big
  integers, including the pre-subtraction bound `< 2p`.
- Squaring is priced at the same count as multiplication
  (M = S = 383); no squaring discount is claimed.
- No hand-assembly budget is claimed. Earlier hand budgets rested
  on a limb-product carry sequence that was algebraically wrong
  (incoming carry never added to the low limb); they are not used.
- Canonicalisation in v7 uses one constant multiplication plus canonical add/negate and compare/select sequences, itemised M + 128 and priced 576 in proof.md (above the itemisation, with margin); no chunk tables are used, so no auxiliary table construction/replication cost arises.
