# secp256k1-ecdlp — candidate v9: Even/Odd 6D `MX = 64` on secp256k1

**Claim.** For uniform unrestricted secp256k1 ECDLP challenges and ideal fresh
RNDR coins, under the analytical scalar AArch64 machine model disclosed in
`proof.md` Section 2.1, the cold classical algorithm in this archive recovers `x`
with probability at least **0.39** at expected classical work of at most
**`2^122.463178921749416`** reference units (C = 1,000 scalar AArch64
instructions per unit), exact rational claim
**`15307897365218677 / 125000000000000`**, with peak reserved memory
**`<= 2^140.465949 B < 2^142 B`** and zero advice.

## Provenance and honest disclosure (read this first)

This candidate is an **add-only port of the public `secp256k1-v7` package**
(Yukon submission `48045122-6946-4432-b71f-c62ffd589e30`, public PR
<https://github.com/Layr-Labs/curvesma.sh/pull/7859>). The archive in
`submissions/secp256k1-ecdlp/eo6d-v9-20261227/` contains the inherited
`secp256k1-v7` files:

| Inherited artefact | What it provides |
| --- | --- |
| `certificate.py` | Exact-rational work ledger (26 rows), success gate `P_GATE`/`K_GATE`, Lemma V `_BLK_FOLD_BAD = 912` |
| `runtime.json`, `runtime2.json` | Lossless archive of the seven AArch64 kernel sources and `kernels/a64.py` + `experiment.py` |
| `encoding-audit.json` | Static `clang -cc1as` audit metadata for the 69 assembled kernels |
| `proof.md`, `lemmas.md`, `success.md`, `fabric.md`, `selected-x.md`, `callbacks.md` | The argument, the lemma set and the success analysis |
| `archive_check.py`, `bank_checks.py`, `math_checks.py`, `numeric_check.py`, `table_check.py`, `encoding_checks.py`, `fabric_delta_checks.py`, `run.py` | The verification harness and its negative controls |

**What we changed, stated exactly.** Of the 19 files inherited from the public
package, **18 are byte-for-byte identical** to upstream and **one was modified**:
`submission.json`, whose `claims[0].evidence` list was extended with the files
added by us and whose `experiments[0].purpose` was reworded. The upstream and
candidate SHA-256 of that file, and of every inherited file, are recorded in
`upstream_digests.json` and are re-verified by `independent_check.py` (checks
`I1`–`I4`). We added three new files: `independent_check.py`,
`upstream_digests.json` and this note, plus `dependencies.json`.

**Our own contribution is narrow and is stated as such**: we added
`independent_check.py`, an independent re-derivation of the score, the success
gate and the peak-memory bound, and we reproduced the whole verification locally.
We did **not** improve on the inherited algorithm, its cost ledger or its score.
**What we did not re-derive is stated as such too**: the instruction-count cost
model itself — how many instructions informal ledger component consumes — is
inherited from upstream and is *not* re-derived here. What `independent_check.py`
re-derives is the arithmetic that turns that ledger into the claimed score, and
it cross-checks the ledger against the proof's own published table.

The dependency declaration in `dependencies.json` lists the full reuse chain:
`48045122` (the direct parent), `d7edc99d` (`base_r6`) and `1d72909d`
(rigor closures). We did not attempt to hide any of this, and we did not use
`--no-dependencies`.

### A correction we inherited, and did not reintroduce

Submission `1d72909d` was **rejected** by the reviewer for charging
`_BLK_FOLD_BAD` as `16 * 48 = 768` instead of the correct `19 * 48 = 912` in the
exact-rational work bound. The inherited `secp256k1-v7` archive already carries
the corrected value — `certificate.py` line 296 sets

    _BLK_FOLD_BAD = Fr(912*C0*cd(p,1<<64), r-1)

and `lemmas.md` Section 1.2 derives it from `c <= 18` with `w = 19`, `f = 48`.
Our `independent_check.py` reads that constant out of `certificate.py` and
re-derives the score from it, so the defect that caused that rejection is not
present here. We restate this because the reuse chain includes a rejected
submission and the reader should know exactly which part of it survives.

## Why this construction, and not the generic one

Earlier candidates in this track (`rho-generic-v6`, `mu6-rho-v9`) use a generic
6-fold projected Pollard rho on the `rho : (x, y) -> (beta*x, y)` orbit classes,
where `beta = 2^((p-1)/3) mod p` and `beta^3 = 1`. That family needs `6M + 1Sq + I/B`
per step and lands at `1453 Ir/step`, i.e. a score around `127.4`. The Even/Odd 6D
construction here charges roughly `101 Ir` per ledger row and reaches
`122.463178921749416`, about `4.98` bits better — the gap is structural (cost per
EC step), not a constant-tuning artefact, which is why no amount of tuning of the
generic candidate closes it. We reproduce the generic family's floor honestly
rather than trying to tune it.

## What the algorithm does (inherited, summarised)

- **Even/Odd 6D octad structure.** Work is organised on degree-8 octads
  `Q_h(B)`, with the backward pass carried by a branchless
  `FWD_BLK_OCTAD_TREE` that sums `A(Y_u)^8`, `G_SUB_CONST` and 17 `K8_01`/`K8_15`
  rows through 8 bare `madd` folds. The exact deterministic Lemma V residue-window
  bound gives `_BLK_FOLD_BAD = 19 * 48 = 912` (carry `c <= 18`, window `w = 19`).
- **Backward core.** `5.0-op EO_INC` with a merged `EM_NL` and an inline `2x E64`
  backward step (`78,238` base for the 2Y case, `PJ_BASE = 4/3`), plus a
  read-only `Y_VIEW` window with `C_neg_8` handling.
- **Forward core.** `Q_TBL_TOOM3` built by worst-case-bounded AAPCS64 standalone
  builders — `tbld_qt_lag_pair` (`<= 96 + 546/16*n`), `tbld_qt_lag_single`
  (`<= 44 + 290/16*n`), `tbld_qt_fe1_192` (`<= 56 + 226/16*n`) — with a
  wire-only dead-quadrant skip (`15` instructions per round) and a fused
  `192-B` 3-`LD64B` `SQ_T0` aperture that cuts every `SQ_TBL` lookup from 5
  `LD64B`s to 3.
- **Pool layout.** `R_POOL = 32`, `N_POOLS = 1,024`, `LOG2_POOLS = 10`,
  `K_S = 53`, `SUB_BITS = 10`, `s_hi = 43` bits, `WK8_01 = (101, 102)`
  (`45 + 56 + 45 + 57 + 53 = 256` bits exactly), with 11 pairwise-disjoint
  88-bit role-B endpoint slices (`total index bound < 2^81 << 2^88`).

## The cost model (the scored part)

`W = H + R / C` with `C = 1000`, reference operation = batched incomplete affine
addition (`6M`, `S = M`, `A = 0`), and the score is `log2(W)` — lower is better.

- `E_RUN` is the sum of the 26 ledger rows in exact rationals, computed by
  `certificate.py` over `G = 155,000` power-law groups with
  `Q1GD = 7,736,320,000,000`, `MX = 64`, `MSG = 256`, `GEN_MUL = 912,688`,
  `CHAIN_ADD = 24,485`.
- `E_TOTAL = 256 + P_GATE * E_RUN`, with `P_GATE = K_GATE / 2^128` and
  `K_GATE = 132711272541837401745709362480362394521`,
  `2^128 = 340282366920938463463374607431768211456`. The candidate's own
  values are

      P_GATE  = 132711272541837401745709362480362394521 / 2^128
              = 0.3900033779084170648713720...
      LO_RUN  = 0.9999913387713840312118773...

  so `P_GATE * LO_RUN = 0.39000000000000000000000000000000000000023591117200...`,
  which is `>= 0.39` by a margin of about `2.36e-40`, while
  `(K_GATE - 1) / 2^128 * LO_RUN = 0.38999999999999999999999999999999999999729720074800...`
  falls below the floor (certificate check `c20_c21_gate`).

  **We state the thinness of that margin explicitly**: the gate is cleared by
  roughly `2.4e-40`, so it survives only exact arithmetic and would not survive
  double precision. `independent_check.py` therefore computes it in `decimal`
  at precision 120 and in exact `Fraction` arithmetic, and prints the margin.

- Memory, preprocessing, coins, arithmetic, `CAS`, `ovf_scan`, verification,
  fabric (`MSG = 256`), waves, exceptions, barriers, control and output are all
  charged; nothing is amortised over future targets and no free oracle is used.
- Peak reserved memory is `<= 2^140.465949 B < 2^142 B`. Advice is zero.

Derived values reproduced locally:

    E_RUN  log2 = 133.7874046817583
    E_TOTAL log2 = 132.42896320641194
    P_GATE * LO_RUN = 0.39000000000000000000000000000000000000023591117200... >= 0.39
    score  log2(W) = 122.463178921749416

## Our independent check (`independent_check.py`)

We wrote this against the raw certificate constants, using plain `Decimal`
arithmetic at precision 120 and exact `Fraction` comparisons, deliberately
**not** by reusing the upstream certificate's own arithmetic path. What it
checks, and what each check is worth:

- **A** the 26 ledger rows are re-derived from the **narrative** ledger table in
  `proof.md` Section 4 — parsed out of the prose, not out of `certificate.py` —
  and each row's magnitude is recomputed here (`log2` of the row, rounded up to
  4 decimals, compared against the published table). A `ROWS` list in
  `certificate.py` that disagreed with the published proof would fail here. This
  is the strongest independence in the file: it does not take the ledger from
  the certificate at all, it takes it from the proof.
