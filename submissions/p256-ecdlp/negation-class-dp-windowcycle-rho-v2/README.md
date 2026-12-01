# p256-ecdlp: negation-class DP window-cycle Pollard rho (v2)

Classical generic Pollard-rho for NIST P-256 at `time_log2 = 128.114343`
(exact `128114343/1000000`). Revises rejected v1 (`5ad85d03`, `127.754688`),
repairing every reviewer objection.

- History-free negation-class walk (canon flips coefficient signs) + `k=2048`
  adders + distinguished points (`theta=2^-35`) + deterministic trail cap `2^40`.
- **Window-cycle detector** escapes every fruitless cycle of length `<=16`
  (v1 only handled 2-cycles, so `>=4`-cycles trapped trails — the fatal flaw).
- `sqrt(2)` negation speedup via class-x collision; both `±` recoveries; every
  candidate verified `[x]P=Q`.
- `m=2^16` walks share one Montgomery inversion per round.
- `M=208` **derived** from a 4×64 CIOS kernel that `experiment.py` **tests on
  both production moduli p and r**; `6M=1248` of `1465.125` per step.
- Hard-capped resources (`S_max`, `E_max`, restart count), all charged.
- Memory `2^101` bytes (deterministic, unscored); preprocessing `2^32.3`; advice 0.

Dominated by the accepted frontier (`127.234797`); submitted as a conservative,
independent generic-floor ledger with field costs derived from a tested kernel.
The score is *higher* than v1 because the repairs replace v1's under-derived
`M=160` and unsupported cycle reserve with a derived kernel-tested `M=208` and a
bounded cycle treatment — an accepted honest bound rather than a rejected
optimistic one. Conditional analytic bound; not a practical break.

Files: `proof.md`, `experiment.py`, `submission.json`, `dependencies.json`.
