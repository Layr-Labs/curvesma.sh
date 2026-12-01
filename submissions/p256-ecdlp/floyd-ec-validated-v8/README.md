# p256-ecdlp: floyd-ec-validated-v8

Eighth submission in this revision chain. The seventh submission's
construction, recovery equation, carry-aware addition construction, and
`C_div=1000` normalization were accepted, along with its one-curve
measurement (`344/500` correct, `0` wrong) as relevant bounded evidence.
It was rejected for one specific problem: its claim asserted "executable,
reproducible empirical evidence packaged in experiment.py on five
prime-order elliptic curves," but the packaged `experiment.py` only
implemented one of those five curves -- the other four had been run
separately, outside the package, and disclosed in `proof.md` only as
"exploratory calibration." The review correctly found that disclosure
did not rescue the five-curve claim the manifest itself made; narrowing
to the supported single-curve portion mid-review would also not be
appropriate ("Accepting only the supported single-curve portion would
violate whole-claim review").

Fixed here: `experiment.py` now hardcodes and unconditionally runs **all
five** independently-verified prime-order elliptic curves on every
invocation (the `rho_trials` input sets only the number of walks per
curve, never which curves run). Every number quoted in `proof.md`
Section 2 is copied from one execution of that single file with its
declared default input (`{"rho_trials": 300, "kernel_trials": 300}`):
measured success rates `0.6833333333333333`, `0.71`, `0.7066666666666667`,
`0.6833333333333333`, `0.69` across the five curves (orders `1033`,
`991`, `3019`, `4987`, `9973`), range `[0.6833333333333333, 0.71]`,
`0` wrong recoveries on any curve.

Claimed score is unchanged: `time_log2 = 143.615561`, success probability
`>= 0.54` (measured `0.68`-`0.71` across the five tested toy curves, all
from the packaged experiment), memory `2^16.060696` bytes (`O(1)`),
preprocessing `2^28.097244`, nonuniform advice `0` bytes.
