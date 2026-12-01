# p256-ecdlp: floyd-tight-ledger-v4

Fourth submission in this revision chain, after three rejections
(`floyd-rho-jacobian-v1`, `affine-rho-floyd-v2`, `batched-multiwalk-dp-v3`;
see `proof.md` Section 0 for the full point-by-point response to all three).
This drops the batched multi-walk/distinguished-points architecture that
v3 introduced and had rejected (undercounted Montgomery back-substitution,
undercounted multi-walk preprocessing, a success argument that misjudged
the detection-delay/budget comparison, incomplete batch memory), returning
to v2's single-walk Floyd design -- which neither the v2 nor v3 rejection
challenged -- while keeping v3's two genuinely-fixed improvements: bounded
(retry-free) scalar sampling, and a corrected 64-bit, 4-limb instruction
ledger with explicit AArch64 mnemonics (fixing v2's `s=1` inconsistency).

Claimed score: `time_log2 = 138.531024`, success probability `>= 0.54`,
memory `2^16.060696` bytes (`O(1)`), preprocessing `2^23.014980`,
nonuniform advice `0` bytes.

This is a less competitive score than v3's claimed (and rejected, incorrect)
`130.199309`, and does not match the current accepted submission
(`7ff7031f-9a5d-4f3a-b35f-6156108d2bb8`, `127.234797`, which uses a
negation-class optimization this submission does not attempt), but is
intended to be the simplest construction in this chain whose correctness
argument can be checked directly, after three rejections on increasingly
specific accounting points.
