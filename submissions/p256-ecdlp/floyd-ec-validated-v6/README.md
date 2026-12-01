# p256-ecdlp: floyd-ec-validated-v6

Sixth submission in this revision chain. The prior submission's ledger
(carry-correct `A`, `M`, `I`, `WIDEREDUCE`) was accepted as correct and is
unchanged here. Its success-probability claim was rejected for relying
only on citing the generic random-mapping heuristic, without reproduced
quantitative support connecting it to this specific walk (whose step
function, restricted to one of the k=20 partitions, is injective, so it
is not literally a uniform random function), and for asserting
200,000+ limb-level arithmetic simulations only in prose, with no
executable evidence packaged.

Both are now fixed with real, executable, packaged evidence instead of
prose or citation alone, as two independent parts of the single
`experiment.py` (this track's review budget permits only one declared
initial experiment run):

- `ec_rho_success_rate` runs the exact construction on a fixed, small,
  verified prime-order elliptic curve (not `Z_n`, whose simple additive
  structure creates correlations a real curve's group law does not have),
  at the same budget formula, and measures the success rate directly:
  `0.675`-`0.688` across trials on the shipped curve, consistently
  `0.657`-`0.708` across toy curve orders from `1033` to `10009`
  (exploratory calibration, not re-run here), comfortably above both the
  ideal `0.544` prediction and the required `0.39`.
- `kernel_arithmetic_simulation` runs the exact limb-level
  `A`/`M`/`I`/`WIDEREDUCE` instruction sequences in real 64-bit-masked
  arithmetic and checks them against direct computation, including the
  specific counterexample a prior review used, for both modulus `p` and
  modulus `r`.

Claimed score is unchanged from the prior submission: `time_log2 =
143.615561`, success probability `>= 0.54`, memory `2^16.060696` bytes
(`O(1)`), preprocessing `2^28.097244`, nonuniform advice `0` bytes.
