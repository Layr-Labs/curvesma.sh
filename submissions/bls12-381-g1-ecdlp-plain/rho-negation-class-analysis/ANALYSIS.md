# Negation-class rho on plain BLS12-381 G1: does it beat the BSGS candidate?

Status: analysis only, no candidate, nothing submitted. Answer: **no**, not under
the protected price. This document is the success argument requested before any
score ledger was built, and it is also where the fork dies.

Notation: group order `r`, `P0` the generator, target `T = [x]P0`, `[X]` the class
`{X, -X}`, `canon(X)` the representative with `y < p - y`.

## 1. The class-successor lemma, and why the cheap version fails

A walk on classes needs a map `psi` from classes to classes. The natural
definition is

```
psi([X]) = [X + T_j]      with j = f(x(X))
```

*Lemma 1.* `psi` is well defined on classes if and only if the walk's state is a
canonical representative.

*If.* State `X` is canonical. The partition uses only `x(X)`, and `x(-X) = x(X)`,
so both representatives select the same adder. Both walkers are at the same
point `X`, so `X + T_j` is the same point, and canonicalising it gives the same
state. Two walkers in the same class therefore stay in step forever.

*Only if.* Suppose the state is not canonical: a walker holds `X`, another holds
`-X`. Both select `T_j`, and the successors are `X + T_j` and `-X + T_j`. Their
x-coordinates satisfy `x(-X + T_j) = x(X - T_j)`, which equals `x(X + T_j)` only
when `x(T_j) = 0` or `X` has order 2; generically they differ, so the successor
classes differ and the trails diverge at the very next step. This is exactly the
P-256 defect: an opposite-sign encounter away from a distinguished point does not
merge the trails, and if only distinguished points are stored the encounter is
never observed.

So the negation-class speed-up requires a canonical affine state, which requires
the affine `y`, which requires one field inversion per step (see Section 4). The
temptation is to keep a Jacobian state and a partition on the Jacobian `X`, which
is cheap but is not a map on classes: `psi` then depends on the stored triple, and
a cycle is a cycle on `(point, representation)`, roughly `2^636` states, not on
the group. Any claim of a `sqrt(r)` collision time in that model is the
"Jacobian walk behaves like a random map on the group" heuristic, which Lemma 1
says is false at the level of the state space.

## 2. Coefficient invariance

Maintain `(a, b)` with `X = [a]P0 + [b]T` and `X` canonical. One step:

```
j = f(x(X))
Y = X + T_j                       # T_j = [a_j]P0 + [b_j]T, precomputed
(a, b) <- (a + a_j, b + b_j)
if y(Y) > p - y(Y):  (a, b) <- (-a, -b); Y <- -Y     # canonicalise
```

*Lemma 2.* `X = [a]P0 + [b]T` holds after every step, by induction: the addition
step preserves it, and negating both the point and both coefficients preserves it.
No inversion is needed for the algebra, only for the canonical compare.

## 3. Detectable collision

With a canonical state, a collision is a state collision, so it is always
detectable by comparing the stored point: no distinguished-point filter is needed
and no encounter can "pass undetected".

*Lemma 3.* If `X_u = X_v` with `(a_u, b_u) != (a_v, b_v)` then
`x = (a_u - a_v) / (b_v - b_u) mod r`. Proof: `(a_u - a_v)P0 = (b_v - b_u)T =
(b_v - b_u)[x]P0`, and `b_u != b_v` makes the denominator invertible; if
`b_u = b_v` then `(a_u - a_v)P0 = O` forces `a_u = a_v`, a contradiction.

Detection is Brent's cycle finding on the state sequence, `O(1)` memory, no table,
no distinguished-point rate, no table-full probability. That also removes the
2^40-record sizing question: a distinguished-point table would hold `T / 2^theta`
records, about `2^107` at `T = 2^127` and `theta = 20`, which is why the
`O(1)`-memory variant is the only sensible one here.

*Probability.* For a random map on `N` states, `Pr[no repeat after T steps] ~
exp(-T^2 / 2N)`, and by Lemma 3 every repeat gives the scalar (failure only if
the coefficient pairs coincide, about `2^-255`). Requiring success `>= 0.39`
gives `T = sqrt(2 N ln(1/0.61)) = 0.9943 sqrt(N)`.

## 4. Cost per step under the protected price

| model | state | per-step instructions | N | T | log2 total |
| --- | --- | ---: | ---: | ---: | ---: |
| A negation-class, canonical affine | affine `(x,y)` | 308,732 | r/2 | 2^126.920 | **134.19** |
| B plain rho, canonical affine | affine `(x,y)` | 308,714 | r | 2^127.420 | 134.69 |
| C plain rho, Jacobian (Lemma 1 violated) | `(X:Y:Z)` | 6,144 | r | 2^127.420 | 129.04 |

Per-step detail, model A: partition 4, field inversion 306,400 (p-2 exponentiation),
6M formula 2,298, canonical compare and conditional negation 18, coefficient
update 12. The inversion dominates: 99.2% of the step. Model C drops it to `16M`
but is the model Lemma 1 rules out.

## 5. Verdict

The protected reference operation is 2,298 instructions precisely because it
amortises one inversion over a batch of affine additions. A walk cannot batch: its
next step depends on the previous one. So a rigorous walk pays one inversion per
step and lands at `2^134.19`, which is 5.5 bits **worse** than the current BSGS
candidate and 5.2 bits worse than the same candidate after the three pending
fixes. The cheap Jacobian variant is `2^129.04`, still 0.36 bits worse, and its
collision argument does not survive Lemma 1.

Recommendation: do not spend a submission on rho. The scalar-coverage BSGS keeps
the exact counting argument and the better bound; the three open objections in the
v6 packet are bounded, local, and cheaper to close than this fork.
