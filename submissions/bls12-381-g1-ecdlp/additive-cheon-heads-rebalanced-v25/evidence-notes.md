# Section 8 of `proof.md`: evidence (`evidence.py`, standard library; `measure/`, the kernel)

This file is section 8 of `proof.md`, moved verbatim into its own file so that every file of the
submission stays under the 64 KiB per-file limit the verifier enforces. Nothing is abridged, the
section is numbered as it was, and `proof.md` cites it as section 8 throughout. Read it in place.

`ledger`: updated costs from exact integers, their six-decimal ceiling with the boundary
assert, the preprocessing and memory inequalities with every per-node total (memory plus
mapped windows) below 2^63, the
success inequality with every failure term, and the production algebra identities (v_2(r-1) = 32,
6 | m, lambda = x^2 - 1 with lambda^2 + lambda + 1 = 0 mod r, lambda^m = 1, chi(2) != 0).
Arithmetic only; 0.03 s.

`planner`: the plan of section 3 (with the depth and tree-size caps) on real chi-class lists of
toy primes at the production degree parameter GMAX = 16 d^2, sweeping the span and, for the
matched cap-active controls below, the tree cap; evidence for H4 (f) and the planner bounds. The
declared run includes the d = 16 uncapped row and the d = 8 and d = 16 capped/uncapped pairs; the
d = 32..128 rows were run offline with the same code and inputs:

| d | span/2GMAX | classes | list lengths | min f | mean f | max depth (cap 2^14) | max tree size (cap 2^20) | size rejections |
| ---: | ---: | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| 16 | 4.0 | 8 | 1993-2119 | 0.9815 | 0.9845 | 71 | 1751 | 0 |
| 16 | 16.0 | 8 | 8095-8328 | 0.9839 | 0.9861 | 110 | 5491 | 0 |
| 16 | 64.0 | 8 | 32565-33065 | 0.9847 | 0.9862 | 125 | 4893 | 0 |
| 64 | 1.0 | 8 | 1962-2091 | 0.9686 | 0.9721 | 90 | 1895 | 0 |
| 64 | 4.0 | 8 | 8144-8220 | 0.9859 | 0.9883 | 128 | 5757 | 0 |
| 64 | 16.0 | 8 | 32636-33002 | 0.9861 | 0.9874 | 269 | 17147 | 0 |

The measured f rises with the span ratio X2/(2 GMAX) (production value 2^31) and with d; every
deficit source (boundary ~ GMAX/span, cycle rejections ~ 1/d, demotions ~ GMAX/span) vanishes at
the production ratios, and the claim (f = 0.98) sits below the smallest uncapped measured value
at d >= 16, span/2GMAX >= 4. These uncapped runs never approach the tree cap; the matched controls next do.

**The tree cap at production: matched capped/uncapped controls.** Production has d = 2^20 and
GMAX = 16 d^2, so a pairing window holds 2 GMAX/d = 32 d = 2^25 class members while TREEMAX =
2^20 = d: the window is exactly 32 caps wide. To exercise this ratio with the cap binding, the
planner is rerun on the *same* real chi-class list at GMAX = 16 d^2 for d = 8, 16, 32, 64, 128
with `max_tree = d` (window/cap = 32, the production ratio) and with the matching uncapped
control `max_tree = 2^20`; seed, list, greedy order, depth cap and emission are identical.
`evidence.py` mode `planner` reports (d = 8, 16 are in the declared run; d = 32..128 offline with
the same code and the same `max_tree` spec field):

| d | list length | tree cap | size rejections | largest tree | f capped | f uncapped | cap excess | B = excess*d |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 8 | 1021-1050 | 8 | 4635 | 7 | 0.8110 | 0.9794 | 0.1684 | 1.35 |
| 16 | 2031-2111 | 16 | 3660 | 15 | 0.8991 | 0.9834 | 0.0843 | 1.35 |
| 32 | 4094-4181 | 32 | 2675 | 31 | 0.9428 | 0.9858 | 0.0430 | 1.38 |
| 64 | 8184-8214 | 64 | 2229 | 63 | 0.9655 | 0.9859 | 0.0204 | 1.31 |
| 128 | 16210-16297 | 128 | 2135 | 127 | 0.9750 | 0.9879 | 0.0129 | 1.65 |

In every capped row the cap is exactly what limits the trees (the largest tree is cap - 1, sizes
being odd) and 2135-4635 candidate merges are rejected; every uncapped control has zero size
rejections. The cap excess approximately halves at each doubling, with B = excess*d in
[1.31, 1.65]. A linear continuation with the largest measured B inflated by 33% to 2.2 bounds
the production cap excess by 2.2/2^20 = 2.1e-6. The same-list uncapped fraction rises with d at
fixed span: 0.9794, 0.9834, 0.9858, 0.9859, 0.9879 at d = 8..128, so the production no-cap
baseline is at least the d = 128 value 0.9879 (production's d = 2^20 and span 2^31 are far beyond
it; the measured deficit terms there are boundary GMAX/span = 2^-32 and cycle 1/d = 2^-20, both
smaller than in the d = 128, span-4 row). Hence f_prod >= 0.9879 - 2.1e-6 > 0.9878, which exceeds
the claimed 0.98 by 7.8e-3; even if the 1/d constant B were 100 times the measured value
(B = 165), the cap excess 1.6e-4 would still leave a 7.7e-3 margin. H4 is therefore the disclosed
extrapolation that the measured 1/d decay of the cap excess continues to d = 2^20 and that the
no-cap baseline does not fall with d; the cap mechanism the earlier evidence did not exercise is
now measured where it binds, and its production contribution is bounded by 2.1e-6. The depth cap
2^14 still never bound (maximum depth 269); it is enforced deterministically, the stack bound
(2D + 1 points) is asserted on every emitted plan, and all cap rejections are counted and charged
in the planner row.

