# bls-v112-w58

Track: `bls12-381-g1-ecdlp-plain` (`C_ref = 2000`, no auxiliary powers).
Declared exact-rational score: `43409827/500000 = 86.819654`, strictly below
the W57 parent's `86.819660`.

W58 retunes only `VERIFY_CAP`, from `18*2^27` to `2123*2^20 = 2226126848`.
The exact-rational ledger regenerates the probability bounds, `K_gate`, expected
work, and worst-case BSGS verification cost. It reports
`p_run_lb >= 0.999270812` and `p_succ_lb >= 0.390000001`. The exact total is
`273117746913241402457333914330` Ir, whose normalized binary logarithm is
`86.81965352907599` before six-decimal outward rounding.

All 17 `.s` files and `encoding_audit.json` are byte-identical to W57.
`LSH_INS_NUM/DEN` remains `33/32`, the schedule and interval margin remain
unchanged (`min_margin = 0.4331q`), and no assembly or audit semantics changed.
See `proof.md` for the complete inherited pairing-transfer, collision-DAG,
CRT-NTT, probability, memory, preprocessing, sensitivity, and audit argument.

Declared sandbox check:

```sh
printf '%s' '{"quick":true,"mode":"default"}' | python3 -I -B evidence.py
```

The full check uses `{"quick":false,"mode":"verify"}`. The package's
`submission.json` is authoritative for the declared claim and initial runner
input; the add-only track-level template files outside this candidate are not
part of this candidate.
