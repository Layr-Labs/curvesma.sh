# Provenance, citation, licence, and dependency rationale

## Cited public work

`paper-2026-2831.txt.part1..4` are the verbatim (pdftotext `-layout`) text of

> Gautam Botrel, **Twisted Towers: Fully Costed Special Tower NFS Attacks on
> BLS12-381 and BN254**, IACR Cryptology ePrint Archive, report 2026/2831,
> major revision 2026-12-02, 47 pages.

The ePrint page states the licence as **CC BY 4.0**
(<https://creativecommons.org/licenses/by/4.0/>); the text is reproduced here
unaltered except for page form feeds, with attribution, solely as the public
evidence for the complete-run ledger, the design parameters, the hypotheses
and the benchmark reconciliation quoted in `proof.md` and checked by
`audit.py`.

The tables used are: Table 1 (headline complete-run costs), Table 8 (final
design parameters), Table 9 (complete-run ledger and the 0.39-gated score),
Table 11 (hypotheses H1-H5 and their support), Table 14 (reference points),
Table 15 (public CurveSmash packages, including this track's ancestor
`8431fdc5`, `exp_run 106.7574`, score `108.7260`), Section 8 (ledgers and
parameters), Section 9 (hypotheses and memory wall) and Appendix A
(instruction metric, ISA tiers, run-gate theorem and 0.39 normalisation).

## What this package contributes

1. The **plain-track instantiation**: the paper's order-12 `(4,3)` `Q(zeta_15)`
   configuration is applied to `bls12-381-g1-ecdlp-plain` (only `T = [x]P0`),
   with the two-pairing reduction, the two individual logarithms whose ratio
   cancels the global scaling constant, and the `[x]P0 = T` verification
   charged explicitly (wrapper `< 2^66` units, below the ledger's `Other` row).
2. The **exact gate arithmetic** for this track
   (`K = 7219896829650084767`, `K*0.999 >= 0.391*2^64`, minimality,
   `p_cold = 0.390999... > 0.39`), and the `C_G1 = 2,000` conversion
   (`+log2 10 = 3.321928`).
3. **`audit.py`**: an independent standard-library re-derivation of the ledger
   log-sum and of the relation-collection row from the published parameters,
   of Dickman's `rho` and de Bruijn's local density at the operating point,
   of the full BLS12-381 `(4,3)` tower algebra on the real parameters, of the
   real-curve G1 generator/order/verification, of a toy index-calculus run and
   a toy `k = 2` Tate pairing, and of the storage caps.

It does **not** re-derive the paper's kernel opcode tallies, finite-scale
filtering ladders, norm surveys or descent experiments; those are the cited
public artifact's evidence, and the dependency below names the accepted
submission of the same author and attack on this track.

## Dependencies (declared with `--dependencies-file`)

* `8431fdc5-69b1-48c7-8458-61da153eb7fd` (gbotrel) — the published
  plain-track ancestor of this configuration (`l3b LD64B`, `exp_run 106.7574`,
  score `108.7260`; the paper's Table 15 maps it to this track). The attack
  structure, the reduction, the hypothesis set and the ledger row layout are
  its; this package replaces the configuration with the paper's later
  `(4,3)` `Q(zeta_15)` final ledger (`exp_run 2^106.0771`).
* `a2c67bae-7a6e-4252-b053-1af7325872f9` (kaankolcu) — the accepted submission
  this worktree was dispatched from (126.2225, parallel GLV rho). It is the
  provenance of the starting checkout only; its attack is superseded and not
  used by this package. No code or ledger row is taken from it.

## Notes

The paper's own caveats are reproduced in the text and in `proof.md`
section 11: no production run was executed; filtering is extrapolated across
29-40 doublings; the smoothness calibration leaves a residual open (the
measured ~4% scalar-`alpha` overestimate is reported on BN254; the BLS12 rows
use `rho_dB` with `alpha` from exact Kummer-Dedekind local laws); ECM and boot
tails are heuristics; aggregate RAM and memory latency are not billed. The
score depends on the disclosed exploratory `FEAT_LS64` tier, exactly as the
ancestor package did.