`ec`: Algorithm A end to end on a j = 0 curve y^2 = x^3 + c over F_p with prime order
r = 6 c' 2^5 + 1 and 2 not in H_t: real class lists, the planner, the paired walk with the
shared-inversion pair formula, bases in increasing order with disjoint baby/giant sets, truncated
keys binned into 32 x 64 buckets, insert/probe with false matches counted, candidates retained,
the bounded linear re-walk of both chains, the at most 4x4 cross pairs, the six z tested against
A_d, the d-th root and the root-of-unity scan. Differences from the production procedure (the
toy is not the production at small size): one process, so nothing is routed or buffered; toy
tables are built by scalar multiplication; the occupancy, pool and comparison caps are compared
with the model instead of enforced as run failures; the re-walk cap is enforced and counted.
Hosted (the declared 60-trial run, seed 2026, K = 0.5): success 0.45 against 0.3972 predicted;
every recovered scalar correct; every sampled collision event agrees with the exact coverage of
the emitted sets, recomputed independently from the plan's emission order; comparisons 9.7
against 9.3 model; occupancy chi-square scaled 0.9859; 4.59 field multiplications per element
against 6 for the reference walk. Offline rows at larger sizes and other seeds:

| toy | bases (baby+giant) | size/side | pair frac | K_eff | predicted | trials | success | comps (model) | mults/el (ref 6) | all scalars correct |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| r=2^25.7 | 2+2 | 379 | 0.8921 | 0.5018 | 0.3946 | 400 | 0.39 | 71.2 (70.1) | 4.619 | yes |
| r=2^25.9 | 2+2 | 404 | 0.8879 | 0.502 | 0.3947 | 400 | 0.355 | 79.8 (79.7) | 4.593 | yes |
| r=2^25.3 | 2+2 | 330 | 0.8975 | 0.5005 | 0.3938 | 400 | 0.3925 | 53.8 (53.2) | 4.655 | yes |
| r=2^22.8 | 1+1 | 138 | 0.8833 | 0.5062 | 0.3972 | 1000 | 0.401 | 10.0 (9.3) | 4.587 | yes |
| r=2^23.0 | 1+1 | 146 | 0.8926 | 0.5036 | 0.3957 | 1000 | 0.393 | 10.8 (10.4) | 4.572 | yes |

`proto`: the section-4 transport at toy scale (8 generating nodes of 4 lanes, 8 relays, 16 owners,
3 waves per phase plus two drain waves, fan-in-4 barrier tree), sequentially: records with random
192-bit keys are stored into per-link buffers with caps, relays forward the previous wave's
buffers, owners insert and look up the wave before that, a global barrier separates waves, and
candidates and replies travel the reverse and forward links. Asserted: every record arrives at the owner of its key
exactly once; every buffer is read exactly in the wave after it was written and never reused
before; every candidate is resolved once; the simulated instruction total (the section-5 listing
applied to counted events: records per hop, inserts, lookups, comparisons, link count words,
barrier events) equals the closed form the ledger evaluates at production size (`barrier_instr`,
`LINK_WAVE`, `REC_*` are shared between the two). Three patterns: uniform keys (2275 records, 10
barriers, closed form equal), keys skewed to two owners (wide caps, closed form equal), all keys
to one owner (the cap overflows at the first relay link and the run fails, as section 4.3
specifies). Every receiver obtains the number of records from the count word of the buffer's
parity and the simulation checks that this word describes exactly the buffer being read; a
negative control with one count word for both parities is detected as clobbered. A lane-schedule
check runs the greedy segment assignment of section 3 on 20 random and adversarial length
sequences (lengths at both extremes, sorted either way, alternating) and verifies the padding
lemma in each: finishing steps within one maximal segment, padding at most LANES (SEG + TREEMAX)
(the stride assignment, for comparison, exceeds that bound on the adversarial sequences). The simulation models the event ordering the protocol constrains, not hardware;
instruction counts are the listing applied to counted events; evidence at simulation scope.

`census`: section 7's exact count at any toy size and K the input names, with the optional
top-window control and the optional exact multiplicity diagnostic of H5. Hosted row (m = 2^21,
k = 4, K = 0.5) shows the method and the small-m deficit; the offline tables above carry the
trend. Larger sizes (m above 2^32, or the production m = 2^234.86) do not fit the hosted budget;
H1 remains a heuristic supported by the census.

`heads`: the head-count sweep of section 6.1 of `proof.md`. It re-runs `ledger` unchanged at every per-owner
head count from 2^40 to 2^63, reporting the exact score, the two dependent rows, the owner bytes,
the total memory and the success floor at each, and asserts that the argmin is 2^58 at 116.335461,
that 2^59 is the largest admissible exponent (so the optimum is interior, not an artefact of the
per-node 2^63-byte cap) and that the success floor is identical at every admissible exponent.
Exact integer arithmetic on the production ledger, not a toy: the computation the claim rests on,
at 24 parameter values instead of one.

`measure/`: `side_lanes.S` (the kernel; blst bodies verbatim, inlined), `side_lanes.S.in` and
`gen_side_lanes.py` (regenerate the file from a blst checkout), `side_lanes_kernel.c` (the
counted call and the three self-checks; the predecessor's `side_fused` files are in the v23
package); `run_measure_lanes.sh` (the in-container build and Callgrind runs,
mirroring `scripts/reference_costs/run.sh`), `reproduce_lanes.sh` (clones the pinned blst, builds the
organizers' image, runs, asserts the published bls_field totals, the self-checks and prints the
per-iteration counts), `measurement.log` (the run used for the claim: SHA-256 of every input,
the Collected totals, the self-check lines and the breakdown).
