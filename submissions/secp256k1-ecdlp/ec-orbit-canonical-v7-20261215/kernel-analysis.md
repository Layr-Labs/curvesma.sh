# Kernel analysis: secp256k1-ecdlp (v7)

Priced kernel: normal-form schoolbook product plus special reduction 2^256 = 2^32 + 977, overflow bit kept, final conditional subtraction, priced at its compiled AArch64 count M = S = 145 (144 instructions in-function including prologue/loads/stores, final conditional subtraction and operand-less ret, plus the call instruction; branchless, static count equals dynamic count).

- Supplied exact C source: `secp_mul_models.c`; supplied AArch64
  assembly: `secp_mul_models.s` (count method: non-directive,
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
  (M = S = 145); no squaring discount is claimed.
- No hand-assembly budget is claimed. Earlier hand budgets rested
  on a limb-product carry sequence that was algebraically wrong
  (incoming carry never added to the low limb); they are not used.
- Canonicalisation in v7 uses one constant multiplication plus canonical add/negate and compare/select sequences, itemised M + 128 and priced 320 in proof.md (above the itemisation, with margin); no chunk tables are used, so no auxiliary table construction/replication cost arises.
