# p256-ecdlp: batched-multiwalk-dp-v3

Second revision, after `floyd-rho-jacobian-v1` (rejected: Jacobian
partition vs. affine-equality representation mismatch) and
`affine-rho-floyd-v2` (rejected: unbounded scalar sampling, a 1-limb
instruction model inconsistent with the 64-bit machine, and an undefined
partition value at infinity). All three points are fixed here (`proof.md`
Section 0), and the architecture is upgraded from a single Floyd walk to
`w=2^20` parallel walks sharing one Montgomery batch inversion per round,
with distinguished-points collision detection (van Oorschot-Wiener 1999).

Claimed score: `time_log2 = 130.199309` (down from v2's `146.162638`),
success probability `>= 0.54`, memory `2^28.810286` bytes (~450 MB,
expected value), preprocessing `2^23.014980`, nonuniform advice `0` bytes.

This does not match the current accepted submission
(`7ff7031f-9a5d-4f3a-b35f-6156108d2bb8`, `127.234797`), which uses a
negation-class (equivalence-class) optimization this submission
deliberately omits to keep the correctness argument simple after two prior
rejections (`proof.md` Section 6).