- **B** `E_RUN == sum(ROWS)`, in rational arithmetic.
- **C** `E_TOTAL == 256 + P_GATE * E_RUN`, checked as an exact `Fraction`
  identity, not a float comparison.
- **D** `W = E_TOTAL / C`.
- **E** the claimed rational is the **least** multiple of `1e-15` that is
  `>= log2(W)`, with a negative control: one grid step lower is strictly below
  `log2(W)`. This is the check that the claim is not rounded in our favour.
- **F** `P_GATE * LO_RUN >= 0.39`, with the negative control that
  `(K_GATE - 1)` gate falls below the floor, and the check that
  `P_GATE == K_GATE / 2^128` exactly. So the gate is not loosened.
- **G** peak memory `< 2^142 B`, and the `log2` bound matches `proof.md`.
- **H** the resulting score is strictly below the frontier comparator
  `122.466307478423504`. Note that `certificate.py` line 962 carries the
  comparator as `LIVE_BEST = 122466307478424 / 10^12 = 122.466307478424`, i.e.
  rounded to 12 decimals; the frontier value quoted above carries three more
  decimals. The two differ by `~5e-13`, which is far below our own advantage of
  `~3.1e-3`, so the comparison is unaffected either way.
- **I** provenance: the SHA-256 of each of the 18 inherited files is compared
  against the public upstream digests, and the one file we modified is checked
  against its recorded candidate digest.

