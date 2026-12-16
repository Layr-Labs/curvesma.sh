# Production key low-bit distribution: measured evidence (Cheon package, v46-cheon)

Script: `key_distribution.py` (our own code, Python stdlib only,
deterministic seed 2026121511, ~75 s runtime). Raw output:
`key_distribution_results.json`. This supports the sharded-table
index/fingerprint distribution for the Cheon powers-of-tau
package: shard balance, expected probing, the probe-cap tail and
the expected collision routing path length assume the low bits of
the canonical key are close to uniform over classes.

## What was sampled

The exact production marginal. Baby leaves are [e]P0 with e
uniform in H=(F_r^*)^d, d=2^20; giant leaves are [sigma]A_d with
sigma uniform in H and s^d in H, so sigma*s^d is uniform in H
and the giant marginal is the same. Sampled n=65,536 values
e=a^k, k uniform mod m=(r-1)/d, a=7^d, points [e]P0 by fixed-base
comb scalar multiplication, key material the exact production
canonical key

    key = min{xR, beta xR, beta^2 xR}   (R=2^384, canonical reps),

including the GLV minimum, which the generic package's
key-distribution evidence did not test (it sampled the
negation-invariant Montgomery x-coordinate for uniform scalars).
The x key is sampled alongside here for comparison. Production
leaves are marginally uniform over H; within-block joint
correlations are a stated limit below.

## Results (GLV-min key, H-restricted marginal)

Chi-square of low k bits vs uniform (z=(chi2-df)/sqrt(2df);
p = Wilson–Hilferty approximation). Low-16 expected count per bin
is 1, so that row is indicative only; low-8/low-12 are the
well-powered rows.

| Key | n | low8 z (p) | low12 z (p) | low16 z (p) | 2^16-shard max load (mean) | worst low-64 bit bias z |
|---|---:|---|---|---|---|---|
| GLV-min, e uniform in H | 65536 | -0.07 (0.52) | -0.26 (0.60) | +0.43 (0.33) | 7 (1.0) | -2.61 (bit 29) |
| x only, same samples | 65536 | -0.82 (0.79) | -0.10 (0.54) | +2.05 (0.020) | 8 (1.0) | +2.80 (bit 45) |

Shard field of the production 121-bit table index (bits 58..120;
bit 120 selects the level-2 routing half), measured directly in
the same samples (measured for v3-cheon, carried unchanged
through v34-cheon; no new sampling in v29/v31/v32):

| Key | worst per-bit z, bits 58..120 | bit 58 z | top bit 120 ones (z) | 16-bit window z at starts 58/74/90/105 |
|---|---|---|---|---|
| GLV-min, e uniform in H | +2.43 (bit 99) | -1.23 | 32891/65536 (+0.96) | -1.71 / -0.54 / +0.62 / -0.68 |
| x only, same samples | +2.49 (bit 62) | -0.30 | 32980/65536 (+1.66) | +1.16 / +0.09 / +0.33 / -0.17 |

The expected maximum |z| over 63 fair bits is about 2.5, so the
shard-bit marginals and the top-bit marginal that the expected
routing path length rests on show no anomaly at this scale.

Reading: the production GLV-min key shows no low-bit anomaly at
feasible scale; the worst per-bit bias |z|=2.61 over 64 bits is
consistent with 64 fair bits (expected max |z| about 2.6), and
the shard-load maximum 7 at mean 1.0 is Poisson-consistent.
Truncated-key collision pairs for the GLV-min key: low 32 bits
0 pairs (expected 0.50), low 40 bits 0 (expected 0.002);
consistent with birthday behaviour of the truncated key at this
scale, bounding gross anomalies only.

## Scaled linear probing with real keys

2^17-slot table, index = low 17 key bits, insert first 32,768
keys (load 0.25) and 65,536 keys (load 0.5). Theory mean
insertion probes averaged over filling to load alpha is
(0.5*alpha + 0.5/(1-alpha) - 0.5)/alpha: 1.1667 at alpha=0.25,
1.5000 at alpha=0.5.

| Key | load 0.25 mean (max) | load 0.5 mean (max) |
|---|---|---|
| GLV-min, e uniform in H | 1.1667 (11) | 1.4955 (25) |
| x only, same samples | 1.1697 (10) | 1.5111 (34) |
| Theory | 1.1667 | 1.5000 |

This is the direct evidence for the expected-probing charge
(21.4/leaf: 1.043 expected probes at production loads at the
generous 16/probe price plus 4 insert = 20.68) and for the
probe-cap tail's random-hashing premise at scaled size.

## Limits

1. Scale: samples test the low 16 bits jointly, 16-bit windows
   across the shard field, per-bit marginals to bit 120, and
   truncated collisions to 40 bits; they cannot test the joint
   distribution of the full 121-bit index or correlations between
   index and fingerprint bits beyond 40-bit truncation, and
   extrapolation from 2^16 measured shards to 2^63 production
   shards remains heuristic - marginals and window joints are
   measured, the full 63-bit shard joint is not. A 1-2%
   shard-load imbalance, or finer-scale imbalance, is not
   excluded by samples of this size and would move expected
   probing only at second order.
2. Production leaves within a block share a midpoint (exponents
   k_block+delta_j); sampled keys are marginal-uniform but not
   block-correlated, so within-block key correlations affecting
   probing/load are not tested (collision clustering is modelled
   separately in proof.md).
3. Consequence asymmetry: key-distribution failure would not
   affect collision correctness or the success model (key
   equality is exact); it would affect shard balance, expected
   probing, the probe-cap abort tail and expected routing path
   length, bounded by the probe cap, worst-case routing charges
   and claim margins. The residual heuristic risk is to the
   expected-work figure at second order, not to success
   probability.

Home-dispatch/W(n) note (v46: d-dependent stage-2 BSGS B(d)=ceil(sqrt(d)), T(d)=ceil(d/B(d)), stride B(d), every k2 covered, <=2 duplicate matches same s' (delta=BT-d), wrong never, verify/continue/stop, baby compressed sort/lookup charged, S2(d)=(6*(B+T)+6)*2^20+2*2^21.5 in W(n) (<2^34 at d=2^20, <2^40 at d=2^31); exact d(n) eligibility, 3∤d, d=n only if n|r-1 in [2^20,2^31] and 3∤n, n=3*2^19->d=1546904, experiment-enumerated; experiment protocol single JSON object, seed int(JSON['seed']) from stdin (argv[1] JSON only on stdin empty/malformed/missing/non-integer, else default 20261215), no verify subprocess/deadline-capped compilers; embedded kernel evidence live isolated: transliteration every run, exact C iff cc/gcc/clang works in budget (else trans fallback, mode conditional). Retains v42 micro-step model + exhaustive residue split, routing.md; v40 ready-before-seq): 64B-granule-isolated MPSC ready ring, event-register WFE + readable-path CLREX, idle+hole <=19/push (allowance 20), seqlock granules, activity enumeration/init, RETAINED/kind exhaustive incl. (0,1),
separate TERM slot + sweep, register 39/dispatch 63<=68, publish 311/320
(routing.md) and W(n) (proof.md) do not change key
distribution; per-leaf 5874, recomputed 117.160915, claim
117.22. Evidence: proof/routing/ledger/kernel-analysis/experiment, fp_mont.c/fr_mont.c in archive+evidence.
