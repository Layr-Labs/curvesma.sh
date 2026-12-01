# p256-ecdlp: batched-parallel-rho-dp-v13

Clean, plain (non-negation-class) van Oorschot-Wiener parallel
Pollard's-rho: `m=2^16` walks sharing one Montgomery batch inversion per
round, distinguished-point (restart) detection, Montgomery CIOS arithmetic.
`time_log2 = 129.747775` (score `5189911/40000`).

Chosen over the (marginally lower, 129.303) negation-class variant
`c75a658c`, which was rejected for intrinsic fruitless-cycle and
distinguished-point-merging flaws. A plain walk `X->X+R_{h(X)}` is a pure
deterministic function of the current point -- no sign canonicalization, no
escape rule -- so it has no fruitless cycles beyond the ordinary rho
structure and is history-free, and trails that meet at a point provably
merge. That structurally avoids both of that rejection's correctness
objections.

This version also hardens the distinguished-point accounting (the third
objection, which applied to the plain variant too): the restart scalar
multiplications (`~2^76.3`) and endpoint lookup/storage (`~2^55.3`) are
charged explicitly in the ledger, and the peak-storage memory is a fixed
`2x`-expected capacity (`2^49.33` entries, `~2^56.6` bytes) justified by a
Chernoff bound, not an expectation. All these additions are `>60` bits
below the main term, so the score is unchanged at `129.747775`.

Does not reach the frontier `~124.656`: its per-X LDEC label tables on a
mined-pair comb amortize over a reused base-point set and do not transfer
to a walk whose base point changes each step (proof.md Section 6).
