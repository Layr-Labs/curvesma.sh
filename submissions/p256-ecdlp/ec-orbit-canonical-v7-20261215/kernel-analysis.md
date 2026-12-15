# Kernel analysis: p256-ecdlp (v7)

Priced kernel: corrected sparse-CIOS Montgomery multiplication (p' = 1, fifth limb kept exactly, branchless final conditional subtraction), priced at its compiled AArch64 count M = S = 157 including prologue, loads, stores and the operand-less ret; the code is branchless and fully unrolled, so static count equals dynamic count.

- Supplied exact C source: `mont_sparse_fixed.c`; supplied AArch64
  assembly: `mont_sparse_fixed.s` (count method: non-directive,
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
  (M = S = 157); no squaring discount is claimed.
- No hand-assembly budget is claimed. Earlier hand budgets rested
  on a limb-product carry sequence that was algebraically wrong
  (incoming carry never added to the low limb); they are not used.
- No canonicalisation multiplication is needed on this track: the canonical Montgomery x-coordinate representative itself is the orbit representative (negation leaves x unchanged); canonical add/subtract in leaf generation is charged in the overhead ledger line in proof.md.
