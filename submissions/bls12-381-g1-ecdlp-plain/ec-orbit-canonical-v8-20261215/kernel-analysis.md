# Kernel analysis: bls12-381-g1-ecdlp-plain (v8)

Priced kernel: CIOS Montgomery multiplication (R = 2^384) with final conditional subtraction, priced at M = S = 768, above the executed instruction count of the exact supplied implementation: the supplied AArch64 assembly (fp_mont.s) has 45 instructions before a 103-instruction loop body executed exactly 6 times (once per limb, loop branch included in the 103), followed by 72 instructions including the operand-less ret, for 45 + 6 x 103 + 72 = 735 executed instructions, 736 including the call; the static line count (221) is not the executed count and is not used, the code is not branchless because of that loop, and no other library's measurement (in particular not the 383-instruction blst reference count behind C = 2000) is claimed as the cost of this implementation; squaring is priced at the same 768 with no squaring discount.

- Supplied exact C source: `fp_mont.c`; supplied AArch64
  assembly: `fp_mont.s` (count method: executed instruction
  count of the supplied implementation -- non-directive, non-label
  instruction lines in the function body, operand-less `ret`
  included, with any loop body counted once per iteration at its
  exact trip count, plus the call instruction; the static line
  count is used only where the code is branchless and fully
  unrolled so static equals dynamic. The priced count M = S =
  768 is at or above that executed count on this track; no
  other library's measurement is claimed as this implementation's
  cost).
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
  (M = S = 768); no squaring discount is claimed.
- No hand-assembly budget is claimed. Earlier hand budgets rested
  on a limb-product carry sequence that was algebraically wrong
  (incoming carry never added to the low limb); they are not used.
- Canonicalisation in v8 uses one constant multiplication plus canonical add/negate and compare/select sequences, itemised M + 128 and priced 960 in proof.md (above the itemisation, with margin); no chunk tables are used, so no auxiliary table construction/replication cost arises.