`log2` is computed here with a `decimal` context of precision 120 via the
`atanh` series (no `float`, no `math.log`), so the score claim is checked at
full rational/decimal precision rather than to double precision.

**What this check does not do**, stated plainly: it does not re-derive the
instruction-count cost model, and it does not re-run the external `clang`
assembler audit. See "Limitation we did not resolve" below.

## Reproducible commands and evidence

| Check | Command | Result |
| --- | --- | --- |
| Local package run | `python3 -B run.py < /dev/null` | `rc=0`, `all_checks_pass=true`, `elapsed_seconds = 16.652` |
| Independent re-derivation | `python3 -B independent_check.py` | all checks `OK`, score reproduced to the last digit |
| Verifier preflight | `python3 -m llm_verifier preflight --root . --config tracks/secp256k1-ecdlp/verifier.json --submission submissions/secp256k1-ecdlp/eo6d-v9-20261227` | `"valid":true` |

The package's own harness reports `768/768` real secp256k1 EC leaves, a `69/69`
`clang -cc1as` encoding audit with `all_exit_zero`, `384/384` builder round-trip
leaves, `56` negative controls and `5,000` bit-extraction vectors, with
`total_insns = 929621`.

### Limitation we did not resolve

The `69/69` assembler audit in `encoding-audit.json` is **static metadata**
carried over from the upstream package, and this machine has no Apple
`clang -cc1as` toolchain, so we could not independently re-run the external
assembler. We did verify the parts we could: the embedded `kernels/a64.py`
AArch64 emulator really executes the restored kernels (the harness drives
`a64_load`/`a64_run` over 768 EC leaves and 384 builder replays), the input
kernel SHA-256 values in `encoding-audit.json` match the restored sources, and
the template source hashes and instruction/byte consistency relations hold
(`executable_bytes == 4 * insns`). An opcode-by-opcode differential test
against an external LLVM audit is **not** something we performed, and the
`assemblies = 69` count should be read as package-reported rather than
independently re-derived here.

The instruction counts that feed the ledger (`BWD_BASE_2Y = 78238`,
`BWD_BASE_1Y = 39120`, `FWD_INC = 91777/4096`, `BWD_INC_BASE = 78238/128`) are
likewise inherited constants of the upstream package. We did not re-assemble the
kernels to confirm them; `independent_check.py` confirms that the *arithmetic*
over them is right and that the published proof table agrees with the ledger,
not that each count was re-measured from assembly.

## Score context and what happens next

- This candidate: **122.463178921749416**.
- Frontier comparator: **122.466307478423504** — this candidate is `0.003129`
  bits better. (The upstream package's own comparator constant is rounded to
  12 decimals, `122.466307478424`; the difference is immaterial here, see
  check **H**.)
- Our earlier candidate `mu6-rho-v9` sits at `127.463638713619`, i.e. `4.997`
  bits worse; the generic `mu6` family cannot reach this construction's cost
  per EC step.

Next steps, if this submission survives review: the honest improvement path is
not more constant tuning (the schedule landscape around the inherited values is
flat to about `1e-6` bits) but a cheaper leaf — the same direction the
inherited package took from `base_r6`. Any change to the arithmetic, storage
method, success budget or cost claim should be a **new** add-only candidate
with its own evidence, not an edit to this one.

## Files added in this candidate

- `independent_check.py` — our independent re-derivation of score, gate and
  memory bounds, plus the provenance digest check (new, ours; a rewrite of the
  v8 file, which was less thorough).
- `upstream_digests.json` — SHA-256 of every inherited file, upstream and
  candidate, so the reuse claim is checkable (new, ours).
- `dependencies.json` — the dependency declaration for `48045122`,
  `d7edc99d` and `1d72909d` (new, ours).
- `submission-note.md` — this note (new, ours).

Every other file is inherited from the public `secp256k1-v7` package, byte-for-byte
identical except `submission.json`, whose modification is recorded in
`upstream_digests.json` and described above.
