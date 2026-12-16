# Zhang elliptic-net sphere search for P-256

This prototype uses the protected NIST P-256 parameters and the known prime order
from the Curve Smash profile. The algorithm receives only the public point
`Q`. If the search completes within its budget, the solver checks `[x]P = Q`
and returns the canonical 32-byte scalar.

The implementation follows Sections 3 and 4 of Kaiyi Zhang's
[Elliptic Curve Discrete Logarithms in L[1/2] Time](https://github.com/kzoacn/math/tree/90fe9f2/preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026).
This is the sphere-search version of Zhang's algorithm.

- The rank-two net `W(i,j)` uses the confluent determinant at small indices and
  the Ward parity recurrence at larger indices. The implementation supports
  negative indices and uses exact field arithmetic throughout.
- The regularized weight for `v=(i,-1)` uses the telescoped chain `(0,r)`.
  Since `r` annihilates both inputs, a nonzero `W(v)` gives zero weight. At a
  zero of `W(v)`, the regular factor uses the leading coefficient of
  the division polynomial and the unit `-W(v+e₁)W(v-e₁)`.
- The balanced-radix isolation argument guarantees one contributing vector on
  the shortest sphere at a center near the solution. Other spheres can cancel.
  Recovery refines a nonzero sum by fixing one digit at a time, then reduces
  the result modulo `r`.

The evaluator enumerates the integer vectors on each sphere. The fast Tate and
lattice-Gaussian evaluation in the paper is unimplemented, so this package has
no production work bound in Curve Smash units and claims no score. Known-answer
fixtures establish finite correctness only. The default budget is an
interactive limit counted in search and net evaluation steps. A budget
exhaustion exits with status 3. Set `--max-work 0` for unbounded enumeration.

The command-line interface reads a single Curve Smash JSON challenge on stdin
and writes the answer object to stdout. The declared experiment uses a
nontrivial OpenSSL-generated P-256 vector with scalar 65537, which exercises the
sphere search on the production parameters. It also checks the trivial
targets and malformed inputs, verifies weight support and digit recovery on a
small prime-order curve, and compares a multidimensional sphere sum with an
independent box enumeration.

From the checkout, use the pinned shared verifier:

```sh
bash scripts/run_experiments.sh p256-ecdlp submissions/p256-ecdlp/zhang-elliptic-net --preflight-only
bash scripts/run_experiments.sh p256-ecdlp submissions/p256-ecdlp/zhang-elliptic-net
```
