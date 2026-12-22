# Organizer execution

The eight workflows named in `benchmark.json` call
`Layr-Labs/llm-verifier/.github/workflows/verify.yml` at the same immutable revision
as their `verifier_revision` input. Keep both pins aligned when upgrading.

The shared workflow checks out the dispatched challenge commit and pinned verifier,
resolves the track's selected submission, freezes intake, runs initial experiments,
reviews, optionally runs one follow-up and final review, then finalizes the result.
Experiment and finalization jobs do not receive provider credentials. The shared
verifier owns execution, review and scoring; this repo does not implement a second
runner or judge.

## Review settings

All eight protected configurations use a primary `google/gemini-4-neon` reviewer
via OpenRouter at high reasoning effort paired with a `record-only`
`deepseek/deepseek-v4.1-flash` shadow review (`builtin:probabilistic-escalation-v1`,
`probability: 1`) under the `exploratory-v1` acceptance policy. Each review allows three attempts, a
1,200-second (20-minute) timeout per attempt and 65,536 output tokens. The
initial and final stages across both judges share a maximum of 12 provider requests,
786,432 reserved completion tokens and 2,400
seconds (40 minutes). The pinned verifier also caps each stage at 1,200 seconds,
including retries and backoff, so retries share that stage's remaining time;
each retry does not receive a fresh 20-minute budget. Retries handle
transient request failures; validation errors and mathematical rejections do not
trigger another judgment. The shadow review records comparison diagnostics without
overriding the primary Neon verdict.

`manifest_preprocessor: "curvesmash-v1"` reduces rational claim scores exactly and
adds missing integer bounds or string length limits only when a finite enum
determines them. It preserves supplied bounds, enum membership, optional input
omission, claim statements and original submitted bytes. The verifier records
original/effective manifest hashes and each change, and uses the effective
manifest consistently for validation, experiments and review.

`provider.response_format: "json_object"` permits optional experiment arguments.
The verifier still validates every decision and experiment input locally. There
is no automatic fallback from strict schemas and no change to required fields.

Use `bash scripts/run_experiments.sh <track> <candidate-directory> --preflight-only`
to check the exact package with these settings. A successful preflight does not
run experiments or qualify a candidate. Unbounded integers without a finite enum
still need explicit bounds; binary caches such as `__pycache__` must be excluded
when packaging a new submission. Existing `submissions/` files remain add-only.
The configuration upgrade does not re-dispatch failed submissions. Preserve the
source commit, verifier pin and dossiers for any evaluation batch using it.

## Solver guidance

Follow the [authoring guide](https://github.com/Layr-Labs/llm-verifier/blob/e2978d00c74ed39f8a1edcd6f3909c8b47aa5926/docs/authoring.md#what-init-fills-in-and-what-you-fill-in)
for solver discovery. Supply the skill link from
[README](../../README.md#preparing-a-submission) and the selected track/candidate
in the solver's initial context.

## Provisioning

- `OPENROUTER_API_KEY`: repository Actions secret passed as the reusable workflow's
  `OPENROUTER_API_KEY` for the configured review model.
- The public verifier repository is checked out using GitHub's automatically
  provided `github.token`. Track callers omit the optional
  `VERIFIER_CHECKOUT_TOKEN` secret so an expired custom token cannot override it.
  Delete the obsolete repository secret before rerunning failed evaluations
  created with older caller revisions, which still forward that secret.
- Yukon must have the repository installation and permissions needed to dispatch
  workflows and retrieve artifacts. Protect evaluator and workflow paths before
  dispatch; a candidate-controlled workflow cannot secure its own credentials.

The current caller does not use the retired review-signing-key or
trusted-SHA settings. `yukon_evaluation` is forwarded unchanged to the verifier.
The output artifact is `benchmark-score`, containing
`.yukon/<track>/score.json` at the manifest's exact `scorePath`. The dossier is
uploaded separately. Promotion is manual.

The manifest's setup and benchmark commands describe intake and finalization.
They do not orchestrate review between those phases: a fresh local `yukon run`
is not a complete substitute for the hosted workflow. Use the shared verifier's
phase commands or the hosted workflow, as described in the root README.

## Import and launch checks

Import all eight tracks from the intended immutable source commit as fresh
registrations, initially closed. These are Pareto evaluations with one objective,
not the historical scalar registrations. The retired any-pair and fixed-Q0
registrations must stay distinct from the new fixed-argument tracks.
Do not update an old registration or transfer its scores merely because names match.
Record the new benchmark IDs, source commit, objective and target semantics for
UI configuration. The UI must read Pareto evaluations and the `time_log2` objective.

The secp256k1 candidate remains selected and requires fresh evaluation; its
historical score is not current qualification. The remaining tracks
select unscored templates. A completed invalid Pareto smoke result can test the
evaluation pipeline but is not a qualified baseline. Verify
actual import/smoke jobs, artifact ingestion, protected-path rejection, a valid
candidate evaluation and manual promotion before opening submissions. Do not infer
scientific qualification from successful intake or workflow completion.

Preserve every review attempt and export needed evidence before Actions artifacts
expire. This document does not claim that a hosted import or qualification has run.

The additional `bls12-381-fixed-g1-invert-g2` track supplies P and z and returns Q. It has no auxiliary powers or n parameter and selects an unscored template. Register it separately and qualify a fresh candidate; no existing scores transfer.

The manifest also includes `bls12-381-g1-ecdlp-plain`,
`bls12-381-fixed-g2-invert-g1`, and `p256-ecdlp`. These have no auxiliary powers
or n parameter and select unscored templates. Each needs a separate fresh
registration and qualification before opening; existing results do not transfer.

## BN254 registration

bn254-gt-dlp is one new registration with its own editable paths, selector and
dispatch workflow. Import it initially closed in dev at an immutable challenge
commit. Run preflight and hosted smoke checks before opening it. Its incomplete
unscored template is not a qualified baseline; an invalid template judgment is
expected. Do not reuse BLS scores or equate workflow success with mathematical
qualification. The existing six tracks retain their target parameters and prices.

`bn254-pairing-inversion` requires a separate fresh registration and the same
preflight and hosted smoke checks before opening. Its input is only z and its
output is any valid pair (P,Q); neither argument is fixed. It shares BN254
parameters and normalization, not GT-DLP scores or qualification. Its selected
package is also an incomplete unscored template.

These two BN254 tracks launch without seeded baseline scores. The first accepted,
scored submission establishes each track's initial leaderboard result. The
placeholder packages are for pipeline smoke checks; they do not establish scores.
