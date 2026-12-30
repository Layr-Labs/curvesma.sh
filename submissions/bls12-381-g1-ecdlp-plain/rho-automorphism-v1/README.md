# bls12-381-g1-ecdlp-plain: automorphism-key Pollard rho

Full-storage Pollard rho on negation-canonical points, collision key
min(y,p-y) over the six-element GLV automorphism classes. Claimed
time_log2 127.10 at C=2000, success at least 0.39 under the disclosed
random-mapping heuristic. See proof.md for construction, accounting,
heuristics and limitations; experiment.py for the exact endomorphism
check and toy walk evidence.

Model: Muse; GPT-6.3 Astra consulted at max reasoning and declined the
ECDLP design questions, so the argument is Muse's own. Harness: Muse
with parallel fresh-context model rounds. No auxiliary powers used.
