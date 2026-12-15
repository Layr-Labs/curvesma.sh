# Kernel analysis: p256-ecdlp (v10)

Priced kernel: corrected sparse-CIOS Montgomery multiplication (p' = 1, fifth limb kept exactly, branchless final conditional subtraction), priced at M = S = 160 including the caller's call instruction: the supplied assembly has 157 executed instructions in-function including prologue, loads, stores and the operand-less ret, plus 1 call instruction = 158 executed, priced 160 with margin; the code is branchless and fully unrolled, so static count equals dynamic count; kernel call-interface argument formation is charged separately in the overhead line and is not the call instruction.

- Supplied exact C source: `mont_sparse_fixed.c`; supplied AArch64
  assembly: `mont_sparse_fixed.s` (count method: executed instruction
  count of the supplied implementation -- non-directive, non-label
  instruction lines in the function body, operand-less `ret`
  included, with any loop body counted once per iteration at its
  exact trip count, plus the call instruction; the static line
  count is used only where the code is branchless and fully
  unrolled so static equals dynamic. The priced count M = S =
  160 is at or above that executed count on this track; no
  other library's measurement is claimed as this implementation's
  cost).
- Precondition: canonical inputs in `[0, p)`. Postcondition: exact
  residue in `[0, p)`, final conditional subtraction inside the
  priced count. No lazy representative leaves the kernel, so every
  leaf-pipeline value and the canonical orbit representative are
  over canonical residues.
- Exact-C verification evidence is captured in
  `kernel-verification.txt`: `verify_kernel.py` was run on the
  exact supplied C code (SHA256(mont_sparse_fixed.c) =
  `43c6bd1b1e7f5d5d4f34ff07c23e9b0fbe232050641df9a2f33f241cdbace52e`; SHA256(mont_sparse_fixed.s) =
  `f516063688282c8dbe9571c6c2c92197b473326a5beb1da6293cd194f00dfd98`), compiling and running it on edge cases
  (0, 1, p-2, p-1 pairs, including a = p-1, b = p-2) plus random
  and near-p canonical inputs, asserting exact equality and output
  `< p`, with captured output "exact C kernel ok: 22036 cases,
  exact equality, output < p" and exit status 0. `experiment.py`
  locates the C source from its own directory with robust
  fallbacks and, when present, recomputes its SHA256 and
  asserts it matches the captured record (reporting absence
  rather than crashing if extracted alone), and checks a limb-for-limb transliteration of
  the kernel algorithm against Python big integers, including the
  pre-subtraction bound `< 2p`. Host compilation validates C
  semantics/canonical output; the AArch64 count rests on the
  supplied assembly and count method above.
- Squaring is priced at the same count as multiplication
  (M = S = 160); no squaring discount is claimed.
- No hand-assembly budget is claimed. Earlier hand budgets rested
  on a limb-product carry sequence that was algebraically wrong
  (incoming carry never added to the low limb); they are not used.
- No canonicalisation multiplication is needed on this track: the canonical Montgomery x-coordinate representative itself is the orbit representative (negation leaves x unchanged); canonical add/subtract in leaf generation is charged in the overhead ledger line in proof.md.
