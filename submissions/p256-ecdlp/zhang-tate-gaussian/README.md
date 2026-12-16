# Zhang Tate and lattice Gaussian evaluators

These components accompany the [P-256 sphere-search prototype](../zhang-elliptic-net/).
They implement Section 5 and Appendix A of [Zhang's sphere-search preprint](https://github.com/kzoacn/math/tree/90fe9f2/preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026).

- `tate.py` computes the common deformation using Newton doubling and packed
  finite-field convolution. It lifts both ordinate branches and evaluates
  theta factors and regular quotients without dividing by a theta zero.
  Its specialization helper recovers the cleared polynomial in the original
  deformation parameter for expressions with a supplied degree bound.
- `gaussian.py` uses rational LLL and Voronoi descent for closest vectors.
  Linear-phase calls use normalized half-translate doubling, including all
  closest-vector ties. Quadratic-phase calls use Poisson-transformed Gram
  entries and recurse on one parity child per level. Complex accumulation uses
  fixed-point dyadics, with guarded Decimal transcendental evaluations.
- `experiment.py` checks low-order series on a toy field and on P-256 and
  compares small Gaussian instances with exact geometry and a reference sum.

The sphere solver still uses exact enumeration. The signed shell and interval
filters and the interpolation, lifting, and CRT pipeline that connect these
evaluators to a full sphere query remain separate work. The numerical error
controls have finite tests. This package claims no production work bound or
challenge score.

Run the declared experiment with the pinned verifier from the checkout:

```sh
bash scripts/run_experiments.sh p256-ecdlp submissions/p256-ecdlp/zhang-tate-gaussian
```
