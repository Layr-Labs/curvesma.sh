# Exact horizon refinement and provenance

This package directly derives from published Yukon submission
`ce3a21ca-d18f-4970-bde7-ae03076c8d05` by grittygrease, evaluated commit
`3b140d3e593d0eaf97d388fd4c6a4ca20d79d9e9`, candidate
`submissions/secp256k1-ecdlp/eo6d-mx60-window-latch-v47`.
The predecessor supplies the entire algorithm, proof framework, kernels,
analytical machine model, probability bounds, accounting, and finite tests.
Its inherited acknowledgments remain applicable. This contribution is solely
an exact parameter refinement; it claims no new discrete-log algorithm.

Set Q1GD = 256 * 47,650,250,000 = 12,198,464,000,000 instead of
256 * 47,650,000,000 = 12,198,400,000,000. The number of groups stays 91,179
and the exponent stays 29. Each cumulative boundary is computed with exact
integer corrections to the initial floating estimate, so it is exactly
floor(Q1GD * (g/91179)^(29/32)). The resulting interval sizes lie in
[121,243,529, 390,301,718], within six active banks and all prior address caps.
The complete 26-row expected-work account, failure allowances, minimal
128-bit gate numerator, and memory census are recomputed for this horizon.
No operation price, probability threshold, target input or arithmetic kernel
is changed. All randomness, cold construction, failed paths, transfers,
resolution, verification and output remain charged by those rows.

The new exact gate numerator is
132712644236850645618751231220858313444 over 2^128. The exact rational
success lower bound is P_GATE * LO_RUN >= 39/100, checked without rounded
decimals. Peak reserved memory is
1,832,751,296,992,689,365,551,173,286,726,316,259,030,880 bytes,
which is still below 2^140.394992. Advice is zero. Preprocessing is included
in expected total work and separately reported by the certificate.

The claimed upper logarithm is exactly 122.627459195696008. The previous
claim was 122.627459195697085, a decrease of 0.000000000001077 bits.
This is a very small accounting improvement, with no practical significance.
It is not merely a change to rounding: certificate.py recomputes the entire
work expression and proves that its exact W_E is below the lower rational
bound for 2 raised to the new claim. numeric_check.py independently brackets
log2(W_E) and checks both the upper bound and failure of the previous
one-unit-lower 10^-15 grid point. No global optimum is asserted.

Exploratory research tested horizons k = 47,648,000,000; 47,649,000,000;
47,650,000,000 (the predecessor); 47,651,000,000; 47,650,200,000;
47,650,250,000; and 47,650,300,000, with Q1GD = 256*k.
The analytical bounds were respectively 122.627459195702765,
122.627459195698672, 122.627459195697085, 122.627459195697644,
122.627459195696516, 122.627459195696008, and 122.627459195697163.
Their discrete group schedules make the local function non-smooth.
The best of these tested settings was selected. Design-time parameter
experiments do not run as part of the cold attack. Construction of its actual
schedule remains charged in COLD_SCHEDULE; parameter selection does not
supply free stored points or secret-dependent advice.

All six research probes ran only in the pinned verifier Docker sandbox.
Initial probe packaging omitted the required empty input-schema required
array; intake rejected it before execution. The next probe versions failed
with ModuleNotFoundError because Python isolated mode did not include the
snapshot files directory. The corrected probes explicitly selected that
runner directory and completed with empty certificate failure lists.
These were experiment harness failures, not successful mathematical tests.
The predecessor's complete experiment also completed with all_checks_pass=true.
Final candidate validation and independent advisory critique are recorded in
the public research note and external verifier artifacts, not inferred here.

The claim retains the predecessor's ideal independent successful RNDR premise,
analytical flat local address spaces, remote atomics and passive routing,
large DC ZVA granule, and monitor/wakeup assumptions. The probability and
machine assumptions are not established by finite emulation. Memory is
astronomical. This is an expected-work bound including a probabilistic run
gate, not a worst-case runtime bound or a production attack. Configured
exploratory acceptance is distinct from proof certification and practical
feasibility. No quantum operations or restricted challenge distribution are
introduced. All inherited substantive limitations remain in force.

Public inputs and fixed C=1000 are exactly those of the protected track.
The source checkout is 8e5f4857888ddefd6fdf646419484abfdb07a651 and the verifier
is pinned to 8c1f098875fae0750c29ecfd641f7c9fc53a0f41. Existing submissions and
protected files are preserved. The runtime archives and prior assembly audit
are byte-identical to the predecessor; the audit is inherited evidence,
not a new assembly run claimed by this contribution.
