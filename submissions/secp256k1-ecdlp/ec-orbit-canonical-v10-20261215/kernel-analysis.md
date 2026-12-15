# Kernel analysis: secp256k1-ecdlp (v10)

Priced kernel: normal-form schoolbook product plus special reduction 2^256 = 2^32 + 977, overflow bit kept, final conditional subtraction, priced at its compiled AArch64 count M = S = 145 (144 instructions in-function including prologue/loads/stores, final conditional subtraction and operand-less ret, plus the call instruction; branchless, static count equals dynamic count).

- Supplied exact C source: `secp_mul_models.c`; supplied AArch64
  assembly: `secp_mul_models.s` (count method: executed instruction
  count of the supplied implementation -- non-directive, non-label
  instruction lines in the function body, operand-less `ret`
  included, with any loop body counted once per iteration at its
  exact trip count, plus the call instruction; the static line
  count is used only where the code is branchless and fully
  unrolled so static equals dynamic. The priced count M = S =
  145 is at or above that executed count on this track; no
  other library's measurement is claimed as this implementation's
  cost).
- Precondition: canonical inputs in `[0, p)`. Postcondition: exact
  residue in `[0, p)`, final conditional subtraction inside the
  priced count. No lazy representative leaves the kernel, so every
  leaf-pipeline value and the canonical orbit representative are
  over canonical residues.
- Exact-C verification evidence is captured in
  `kernel-verification.txt`: `verify_kernel.py` was run on the
  exact supplied C code (SHA256(secp_mul_models.c) =
  `569c383cd4b4d7bcea2e8b7eb699cd47007b1b1d5c50e14caf81e94beffeb4d2`; SHA256(secp_mul_models.s) =
  `ee4cc31ae8ecda491adb00e1bc19d12ad1f0969c63d9b75f8a9c9f44dba34eac`), compiling and running it on edge cases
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
  (M = S = 145); no squaring discount is claimed.
- No hand-assembly budget is claimed. Earlier hand budgets rested
  on a limb-product carry sequence that was algebraically wrong
  (incoming carry never added to the low limb); they are not used.
- Canonicalisation in v10 uses one constant multiplication plus canonical add/negate and compare/select sequences, itemised M + 128 and priced 320 in proof.md (above the itemisation, with margin); no chunk tables are used, so no auxiliary table construction/replication cost arises.
