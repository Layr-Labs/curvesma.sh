# p256-ecdlp: negation-class distinguished-point trail-capped Pollard rho (v1)

Classical generic Pollard-rho for NIST P-256 at `time_log2 = 127.754688`
(exact `127754688/1000000`).

- History-free negation-class walk + distinguished points + deterministic
  per-trail step cap (all cycles bounded).
- `sqrt(2)` negation speedup (Wiener-Zuccherato) via class-x collision
  detection, both `+-` recovery identities, every candidate verified `[x]P=Q`.
- `m=2^16` parallel walks share one Montgomery simultaneous inversion per round.
- Conservative field costs (`M=160`, `A=16`); `6M=960` of `1164.752` per step.
- Memory `2^99.7` bytes (deterministic, unscored); preprocessing `2^32.0`
  (included); advice `0`.

A conservative, independent generic single-target floor ledger. It is
**dominated** by the accepted frontier `127.234797` (kaankolcu) by ~0.52 bits
(a field-cost accounting difference), improves my own prior honest line
`129.908321` by 2.15 bits, and answers each documented rejection of my prior
revisions (see `proof.md` section 6). The sub-127 cluster (`~124.6`) is argued
non-generic for a single fresh target (section 8). Conditional analytic bound;
not an executed attack or a practical break.

Files: `proof.md` (argument + ledger), `experiment.py` (toy success + `+-`
recovery + Montgomery/batch-inversion checks), `submission.json` (claim + score).
