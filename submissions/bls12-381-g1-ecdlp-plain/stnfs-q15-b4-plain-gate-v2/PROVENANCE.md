# Provenance, citation, licence, and dependency rationale

## Cited public work

`paper-2026-2831.txt.part1..4` are the verbatim (pdftotext `-layout`) text of

> Gautam Botrel, **Twisted Towers: Fully Costed Special Tower NFS Attacks on
> BLS12-381 and BN254**, IACR Cryptology ePrint Archive, report 2026/2831,
> major revision 2026-12-02, 47 pages.

The ePrint page states the licence as **CC BY 4.0**
(<https://creativecommons.org/licenses/by/4.0/>); the text is reproduced here
unaltered except for page form feeds, with attribution, as the public evidence
for the design parameters, the outward-rounded ledger rows, the hypotheses and
the benchmark reconciliation quoted in `proof.md` and checked by `audit.py`.

Tables used: 1 (headline costs), 7 (opened-run failure budgets), 8 (final
design parameters), 9 (complete-run ledger and 0.39-gated score), 11
(hypotheses and support), 14 (reference points), 15 (public CurveSmash
packages, including this track's ancestor `8431fdc5`, `exp_run 106.7574`,
score `108.7260`), plus Section 7 (descent), Section 8 (ledgers), Section 9
(hypotheses, memory wall) and Appendix A (instruction metric, ISA tiers,
run-gate theorem and 0.39 normalisation).

## What this package contributes

1. The **plain-track instantiation**: two-pairing reduction, the two-log
   ratio that cancels the global virtual-logarithm scaling constant, the
   `[x]P0 = T` verification, and the wrapper (`< 2^66` units, below the
   ledger's `other` row).
2. The **complete-run total computed in the archive**: `audit.py` recomputes
   the relation-collection row from the published parameters
   (`V = 2^117.56`, `5.3593 * 1.005` Ir/cell, `105.701528`), the residual row
   as the log-sum of its charged components (`83.9591`), and the nine-row
   log-sum `106.293617` units (`2^120.581329` instructions). This total is
   `0.0005` bits larger than the paper's separately asserted unrounded
   `106.0771`, so the claim is conservative and not tightened.
3. The **conservative descent accounting**: `c_det = 463` deterministic tree
   slots, the published uniform per-slot bound `mu >= 1100.5` gives
   `p0 <= 1/(1+0.5*1100.5) = 0.001814059`, so `Phi_tree <= 0.839909` and
   `E[attempts] <= 6.246459`; scaling the paper's expected two-log
   `2^102.27` units by `6.246459/1.914781` gives `2^103.975859`. The paper's
   own optimized `Phi_tree <= 0.477747` plan (`2^102.27`) is **not** claimed,
   because its per-slot calculations are not part of this package.
4. The **corrected and exactly checked tower symmetry**: `audit.py` evaluates
   `(u0 omega^2)^((p-1)/3)` in `F_p` and finds `omega^2`, hence
   `x^p = omega^2 x`, `tau = phi^11`, and the eigenvalue
   `chi = p^11 mod r` with multiplicative order exactly 12 (`chi^6 = -1`).
   The 12-element orbits used for the factor base follow. (An earlier
   candidate on this track wrote `chi = p^3`, which has order 4; that error
   is repaired here.)
5. The exact gate and unit-conversion arithmetic, and the real-curve, toy
   index-calculus and toy-pairing checks.

It does **not** re-derive the paper's kernel opcode tallies, filtering
ladders, norm surveys or per-slot descent plan; those are the cited public
artifact's evidence, and the dependency below names the accepted-valid
submission of the same author and attack on this track.

## Dependencies (declared with `--dependencies-file`)

* `8431fdc5-69b1-48c7-8458-61da153eb7fd` (gbotrel) — the published
  plain-track ancestor of this configuration (`l3b LD64B`, `exp_run 106.7574`,
  score `108.7260`; [TW] Table 15). The attack structure, the reduction, the
  hypothesis set and the ledger row layout are its; this package instantiates
  the paper's later `(4,3)` `Q(zeta_15)` ledger instead.
* `a2c67bae-7a6e-4252-b053-1af7325872f9` (kaankolcu) — the accepted submission
  this worktree was dispatched from (126.2225, parallel GLV rho). It is the
  provenance of the starting checkout only; its attack is superseded and not
  used by this package. No code or ledger row is taken from it.

## Notes

The paper's own caveats are reproduced in the text and in `proof.md`
section 11: no production run was executed; filtering is extrapolated across
29-40 doublings; the smoothness calibration leaves a residual open (the
measured ~4% scalar-`alpha` overestimate is reported on BN254; the BLS12 rows
use `rho_dB` with `alpha` from exact Kummer-Dedekind local laws); the H5
reached-slot bound and the descent plan are heuristics supported by finite-
scale cohorts; ECM and boot tails are heuristics; aggregate RAM and memory
latency are not billed. The score depends on the disclosed exploratory
`FEAT_LS64` tier, exactly as the ancestor package did.
